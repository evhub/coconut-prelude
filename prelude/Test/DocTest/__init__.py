#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x43bc6ac9

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Test/DocTest/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.DocTest: checks the examples in documentation (the doctest package).

An example is a line that starts with >>>, and after it, what an interpreter prints for it:

    def fib(n: int) -> int =
        \"\"\"
        The Fibonacci numbers.

        >>> fib(10)
        55
        >>> map(fib, range(5)) |> list
        [0, 1, 1, 2, 3]

        prop> def (n: NonNegative[int]) => fib(n.getNonNegative % 20) >= 0
        \"\"\"
        n if n < 2 else fib(n - 1) + fib(n - 2)

They're Coconut, and can use everything in their module, whose own operators they know.
Unlike with Python's doctest, properties are checked too, by Test.QuickCheck. To check a
file's or a whole directory's:

    python -m prelude.Test.DocTest src

- Examples in one docstring (or in comments that start with #:) share their variables. If one
  fails, the ones after it are skipped.
- A line that's ... stands for any lines, and ... in a line for anything in it.
  <BLANKLINE> is an empty line, since a real one ends an example.
- Code of several lines goes between >>> :{ and :}.
- What's in a docstring or comment that starts with $setup is run before each group.
- An IO action is run. An exception is printed as *** Exception: ValueError: message.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



import os as _os  #34 (line in Coconut source)
import sys as _sys  #35 (line in Coconut source)
if TYPE_CHECKING:  #36 (line in Coconut source)
    import typing as T  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    try:  #36 (line in Coconut source)
        T = _coconut.typing  #36 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #36 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #36 (line in Coconut source)

from prelude.base.io import IO  #38 (line in Coconut source)
from prelude.base.io import putStr  #38 (line in Coconut source)
from prelude.base.show import show  #39 (line in Coconut source)
from prelude.base.types import Left  #40 (line in Coconut source)
from prelude.base.types import maybe  #40 (line in Coconut source)
from prelude.base.types import nothing  #40 (line in Coconut source)
from prelude.base.types import Right  #40 (line in Coconut source)
from prelude.base.types import Unit  #40 (line in Coconut source)
from prelude.System.Exit import exitFailure  #41 (line in Coconut source)
from prelude.Test.DocTest.Example import mkResult  #42 (line in Coconut source)
from prelude.Test.DocTest.Example import NotEqual  #42 (line in Coconut source)
from prelude.Test.DocTest.Interpreter import Interpreter  #43 (line in Coconut source)
from prelude.Test.DocTest.Interpreter import loadModule  #43 (line in Coconut source)
from prelude.Test.DocTest.Interpreter import newInterpreter  #43 (line in Coconut source)
from prelude.Test.DocTest.Interpreter import newScope  #43 (line in Coconut source)
from prelude.Test.DocTest.Interpreter import PropertyError  #43 (line in Coconut source)
from prelude.Test.DocTest.Interpreter import PropertyFailure  #43 (line in Coconut source)
from prelude.Test.DocTest.Interpreter import runProperty  #43 (line in Coconut source)
from prelude.Test.DocTest.Interpreter import safeEval  #43 (line in Coconut source)
from prelude.Test.DocTest.Parse import DocTest  #53 (line in Coconut source)
from prelude.Test.DocTest.Parse import Example  #53 (line in Coconut source)
from prelude.Test.DocTest.Parse import extractFrom  #53 (line in Coconut source)
from prelude.Test.DocTest.Parse import Located  #53 (line in Coconut source)
from prelude.Test.DocTest.Parse import Module  #53 (line in Coconut source)
from prelude.Test.DocTest.Parse import parseModule  #53 (line in Coconut source)
from prelude.Test.DocTest.Parse import Property  #53 (line in Coconut source)


class Config(_coconut.NamedTuple("Config", [("fastMode", 'bool'), ("failFast", 'bool'), ("verbose", 'bool'), ("interactivePrint", '_coconut.typing.Callable[[T.Any], str]')])):  #58 (line in Coconut source)
    """
    data Config = Config {fastMode, failFast, verbose :: Bool, interactivePrint :: a -> String}
    -- fastMode keeps variables from one group of examples to the next in a module.
    --  interactivePrint shows values: repr, like Coconut's interpreter, or the prelude's
    --  show, like ghci
    """  #69 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('fastMode', 'failFast', 'verbose', 'interactivePrint')  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        fastMode: bool  #58 (line in Coconut source)
        failFast: bool  #58 (line in Coconut source)
        verbose: bool  #58 (line in Coconut source)
        interactivePrint: _coconut.typing.Callable[[T.Any], str]  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fastMode, failFast, verbose, interactivePrint,) = _coconut.data_field_getters(4)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    def __new__(cls,  #58 (line in Coconut source)
        fastMode: bool=False,  #59 (line in Coconut source)
        failFast: bool=False,  #60 (line in Coconut source)
        verbose: bool=False,  #61 (line in Coconut source)
        interactivePrint: _coconut.typing.Callable[[T.Any], str]=repr):  #62 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (fastMode, failFast, verbose, interactivePrint))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #58 (line in Coconut source)
        _field_defaults = {"fastMode": __new__.__defaults__[0], "failFast": __new__.__defaults__[1], "verbose": __new__.__defaults__[2], "interactivePrint": __new__.__defaults__[3]}  #58 (line in Coconut source)
    __record_syntax__ = True  #70 (line in Coconut source)


    #: defaultConfig :: Config
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fastMode', 'failFast', 'verbose', 'interactivePrint'))  #70 (line in Coconut source)

defaultConfig = Config()  #74 (line in Coconut source)


class Summary(_coconut.NamedTuple("Summary", [("sExamples", 'int'), ("sTried", 'int'), ("sErrors", 'int'), ("sFailures", 'int')])):  #77 (line in Coconut source)
    """
    data Summary = Summary {sExamples, sTried, sErrors, sFailures :: Int}
    """  #80 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ('sExamples', 'sTried', 'sErrors', 'sFailures')  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        sExamples: int  #77 (line in Coconut source)
        sTried: int  #77 (line in Coconut source)
        sErrors: int  #77 (line in Coconut source)
        sFailures: int  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sExamples, sTried, sErrors, sFailures,) = _coconut.data_field_getters(4)  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)
    def __new__(cls, sExamples: int=0, sTried: int=0, sErrors: int=0, sFailures: int=0):  #77 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (sExamples, sTried, sErrors, sFailures))  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #77 (line in Coconut source)
        _field_defaults = {"sExamples": __new__.__defaults__[0], "sTried": __new__.__defaults__[1], "sErrors": __new__.__defaults__[2], "sFailures": __new__.__defaults__[3]}  #77 (line in Coconut source)

    def __mappend__(self, other: Summary) -> Summary:  #81 (line in Coconut source)
        return Summary(*map((_coconut.operator.add), self, other))  #81 (line in Coconut source)


    @staticmethod  #83 (line in Coconut source)
    def __mempty__() -> Summary:  #84 (line in Coconut source)
        return Summary()  #84 (line in Coconut source)


    @_coconut_tco  #86 (line in Coconut source)
    def __show__(self) -> str:  #86 (line in Coconut source)
        return _coconut_tail_call_of(formatSummary)(self)  #86 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sExamples', 'sTried', 'sErrors', 'sFailures'))  #86 (line in Coconut source)

def isSuccess(summary: Summary) -> bool:  #89 (line in Coconut source)
    """
    isSuccess :: Summary -> Bool
    """  #92 (line in Coconut source)
    return summary.sErrors == 0 == summary.sFailures  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSuccess)  #89 (line in Coconut source)


def formatSummary(summary: Summary) -> str:  #96 (line in Coconut source)
    """
    formatSummary :: Summary -> String
    """  #99 (line in Coconut source)
    return "Examples: {}  Tried: {}  Errors: {}  Failures: {}".format(*summary)  #100 (line in Coconut source)


# What to check:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatSummary)  #96 (line in Coconut source)


def expandDirs(path: str) -> T.List[str]:  #106 (line in Coconut source)
    """
    expandDirs :: String -> IO [String]
    -- a directory's .coco files, and .py files that don't come from one, or the path itself
    """  #110 (line in Coconut source)
    if not _os.path.isdir(path):  #111 (line in Coconut source)
        return [path,]  #112 (line in Coconut source)
    files = [  #113 (line in Coconut source)
        _os.path.join(directory, name)  #114 (line in Coconut source)
        for directory, _, names in _os.walk(path)  #115 (line in Coconut source)
        if "__coconut_cache__" not in directory and "__pycache__" not in directory  #116 (line in Coconut source)
        for name in names]  #117 (line in Coconut source)
    return sorted(  #119 (line in Coconut source)
        (file  #120 (line in Coconut source)
        for file in files  #121 (line in Coconut source)
        if file.endswith(".coco")  #122 (line in Coconut source)
        or (file.endswith(".py") and file[:-3] + ".coco" not in files)))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expandDirs)  #106 (line in Coconut source)


def _read(path: str) -> str:  #127 (line in Coconut source)
    with open(path, encoding="utf-8") as file:  #128 (line in Coconut source)
        return file.read()  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #127 (line in Coconut source)


def _source_of(name: str) -> str:  #132 (line in Coconut source)
    """The file of a module that's given by its path or its name."""  #133 (line in Coconut source)
    if name.endswith((".coco", ".py")):  #134 (line in Coconut source)
        return name  #135 (line in Coconut source)
    from importlib.util import find_spec  #136 (line in Coconut source)
    spec = find_spec(name)  #137 (line in Coconut source)
    if spec is None or spec.origin is None or not spec.origin.endswith(".py"):  #138 (line in Coconut source)
        raise ImportError(  #139 (line in Coconut source)
            f"{name} is neither a file, a directory, nor a module with a source")  #140 (line in Coconut source)
    coco = spec.origin[:-3] + ".coco"  #142 (line in Coconut source)
    return coco if _os.path.exists(coco) else spec.origin  #143 (line in Coconut source)


# Running it:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_source_of)  #132 (line in Coconut source)


def _report(message: str) -> None:  #149 (line in Coconut source)
    print(message, file=_sys.stderr)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_report)  #149 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def _lines(  #153 (line in Coconut source)
    output: str) -> _coconut.typing.Sequence[str]:  #154 (line in Coconut source)
    if output.endswith("\n"):  #155 (line in Coconut source)
        return output.split("\n")[:-1]  #155 (line in Coconut source)
    if output:  #156 (line in Coconut source)
        return _coconut_tail_call_of(output.split)("\n")  #156 (line in Coconut source)
    return []  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lines)  #153 (line in Coconut source)


if TYPE_CHECKING:  #160 (line in Coconut source)
    def _outcome(repl: Interpreter, scope: T.Dict[str, T.Any], test: DocTest) -> _coconut.typing.Optional[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[str]])]:  #160 (line in Coconut source)
        """Runs a test, and says what kind of problem there is, and more about it."""  #160 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #160 (line in Coconut source)
            if _coconut.isinstance(test, _coconut.unhandled_data_type(Example, 2)[0] or Example) or _coconut.isinstance(test, _coconut.unhandled_data_type(Property, 1)[0] or Property):  #160 (line in Coconut source)
                pass  #160 (line in Coconut source)
            else:  #160 (line in Coconut source)
                _coconut.match_must_be_total(test)  #160 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Example, 'Example', 2)  # type: _coconut_matched_fields  #163 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Property, 'Property', 1)  # type: _coconut_matched_fields  #172 (line in Coconut source)
        if _coconut.isinstance(test, Example):  #163 (line in Coconut source)
            _coconut_case_expression_0 = _coconut.data_fields_tuple(_coconut.fields_of(Example)(test))[0]  #163 (line in Coconut source)
            expected = _coconut.data_fields_tuple(_coconut.fields_of(Example)(test))[1]  #163 (line in Coconut source)
            _coconut_case_match_to_0 = safeEval(repl, scope, _coconut_case_expression_0)  #164 (line in Coconut source)
            _coconut_case_match_check_0 = False  # type: _coconut.bool  #165 (line in Coconut source)
            if TYPE_CHECKING:  #165 (line in Coconut source)
                _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #165 (line in Coconut source)
                _coconut_case__coconut_match_set_name_problem_0 = _coconut.unmatched  #165 (line in Coconut source)
                _coconut_case_problem_0 = _coconut.unmatched  #165 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #165 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #165 (line in Coconut source)
                if _coconut_match_temp_0 is not None:  #165 (line in Coconut source)
                    _coconut_case__coconut_match_set_name_problem_0 = _coconut_match_temp_0[0]  #165 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #165 (line in Coconut source)
            if _coconut_case_match_check_0:  #165 (line in Coconut source)
                _coconut_case_problem_0 = _coconut_case__coconut_match_set_name_problem_0  #165 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #165 (line in Coconut source)
                return ("error", [_coconut_case_problem_0,])  #166 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #167 (line in Coconut source)
                if TYPE_CHECKING:  #167 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #167 (line in Coconut source)
                    _coconut_match_set_name_output = _coconut.unmatched  #167 (line in Coconut source)
                    output = _coconut.unmatched  #167 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #167 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #167 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #167 (line in Coconut source)
                        _coconut_match_set_name_output = _coconut_match_temp_1[0]  #167 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #167 (line in Coconut source)
                if _coconut_case_match_check_0:  #167 (line in Coconut source)
                    output = _coconut_match_set_name_output  #167 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #167 (line in Coconut source)
                    result = mkResult(expected, _lines(output))  #168 (line in Coconut source)
                    return (  #169 (line in Coconut source)
                        ("failure", result.message) if (isinstance)(result, NotEqual) else None)  #170 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #164 (line in Coconut source)
                if TYPE_CHECKING:  #164 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #164 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #164 (line in Coconut source)
                        _coconut.match_already_handled()  #164 (line in Coconut source)
                    else:  #164 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_0)  #164 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_0)  #164 (line in Coconut source)

            return None  #163 (line in Coconut source)
        if _coconut.isinstance(test, Property):  #172 (line in Coconut source)
            _coconut_case_expression_1 = _coconut.data_fields_tuple(_coconut.fields_of(Property)(test))[0]  #172 (line in Coconut source)
            _coconut_case_match_to_1 = runProperty(repl, scope, _coconut_case_expression_1)  #173 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #174 (line in Coconut source)
            if TYPE_CHECKING:  #174 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #174 (line in Coconut source)
                _coconut_case__coconut_match_set_name_problem_1 = _coconut.unmatched  #174 (line in Coconut source)
                _coconut_case_problem_1 = _coconut.unmatched  #174 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, PropertyError if TYPE_CHECKING or _coconut_type(PropertyError) is _coconut_type else _coconut_checkable(PropertyError)):  #174 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, PropertyError, 'PropertyError', 1)  # type: _coconut_matched_fields  #174 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #174 (line in Coconut source)
                    _coconut_case__coconut_match_set_name_problem_1 = _coconut_match_temp_2[0]  #174 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #174 (line in Coconut source)
            if _coconut_case_match_check_1:  #174 (line in Coconut source)
                _coconut_case_problem_1 = _coconut_case__coconut_match_set_name_problem_1  #174 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #174 (line in Coconut source)
                return ("error", [_coconut_case_problem_1,])  #175 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #176 (line in Coconut source)
                if TYPE_CHECKING:  #176 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #176 (line in Coconut source)
                    _coconut_case__coconut_match_set_name_problem_1 = _coconut.unmatched  #176 (line in Coconut source)
                    _coconut_case_problem_1 = _coconut.unmatched  #176 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, PropertyFailure if TYPE_CHECKING or _coconut_type(PropertyFailure) is _coconut_type else _coconut_checkable(PropertyFailure)):  #176 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, PropertyFailure, 'PropertyFailure', 1)  # type: _coconut_matched_fields  #176 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #176 (line in Coconut source)
                        _coconut_case__coconut_match_set_name_problem_1 = _coconut_match_temp_3[0]  #176 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #176 (line in Coconut source)
                if _coconut_case_match_check_1:  #176 (line in Coconut source)
                    _coconut_case_problem_1 = _coconut_case__coconut_match_set_name_problem_1  #176 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #176 (line in Coconut source)
                    return ("failure", [_coconut_case_problem_1,])  #177 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #178 (line in Coconut source)
                return None  #179 (line in Coconut source)



            return None  #172 (line in Coconut source)
        raise _coconut.NotImplementedError  #160 (line in Coconut source)
else:  #160 (line in Coconut source)
    @_coconut_match_params('3 repl, scope, test', {"repl": 'Interpreter', "scope": 'T.Dict[str, T.Any]', "test": 'DocTest', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[str]])]'})  #160 (line in Coconut source)
    def _outcome(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #160 (line in Coconut source)
        """Runs a test, and says what kind of problem there is, and more about it."""  #160 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #160 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #160 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #160 (line in Coconut source)
        if not _coconut_match_check_0:  #163 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("repl" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs):  #163 (line in Coconut source)
                _coconut_match_set_name_repl = _coconut_match_args[0]  #163 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[1]  #163 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2]  #163 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Example if TYPE_CHECKING or _coconut_type(Example) is _coconut_type else _coconut_checkable(Example)):  #163 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Example, 'Example', 2)  # type: _coconut_matched_fields  #163 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #163 (line in Coconut source)
                        _coconut_match_set_name_expression = _coconut_match_temp_5[0]  #163 (line in Coconut source)
                        _coconut_match_set_name_expected = _coconut_match_temp_5[1]  #163 (line in Coconut source)
                        if not _coconut_match_kwargs:  #163 (line in Coconut source)
                            _coconut_match_check_0 = True  #163 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #163 (line in Coconut source)
                        _coconut_match_check_0 = None  #163 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Example, 'Example', 2, ())  #163 (line in Coconut source)
            if _coconut_match_check_0:  #163 (line in Coconut source)
                repl = _coconut_match_set_name_repl  #163 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #163 (line in Coconut source)
                expression = _coconut_match_set_name_expression  #163 (line in Coconut source)
                expected = _coconut_match_set_name_expected  #163 (line in Coconut source)

                _coconut_case_match_to_0 = safeEval(repl, scope, expression)  #164 (line in Coconut source)
                _coconut_case_match_check_0 = False  # type: _coconut.bool  #165 (line in Coconut source)
                if TYPE_CHECKING:  #165 (line in Coconut source)
                    _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #165 (line in Coconut source)
                    _coconut_match_set_name_problem = _coconut.unmatched  #165 (line in Coconut source)
                    problem = _coconut.unmatched  #165 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #165 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #165 (line in Coconut source)
                    if _coconut_match_temp_0 is not None:  #165 (line in Coconut source)
                        _coconut_match_set_name_problem = _coconut_match_temp_0[0]  #165 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #165 (line in Coconut source)
                if _coconut_case_match_check_0:  #165 (line in Coconut source)
                    problem = _coconut_match_set_name_problem  #165 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #165 (line in Coconut source)
                    return ("error", [problem,])  #166 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #167 (line in Coconut source)
                    if TYPE_CHECKING:  #167 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #167 (line in Coconut source)
                        _coconut_match_set_name_output = _coconut.unmatched  #167 (line in Coconut source)
                        output = _coconut.unmatched  #167 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #167 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #167 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #167 (line in Coconut source)
                            _coconut_match_set_name_output = _coconut_match_temp_1[0]  #167 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #167 (line in Coconut source)
                    if _coconut_case_match_check_0:  #167 (line in Coconut source)
                        output = _coconut_match_set_name_output  #167 (line in Coconut source)
                    if _coconut_case_match_check_0 is True:  #167 (line in Coconut source)
                        result = mkResult(expected, _lines(output))  #168 (line in Coconut source)
                        return (("failure", result.message) if (isinstance)(result, NotEqual) else None)  #170 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #164 (line in Coconut source)
                    if TYPE_CHECKING:  #164 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #164 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #164 (line in Coconut source)
                            _coconut.match_already_handled()  #164 (line in Coconut source)
                        else:  #164 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_0)  #164 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_0)  #164 (line in Coconut source)


        if not _coconut_match_check_0:  #172 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("repl" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs):  #172 (line in Coconut source)
                _coconut_match_set_name_repl = _coconut_match_args[0]  #172 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[1]  #172 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2]  #172 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Property if TYPE_CHECKING or _coconut_type(Property) is _coconut_type else _coconut_checkable(Property)):  #172 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Property, 'Property', 1)  # type: _coconut_matched_fields  #172 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #172 (line in Coconut source)
                        _coconut_match_set_name_expression = _coconut_match_temp_7[0]  #172 (line in Coconut source)
                        if not _coconut_match_kwargs:  #172 (line in Coconut source)
                            _coconut_match_check_0 = True  #172 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #172 (line in Coconut source)
                        _coconut_match_check_0 = None  #172 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Property, 'Property', 1, ())  #172 (line in Coconut source)
            if _coconut_match_check_0:  #172 (line in Coconut source)
                repl = _coconut_match_set_name_repl  #172 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #172 (line in Coconut source)
                expression = _coconut_match_set_name_expression  #172 (line in Coconut source)

                _coconut_case_match_to_1 = runProperty(repl, scope, expression)  #173 (line in Coconut source)
                _coconut_case_match_check_1 = False  # type: _coconut.bool  #174 (line in Coconut source)
                if TYPE_CHECKING:  #174 (line in Coconut source)
                    _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #174 (line in Coconut source)
                    _coconut_match_set_name_problem = _coconut.unmatched  #174 (line in Coconut source)
                    problem = _coconut.unmatched  #174 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, PropertyError if TYPE_CHECKING or _coconut_type(PropertyError) is _coconut_type else _coconut_checkable(PropertyError)):  #174 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, PropertyError, 'PropertyError', 1)  # type: _coconut_matched_fields  #174 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #174 (line in Coconut source)
                        _coconut_match_set_name_problem = _coconut_match_temp_2[0]  #174 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #174 (line in Coconut source)
                if _coconut_case_match_check_1:  #174 (line in Coconut source)
                    problem = _coconut_match_set_name_problem  #174 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #174 (line in Coconut source)
                    return ("error", [problem,])  #175 (line in Coconut source)
                if _coconut_case_match_check_1 is False:  #176 (line in Coconut source)
                    if TYPE_CHECKING:  #176 (line in Coconut source)
                        _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #176 (line in Coconut source)
                        _coconut_match_set_name_problem = _coconut.unmatched  #176 (line in Coconut source)
                        problem = _coconut.unmatched  #176 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, PropertyFailure if TYPE_CHECKING or _coconut_type(PropertyFailure) is _coconut_type else _coconut_checkable(PropertyFailure)):  #176 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, PropertyFailure, 'PropertyFailure', 1)  # type: _coconut_matched_fields  #176 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #176 (line in Coconut source)
                            _coconut_match_set_name_problem = _coconut_match_temp_3[0]  #176 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #176 (line in Coconut source)
                    if _coconut_case_match_check_1:  #176 (line in Coconut source)
                        problem = _coconut_match_set_name_problem  #176 (line in Coconut source)
                    if _coconut_case_match_check_1 is True:  #176 (line in Coconut source)
                        return ("failure", [problem,])  #177 (line in Coconut source)
                if _coconut_case_match_check_1 is False:  #178 (line in Coconut source)
                    return None  #179 (line in Coconut source)



        if not _coconut_match_check_0:  #160 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _outcome', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #160 (line in Coconut source)




def _run_one(  #182 (line in Coconut source)
    config: Config,  #183 (line in Coconut source)
    repl: Interpreter,  #184 (line in Coconut source)
    scope: T.Dict[str, T.Any],  #185 (line in Coconut source)
    test: Located[DocTest]  #186 (line in Coconut source)
    ) -> Summary:  #187 (line in Coconut source)
    """Runs a test, and reports how it went."""  #188 (line in Coconut source)
    kind = "example" if (isinstance)(test.unLoc, Example) else "property"  #189 (line in Coconut source)
    expression = test.unLoc.expression  #190 (line in Coconut source)
    if config.verbose:  #191 (line in Coconut source)
        _report(f"### Started execution at {test.location}.\n### {kind}:\n{expression}")  #192 (line in Coconut source)
    problem = _outcome(repl, scope, test.unLoc)  #193 (line in Coconut source)
    if problem is None:  #194 (line in Coconut source)
        if config.verbose:  #195 (line in Coconut source)
            _report("### Successful!\n")  #196 (line in Coconut source)
        return Summary(sTried=1)  #197 (line in Coconut source)
    how, message = problem  #198 (line in Coconut source)
    _report(  #199 (line in Coconut source)
        "\n".join([f"{test.location}: {how} in expression `{expression}'", *message, ""]))  #200 (line in Coconut source)
    return Summary(  #202 (line in Coconut source)
        sTried=1, sErrors=int(how == "error"), sFailures=int(how == "failure"))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_one)  #182 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def _run_each(  #207 (line in Coconut source)
    stops: bool,  #208 (line in Coconut source)
    tests: _coconut.typing.Sequence[(_coconut.typing.Callable[[], Summary])],  #209 (line in Coconut source)
    so_far: Summary=Summary()  #210 (line in Coconut source)
    ) -> Summary:  #211 (line in Coconut source)
    """Adds up tests, maybe only up to the first that fails."""  #212 (line in Coconut source)
    while True:  #207 (line in Coconut source)
        if not tests or (stops and not isSuccess(so_far)):  #213 (line in Coconut source)
            return so_far  #214 (line in Coconut source)
        try:  #215 (line in Coconut source)
            _coconut_tre_check_0 = _run_each is _coconut_recursive_func_0  #215 (line in Coconut source)
        except _coconut.NameError:  #215 (line in Coconut source)
            _coconut_tre_check_0 = False  #215 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #215 (line in Coconut source)
            (stops, tests, so_far,) = (stops, tests[1:], so_far.__mappend__(tests[0]()),)  #215 (line in Coconut source)
            continue  #215 (line in Coconut source)
        else:  #215 (line in Coconut source)
            return _coconut_tail_call_of(_run_each)(stops, tests[1:], so_far.__mappend__(tests[0]()))  #215 (line in Coconut source)
        return None  #207 (line in Coconut source)


_coconut_recursive_func_0 = _run_each  #207 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_each)  #207 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def _run_property(  #218 (line in Coconut source)
    config: Config,  #219 (line in Coconut source)
    repl: Interpreter,  #220 (line in Coconut source)
    new_scope: _coconut.typing.Callable[[], T.Dict[str, T.Any]],  #221 (line in Coconut source)
    test: Located[DocTest]  #222 (line in Coconut source)
    ) -> Summary:  #223 (line in Coconut source)
    return _coconut_tail_call_of(_run_one)(config, repl, new_scope(), test)  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_property)  #218 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def _run_group(  #227 (line in Coconut source)
    config: Config,  #228 (line in Coconut source)
    repl: Interpreter,  #229 (line in Coconut source)
    new_scope: _coconut.typing.Callable[[], T.Dict[str, T.Any]],  #230 (line in Coconut source)
    tests: _coconut.typing.Sequence[Located[DocTest]]  #231 (line in Coconut source)
    ) -> Summary:  #232 (line in Coconut source)
    """The examples in one piece of documentation, and then its properties."""  #233 (line in Coconut source)
    examples = [test for test in tests if (isinstance)(test.unLoc, Example)]  #234 (line in Coconut source)
    properties = [test for test in tests if (isinstance)(test.unLoc, Property)]  #235 (line in Coconut source)
    scope = new_scope()  #236 (line in Coconut source)
    return _coconut_tail_call_of(_run_each)(  #237 (line in Coconut source)
        config.failFast, [  #238 (line in Coconut source)
            lambda: _run_each(  #240 (line in Coconut source)
                True, [_coconut_partial(_run_one, config, repl, scope, test) for test in examples]),  #241 (line in Coconut source)
            *[_coconut_partial(_run_property, config, repl, new_scope, test) for test in properties]])  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_group)  #227 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def _run_module(  #248 (line in Coconut source)
    config: Config,  #249 (line in Coconut source)
    repl: Interpreter,  #250 (line in Coconut source)
    module: Module[T.List[Located[DocTest]]]  #251 (line in Coconut source)
    ) -> Summary:  #252 (line in Coconut source)
    """A module's groups, unless its setup fails."""  #253 (line in Coconut source)
    setup = maybe([], ident, module.moduleSetup)  #254 (line in Coconut source)
    shared = newScope(repl)  #255 (line in Coconut source)

    @_coconut_tco  #257 (line in Coconut source)
    def fresh() -> T.Dict[str, T.Any]:  #257 (line in Coconut source)
        if config.fastMode:  #257 (line in Coconut source)
            return shared  #257 (line in Coconut source)
        return _coconut_tail_call_of(newScope)(repl)  #257 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(fresh, None, lambda: {"T": lambda: T, "str": lambda: str})  #257 (line in Coconut source)


    def ready() -> T.Dict[str, T.Any]:  #259 (line in Coconut source)
        scope = fresh()  #260 (line in Coconut source)
        consume(  #261 (line in Coconut source)
            (safeEval(repl, scope, test.unLoc.expression)  #262 (line in Coconut source)
            for test in setup  #263 (line in Coconut source)
            if (isinstance)(test.unLoc, Example)))  #264 (line in Coconut source)
        return scope  #266 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ready, None, lambda: {"T": lambda: T, "str": lambda: str})  #259 (line in Coconut source)


    done = _run_group(config, repl, fresh, setup)  #268 (line in Coconut source)
    if not isSuccess(done):  #269 (line in Coconut source)
        return done  #270 (line in Coconut source)
    return _coconut_tail_call_of(_run_each)(  #271 (line in Coconut source)
        config.failFast,  #272 (line in Coconut source)
        [_coconut_partial(_run_group, config, repl, ready, tests) for tests in module.moduleContent],  #273 (line in Coconut source)
        done)  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_module)  #248 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def _parsed(file: str) -> Module[T.List[Located[DocTest]]]:  #278 (line in Coconut source)
    return _coconut_tail_call_of(parseModule)(extractFrom(file, file, _read(file)))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed)  #278 (line in Coconut source)


def _run_modules(config: Config, names: _coconut.typing.Sequence[str]) -> Summary:  #282 (line in Coconut source)
    parsed = [  #283 (line in Coconut source)
        module  #284 (line in Coconut source)
        for name in names  #285 (line in Coconut source)
        for path in expandDirs(name)  #286 (line in Coconut source)
        for module in (_parsed(_source_of(path)),)  #287 (line in Coconut source)
        if module.moduleContent or module.moduleSetup != nothing]  #288 (line in Coconut source)
    tried = _run_each(  #290 (line in Coconut source)
        config.failFast, [_coconut_partial(_load_and_run, config, module) for module in parsed])  #291 (line in Coconut source)
    if config.verbose:  #293 (line in Coconut source)
        _report("# Final summary:")  #294 (line in Coconut source)
    result = tried._replace(sExamples=sum(map(_count, parsed)))  #295 (line in Coconut source)
    _report(formatSummary(result))  #296 (line in Coconut source)
    return result  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_modules)  #282 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def _load_and_run(config: Config, module: Module[T.List[Located[DocTest]]]) -> Summary:  #300 (line in Coconut source)
    file = module.moduleName  #301 (line in Coconut source)
    return _coconut_tail_call_of(_run_module)(  #302 (line in Coconut source)
        config,  #303 (line in Coconut source)
        newInterpreter(loadModule(file), _read(file), config.interactivePrint),  #304 (line in Coconut source)
        module)  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_load_and_run)  #300 (line in Coconut source)


def _count(module: Module[T.List[Located[DocTest]]]) -> int:  #309 (line in Coconut source)
    return sum(_coconut.map(len, module.moduleContent)) + maybe(0, len, module.moduleSetup)  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_count)  #309 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def doctestWithResult(config: Config, names: _coconut.typing.Sequence[str]) -> IO[Summary]:  #313 (line in Coconut source)
    """
    doctestWithResult :: Config -> IO Summary
    -- checks files, directories, and modules (by their names), and reports on stderr
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _run_modules(config, names))  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doctestWithResult)  #313 (line in Coconut source)


usage = """Usage:
  doctest [ --fast | --fail-fast | --interactive-print=show | --verbose | FILE | DIRECTORY | MODULE ]...
  doctest --help

Options:
  --fast                    keep variables from one example group to the next
  --fail-fast               abort on first failure
  --interactive-print=show  print values as Haskell does
  --verbose                 print each test as it is run
  --help                    display this help and exit
"""  #331 (line in Coconut source)

_OPTIONS: T.Mapping[str, _coconut.typing.Callable[[Config], Config]] = {  #333 (line in Coconut source)
    "--fast": ((lambda _coconut_obj: _coconut_obj._replace(fastMode=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", fastMode=True)),  #334 (line in Coconut source)
    "--fail-fast": ((lambda _coconut_obj: _coconut_obj._replace(failFast=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", failFast=True)),  #335 (line in Coconut source)
    "--verbose": ((lambda _coconut_obj: _coconut_obj._replace(verbose=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", verbose=True)),  #336 (line in Coconut source)
    "--interactive-print=show": _coconut.operator.methodcaller("_replace", interactivePrint=show)}  #337 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #333 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def doctest(args: _coconut.typing.Sequence[str]) -> IO[Unit]:  #341 (line in Coconut source)
    """
    doctest :: [String] -> IO ()
    -- what the command does with its arguments: checks what they name, and exits with
    --  ExitFailure 1 if anything isn't as expected
    """  #346 (line in Coconut source)
    unknown = [  #347 (line in Coconut source)
        arg for arg in args if arg.startswith("-") and arg not in (*_OPTIONS, "--help")]  #348 (line in Coconut source)
    names = [arg for arg in args if not arg.startswith("-")]  #350 (line in Coconut source)
    if "--help" in args:  #351 (line in Coconut source)
        return _coconut_tail_call_of(putStr)(usage)  #352 (line in Coconut source)
    if unknown or not names:  #353 (line in Coconut source)
        problem = f"unrecognized option `{unknown[0]}'\n" if unknown else ""  #354 (line in Coconut source)
        return _coconut_tail_call_of(IO(lambda: _report(problem + usage)).__bind__)(lambda _: exitFailure)  #355 (line in Coconut source)
    config = reduce(  #356 (line in Coconut source)
        lambda so_far, arg: _OPTIONS.get(arg, ident)(so_far), args, defaultConfig)  #357 (line in Coconut source)
    return _coconut_tail_call_of(doctestWithResult(config, names).__bind__)(  #359 (line in Coconut source)
        lambda summary: IO.__pure__(()) if isSuccess(summary) else exitFailure)  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doctest)  #341 (line in Coconut source)


__all__ = [  #364 (line in Coconut source)
    "doctest", "doctestWithResult", "Config", "defaultConfig", "Summary", "isSuccess",  #365 (line in Coconut source)
    "formatSummary", "expandDirs", "usage"]  #366 (line in Coconut source)
