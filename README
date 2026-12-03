# Python 3 - Unit Testing

In this repository you can find some examples to do unit testing in your python code.

![screenshot](./assets/tests-running.png)

**Before starting to try this examples, configure your local environment:**
1. Create a virtual environment:
    ```sh
    python3 -m venv venv
    ```
2. Activate your virtual environment:
    ```sh
    # For GNU/Linux and macOS operating systems:
    source venv/bin/activate

    # For Windows operating system
    .\venv\Scripts\activate.bat
    ```
3. Install dependencies:
    ```
    pip install -r requirements.txt
    ```

## Example 1 (Test Manually):

You can create your unit tests manually using the `assert` method and running multiple tests methods. View file [example1/tests.py](./example1/tests.py) for a demo.

> **NOTE:** the `assert` method can receive 2 parameters: the logical condition to evaluate and the return string in case of fail.

## Example 2 (Test Automatically):

Python 3 came with `unittest` built-in library that can discover and execute your test classes.

The sugested structure to organize your files is like this:
```
.
├── src
│   ├── file1.py
│   └── file2.py
└── tests
    ├── file1_tests.py
    └── file2_tests.py
```

You can run this second example executing next command:
```sh
python -m unittest discover -s ./example2/tests -p "*_tests.py"
```

> **NOTE:** to see more information about `unittest` library, read the [official documentation](https://docs.python.org/3/library/unittest.html).

On the other hand, the `ipdb` library can stop your code execution and show the values of variables.

## Example 3 (setUp, tearDown & mocks)

You can configure `setUp()` method in your test classes. This method is executed every time before each test method that you defined in your test class. So, you can reduce duplicated variables or lines of code and write better unit tests cases.

To run your test methods and see a more verbose output (not just a dot per test case, but the name of your test cases) use the `-v` flag in your test command, for example:

```sh
python -m unittest discover -v -s ./example3/tests -p "*_tests.py"
```

The `tearDown()` method is useful to execute code after a each test. For instance, you can close database connections, remove temporary files, etc. 

Use `@unittest.skip`, `@unittest.skipIf`, and `@unittest.expectedFailure` annotations to maintain consistency in unit tests and improve the communication with the development team.

In the other hand `@patch` decorator can be used to mock a class or method in your test case to simulate a example object or return value (for instance, to mock a dynamic value returned by an API).

## Example 4 (Suite Cases)

You can configure a **Test Suite** that allow you to set only the test cases do you want to run, instead of running all of them.

To see more details, open the file [./example4/tests/suite-1.py](./example4/tests/suite-1.py).

To execute a test suite, run the following command:

```sh
PYTHONPATH="." python example4/tests/suite-1.py
```

Is also important to configure your project and modules with `__init__.py` files to **Visual Studio Code** be able to recognize your test files.

> **NOTE:** in most cases you will need to configure `.vscode` folder with `settings.json` & `launch.json` files to setting each project with **Python UnitTest adapter** automatically at open the IDE.

Another way to run each test case separately with the command line is running next command:

```sh
python -m unittest example4.tests.bank_account_tests.BankAccountTests.test_deposit
```

## Example 5 (API mock, debugging variables & side effect)

To use `ipdb` library, you can import it in your code and use the `set_trace()` method (in this case uncomment line 14 in the [api_client file](./example5/src/api_client.py)). Then execute your code with:

```sh
python example5/src/api_client.py 
```

This was stop your code execution in the line that you are using `set_trace()` method. You can get the value of any variable at that moment in the execution typing the variable name in the **ipdb's prompt** and exit of the debug mode using `q` command.

To see this section tests in action run the next command:

```sh
python -m unittest -v example5.tests.test_api_client
```

**Side Effects** are useful method to make different behavior en each mock execution, so you can test first an fault case and then an successfull case. For instance, in the bank example you can test first your payment method fail with a invalid credit card and then with a valid credit card. With this technique you can test your software more efficently.

# Project Structure

In this project you can find some other examples about unit testing in python. For instance:

- **Patching**: you can use `@patch` decorator to mock a class or method in your test case to simulate a example object or return value (for example, to mock a dynamic value).
- **subTest**: you can use `subTest()` method to run a test case with different values and see the result of each one.
- **Doctest**: you can use `doctest` library to write your test cases in the docstring of your methods and run them with `python -m doctest <file>`.
- **Faker**: you can use `Faker` library to generate fake data for your test cases.
- **Coverage**: you can use `coverage` library to measure the code coverage of your test cases and see which lines of code are not covered by your tests. To test this library, first make a run of your tests with the following command:

    ```sh
    coverage run --source=project/src -m unittest discover -s project/tests -t .
    ````
    > **NOTE:** the `--source` flag is used to specify the source code directory to measure the coverage. The `-t` flag is used to specify the top-level directory of your project. And the `-s` flag is used to specify the tests directory.

    Then, to see the coverage report, run:

    ```sh
    coverage report -m
    ```