from experiments import refriderated_cargo_exp, generate_report_from_sample_exp
from utils import getLLMClient, getArgs
import argparse
import sys

if __name__ == "__main__":
    args = getArgs()

    match args:
        case argparse.Namespace(experiment=expId) if expId is not None:
            model_provider = args.provider
            model_name = args.model
            assert model_provider is not None
            assert model_name is not None

            client = getLLMClient(model_provider)
            print(
                f"\nUsing client {client} from provider {model_provider} and model {model_name}\n"
            )

            match expId:
                case 0:
                    print(
                        f"Running experiment {expId}: test for tagging refriderated cargo with images\n"
                    )
                    refriderated_cargo_exp(client, model_name)

                case 1:
                    print(f"Running experiment {expId}: report generation test\n")
                    generate_report_from_sample_exp(client, model_name)

                case _:
                    sys.exit(f"Experiment with {expId} is not defined")
