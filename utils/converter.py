import pypandoc
import os

def convert_document(input_path, output_format):
    try:
        output_file = f"converted/output.{output_format}"

        pypandoc.convert_file(
            input_path,
            output_format,
            outputfile=output_file
        )

        return output_file

    except Exception as e:
        return str(e)