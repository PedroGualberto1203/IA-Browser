import asyncio
import glob
import os
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[1]


def set_project_path_env(name: str, default_dir: str) -> None:
	value = os.getenv(name)
	if value:
		path = Path(value).expanduser()
		os.environ[name] = str(path if path.is_absolute() else PROJECT_ROOT / path)
	else:
		os.environ[name] = str(PROJECT_ROOT / default_dir)


load_dotenv(PROJECT_ROOT / '.env')
set_project_path_env('BROWSER_USE_CONFIG_DIR', '.browser-use-config')
set_project_path_env('BH_HOME', '.browser-harness')

from browser_use import Agent, BrowserProfile, ChatBrowserUse, ChatGoogle, ChatOpenAI  # noqa: E402


def real_env(name: str) -> str | None:
	value = os.getenv(name)
	if not value or value.startswith('your_'):
		return None
	return value


def build_llm():
	provider = os.getenv('LLM_PROVIDER', '').strip().lower()

	if provider in {'browser-use', 'browser_use', 'browseruse'}:
		if not real_env('BROWSER_USE_API_KEY'):
			raise RuntimeError('Set BROWSER_USE_API_KEY in .env to use LLM_PROVIDER=browser-use.')
		return ChatBrowserUse(model=os.getenv('BROWSER_USE_MODEL', 'bu-2-0'))

	if provider in {'openai', 'gpt'}:
		if not real_env('OPENAI_API_KEY'):
			raise RuntimeError('Set OPENAI_API_KEY in .env to use LLM_PROVIDER=openai.')
		return ChatOpenAI(
			model=os.getenv('OPENAI_MODEL', 'gpt-5-mini'),
			reasoning_effort=os.getenv('OPENAI_REASONING_EFFORT', 'low'),
		)

	if provider in {'google', 'gemini'}:
		google_api_key = real_env('GOOGLE_API_KEY') or real_env('GEMINI_API_KEY')
		if not google_api_key:
			raise RuntimeError('Set GOOGLE_API_KEY or GEMINI_API_KEY in .env to use LLM_PROVIDER=google.')
		thinking_level = real_env('GOOGLE_THINKING_LEVEL')
		google_args = {'thinking_level': thinking_level} if thinking_level else {}
		return ChatGoogle(
			model=os.getenv('GOOGLE_MODEL', 'gemini-2.5-flash'),
			api_key=google_api_key,
			**google_args,
		)

	if provider:
		raise RuntimeError('LLM_PROVIDER must be browser-use, openai, or google.')

	if real_env('BROWSER_USE_API_KEY'):
		return ChatBrowserUse(model=os.getenv('BROWSER_USE_MODEL', 'bu-2-0'))

	if real_env('OPENAI_API_KEY'):
		return ChatOpenAI(
			model=os.getenv('OPENAI_MODEL', 'gpt-5-mini'),
			reasoning_effort=os.getenv('OPENAI_REASONING_EFFORT', 'low'),
		)

	if real_env('GOOGLE_API_KEY') or real_env('GEMINI_API_KEY'):
		google_args = {'thinking_level': os.getenv('GOOGLE_THINKING_LEVEL')} if real_env('GOOGLE_THINKING_LEVEL') else {}
		return ChatGoogle(
			model=os.getenv('GOOGLE_MODEL', 'gemini-2.5-flash'),
			api_key=real_env('GOOGLE_API_KEY') or real_env('GEMINI_API_KEY'),
			**google_args,
		)

	raise RuntimeError('Set BROWSER_USE_API_KEY, OPENAI_API_KEY, GOOGLE_API_KEY, or GEMINI_API_KEY in .env.')


def env_bool(name: str, default: bool) -> bool:
	value = os.getenv(name)
	if value is None:
		return default
	return value.strip().lower() in {'1', 'true', 'yes', 'on'}


def find_browser_executable() -> str | None:
	explicit_path = os.getenv('BROWSER_USE_BROWSER_PATH')
	if explicit_path:
		return str(Path(explicit_path).expanduser())

	candidates = [
		'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
		str(
			Path.home()
			/ 'Library/Caches/ms-playwright/chromium-*/chrome-mac*/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing'
		),
		str(Path.home() / 'Library/Caches/ms-playwright/chromium-*/chrome-mac*/Chromium.app/Contents/MacOS/Chromium'),
		str(
			Path.home()
			/ 'Library/Caches/ms-playwright/chromium_headless_shell-*/chrome-headless-shell-mac-*/chrome-headless-shell'
		),
	]

	for pattern in candidates:
		matches = sorted(glob.glob(pattern))
		if matches:
			return matches[-1]

	return None


async def main():
	task = os.getenv(
		'BROWSER_USE_TEST_TASK',
		'Open https://example.com and tell me the page heading in one sentence.',
	)
	browser_path = find_browser_executable()

	agent = Agent(
		task=task,
		llm=build_llm(),
		browser_profile=BrowserProfile(
			headless=env_bool('BROWSER_USE_HEADLESS', False),
			executable_path=browser_path,
		),
		use_vision=False,
		max_actions_per_step=3,
		calculate_cost=True,
	)

	history = await agent.run(max_steps=int(os.getenv('BROWSER_USE_TEST_MAX_STEPS', '8')))
	print('\nFinal result:')
	print(history.final_result())


if __name__ == '__main__':
	asyncio.run(main())
