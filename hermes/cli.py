import sys
from core.registry import PluginRegistry
from core.loader import load_plugins_into_registry

def main():
    registry = PluginRegistry()
    ai_plugin = load_plugins_into_registry(registry)
    
    # Intercept global command 'ask' murni di level terluar CLI entrypoint
    if len(sys.argv) >= 2 and sys.argv[1] == "ask":
        if len(sys.argv) < 3:
            print("Usage: hermes ask \"<your question here>\"")
            sys.argv = [sys.argv[0]]
            registry.dispatch(sys.argv)
            return
            
        question = sys.argv[2]
        ai_plugin.ask(question)
        return

    # Serahkan kendali sub-command reguler ke registry dispatcher
    registry.dispatch(sys.argv)

if __name__ == "__main__":
    main()
