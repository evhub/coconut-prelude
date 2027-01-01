#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x408ae02d

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Test/DocTest/Interpreter.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.DocTest.Interpreter: runs the Coconut in documentation, as if in the module that it's
in. (Haskell's doctest talks to ghci.)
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


import ast as _ast  #6 (line in Coconut source)
import builtins as _builtins  #7 (line in Coconut source)
import contextlib as _contextlib  #8 (line in Coconut source)
import importlib as _importlib  #9 (line in Coconut source)
import io as _io  #10 (line in Coconut source)
import os as _os  #11 (line in Coconut source)
import re  #12 (line in Coconut source)
import sys as _sys  #13 (line in Coconut source)
import symtable as _symtable  #14 (line in Coconut source)
import textwrap as _textwrap  #15 (line in Coconut source)
import types as _types  #16 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

from prelude.base.io import IO  #19 (line in Coconut source)
from prelude.base.io import unIO  #19 (line in Coconut source)
from prelude.base.types import Either  #20 (line in Coconut source)
from prelude.base.types import Left  #20 (line in Coconut source)
from prelude.base.types import Right  #20 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckWithResult  #21 (line in Coconut source)
from prelude.Test.QuickCheck import stdArgs  #21 (line in Coconut source)
from prelude.Test.QuickCheck import Success  #21 (line in Coconut source)

#: -- where an operator is declared or imported
_OPERATOR = re.compile(r"\boperator[ \t]+([^\s\w,;()]+|`\w+`)")  #24 (line in Coconut source)


class Interpreter(_coconut.NamedTuple("Interpreter", [("names", 'T.Mapping[str, T.Any]'), ("compiler", 'T.Any'), ("show", '_coconut.typing.Callable[[T.Any], str]')])):  #27 (line in Coconut source)
    """
    newtype Interpreter
    -- what's in a module, and a Coconut compiler that knows the operators in its source
    """  #31 (line in Coconut source)


    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('names', 'compiler', 'show')  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        names: T.Mapping[str, T.Any]  #27 (line in Coconut source)
        compiler: T.Any  #27 (line in Coconut source)
        show: _coconut.typing.Callable[[T.Any], str]  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (names, compiler, show,) = _coconut.data_field_getters(3)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('names', 'compiler', 'show'))  #27 (line in Coconut source)

@_coconut_tco  #34 (line in Coconut source)
def _compiler_api() -> T.Any:  #34 (line in Coconut source)
    return _coconut_tail_call_of(_importlib.import_module)("coconut.api")  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compiler_api)  #34 (line in Coconut source)


def _parse(code: str, mode: str, state: T.Any=False) -> str:  #37 (line in Coconut source)
    """Compiles some Coconut. (Whether it could be better written isn't what's checked here.)"""  #38 (line in Coconut source)
    with _compiler_api().collect_warnings():  #39 (line in Coconut source)
        return _compiler_api().parse(code, mode, state=state)  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #37 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def _module_file(path: str) -> _coconut.typing.Optional[(_coconut.typing.Tuple[str, str])]:  #43 (line in Coconut source)
    """The directory to import a file from, and the name to import it by, if it's been compiled."""  #44 (line in Coconut source)
    base, extension = _os.path.splitext(_os.path.abspath(path))  #45 (line in Coconut source)
    if not _os.path.exists(base + ".py"):  #46 (line in Coconut source)
        return None  #47 (line in Coconut source)
    return _coconut_tail_call_of(_in_package)(*_os.path.split(base))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_module_file)  #43 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def _in_package(directory: str, name: str) -> (_coconut.typing.Tuple[str, str]):  #51 (line in Coconut source)
    """The same for a module in a directory, which can be in a package."""  #52 (line in Coconut source)
    while True:  #51 (line in Coconut source)
        _coconut_where_parent_0, _coconut_where_package_0 = _os.path.split(directory)  #58 (line in Coconut source)


        if _os.path.exists(_os.path.join(directory, "__init__.py")):  #55 (line in Coconut source)
            try:  #54 (line in Coconut source)
                _coconut_tre_check_0 = _in_package is _coconut_recursive_func_0  #54 (line in Coconut source)
            except _coconut.NameError:  #54 (line in Coconut source)
                _coconut_tre_check_0 = False  #54 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #54 (line in Coconut source)
                (directory, name,) = (_coconut_where_parent_0, _coconut_where_package_0 if name == "__init__" else f"{_coconut_where_package_0}.{name}",)  #54 (line in Coconut source)
                continue  #54 (line in Coconut source)
            else:  #54 (line in Coconut source)
                return _coconut_tail_call_of(_in_package)(_coconut_where_parent_0, _coconut_where_package_0 if name == "__init__" else f"{_coconut_where_package_0}.{name}")  #54 (line in Coconut source)
        return (directory, name)  #56 (line in Coconut source)
        return None  #51 (line in Coconut source)

_coconut_recursive_func_0 = _in_package  #51 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_package)  #51 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def loadModule(path: str) -> _types.ModuleType:  #61 (line in Coconut source)
    """
    The module in a file. If a .coco file has been compiled (to a .py file next to it), the
    result is imported, and otherwise it's compiled here.
    """  #65 (line in Coconut source)
    found = _module_file(path)  #66 (line in Coconut source)
    if found is None:  #67 (line in Coconut source)
        name = _os.path.splitext(_os.path.basename(path))[0]  #68 (line in Coconut source)
        module = _types.ModuleType(name)  #69 (line in Coconut source)
        module.__file__ = path  # NOQA (as importing it does)  #70 (line in Coconut source)
        with open(path, encoding="utf-8") as file:  #71 (line in Coconut source)
            source = file.read()  #72 (line in Coconut source)
        exec(_parse(source, "sys"), module.__dict__)  #73 (line in Coconut source)
        return module  #74 (line in Coconut source)
    root, module_name = found  #75 (line in Coconut source)
    if root not in _sys.path:  #76 (line in Coconut source)
        _sys.path.insert(0, root)  # NOQA (as running it with Python does)  #77 (line in Coconut source)
    return _coconut_tail_call_of(_importlib.import_module)(module_name)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadModule)  #61 (line in Coconut source)


def newInterpreter(  #81 (line in Coconut source)
    module: _types.ModuleType,  #82 (line in Coconut source)
    source: str,  #83 (line in Coconut source)
    show: _coconut.typing.Callable[[T.Any], str]=repr  #84 (line in Coconut source)
    ) -> Interpreter:  #85 (line in Coconut source)
    """An interpreter for examples in a module, from its source."""  #86 (line in Coconut source)
    compiler = _importlib.import_module("coconut.command").Command()  #87 (line in Coconut source)
    _compiler_api().setup(target="sys", state=compiler)  #88 (line in Coconut source)
    consume(  #89 (line in Coconut source)
        # (some are Coconut's own, which can't be declared again)
        (safe_call(_parse, f"operator {op}", "block", compiler)  #91 (line in Coconut source)
        for op in sorted(frozenset(_OPERATOR.findall(source)))))  #92 (line in Coconut source)
    # (an example can use built-ins that its module doesn't)
    builtins_: T.Dict[str, T.Any] = {}  #95 (line in Coconut source)
    exec(_parse("", "sys"), builtins_)  #96 (line in Coconut source)
    return Interpreter({**builtins_, **module.__dict__}, compiler, show)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newInterpreter)  #81 (line in Coconut source)


def newScope(repl: Interpreter) -> T.Dict[str, T.Any]:  #100 (line in Coconut source)
    """
    What a group of examples starts with: everything in the module. (In Haskell, :reload.)
    """  #103 (line in Coconut source)
    return dict(repl.names)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newScope)  #100 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def _compiled(repl: Interpreter, code: str) -> _ast.Module:  #107 (line in Coconut source)
    return _coconut_tail_call_of(_ast.parse)(_parse(code, "block", repl.compiler))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compiled)  #107 (line in Coconut source)


if TYPE_CHECKING:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    def _block(expression: str) -> Either[str, str]:  #111 (line in Coconut source)
        """What's in a :{ … :}, or an expression."""  #111 (line in Coconut source)

        _coconut_case_item_0 = expression  #114 (line in Coconut source)
        if _coconut.bool():  #114 (line in Coconut source)
            rest = _coconut_sentinel  #114 (line in Coconut source)
            if re.search(r"^[ \t]*:\}\s*\Z", rest, re.M):  #114 (line in Coconut source)
                first, *others = rest[:rest.rindex(":}")].split("\n")  #115 (line in Coconut source)
                return Right(first.strip() + "\n" + _textwrap.dedent("\n".join(others)))  #116 (line in Coconut source)
        _coconut_case_item_1 = expression  #117 (line in Coconut source)
        if _coconut.bool():  #117 (line in Coconut source)
            return Left("unterminated multi-line command")  #117 (line in Coconut source)
        return Right(expression)  #118 (line in Coconut source)


else:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    @_coconut_match_params('0 expression', {"expression": 'str', "return": 'Either[str, str]'})  #111 (line in Coconut source)
    def _block(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #111 (line in Coconut source)
        """What's in a :{ … :}, or an expression."""  #111 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #111 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #111 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #111 (line in Coconut source)
        if not _coconut_match_check_0:  #114 (line in Coconut source)
            if _coconut_match_args_len == 1:  #114 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 2) and (_coconut_match_args[0].startswith(":{")):  #114 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0][2:]  #114 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_0  #114 (line in Coconut source)
                    if not _coconut_match_kwargs:  #114 (line in Coconut source)
                        _coconut_match_check_0 = True  #114 (line in Coconut source)
            if _coconut_match_check_0:  #114 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #114 (line in Coconut source)
                if re.search(r"^[ \t]*:\}\s*\Z", rest, re.M):  #114 (line in Coconut source)

                    first, *others = rest[:rest.rindex(":}")].split("\n")  #115 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(first.strip() + "\n" + _textwrap.dedent("\n".join(others)))  #116 (line in Coconut source)
                else:  #114 (line in Coconut source)
                    _coconut_match_check_0 = False  #114 (line in Coconut source)

        if not _coconut_match_check_0:  #117 (line in Coconut source)
            if _coconut_match_args_len == 1:  #117 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 2) and (_coconut_match_args[0].startswith(":{")):  #117 (line in Coconut source)
                    if not _coconut_match_kwargs:  #117 (line in Coconut source)
                        _coconut_match_check_0 = True  #117 (line in Coconut source)
            if _coconut_match_check_0:  #117 (line in Coconut source)

                return _coconut_tail_call_of(Left)("unterminated multi-line command")  #117 (line in Coconut source)

        if not _coconut_match_check_0:  #118 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("expression" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("expression")  #118 (line in Coconut source)
                _coconut_match_set_name_expression = _coconut_match_temp_1  #118 (line in Coconut source)
                if not _coconut_match_kwargs:  #118 (line in Coconut source)
                    _coconut_match_check_0 = True  #118 (line in Coconut source)
            if _coconut_match_check_0:  #118 (line in Coconut source)
                expression = _coconut_match_set_name_expression  #118 (line in Coconut source)

                return _coconut_tail_call_of(Right)(expression)  #118 (line in Coconut source)



        if _coconut_match_check_0 is False:  #111 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _block', _coconut_match_args, _coconut_match_kwargs)  #111 (line in Coconut source)




def _describe(exc: BaseException) -> str:  #121 (line in Coconut source)
    """What goes wrong, as ghci says it."""  #122 (line in Coconut source)
    return f"*** Exception: {type(exc).__name__}" + (f": {exc}" if str(exc) else "")  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_describe)  #121 (line in Coconut source)


def _run(repl: Interpreter, scope: T.Dict[str, T.Any], code: str) -> None:  #126 (line in Coconut source)
    """Runs some code, and shows the value of its last expression, if there is one."""  #127 (line in Coconut source)
    try:  #128 (line in Coconut source)
        tree = _compiled(repl, code)  #129 (line in Coconut source)
        *before, last = tree.body or [_ast.Pass(),]  #130 (line in Coconut source)
        is_value = (isinstance)(last, _ast.Expr)  #131 (line in Coconut source)
        exec(_as_code(before if is_value else [*before, last]), scope)  #132 (line in Coconut source)
        if is_value:  #133 (line in Coconut source)
            value = eval(_as_expression(T.cast(T.Any, last).value), scope)  #134 (line in Coconut source)
            result = unIO(value) if (isinstance)(value, IO) else value  #135 (line in Coconut source)
            scope["it"] = result  # NOQA (as ghci does)  #136 (line in Coconut source)
            if result is not None and not (type(result) is tuple and not result):  #137 (line in Coconut source)
                print(repl.show(result))  #138 (line in Coconut source)
    except (Exception, SystemExit) as exc:  #139 (line in Coconut source)
        print(_describe(exc))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #126 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def _as_code(statements: T.List[T.Any]) -> T.Any:  #143 (line in Coconut source)
    return _coconut_tail_call_of(compile)(_ast.Module(statements, []), "<doctest>", "exec")  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_code)  #143 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def _as_expression(value: T.Any) -> T.Any:  #147 (line in Coconut source)
    return _coconut_tail_call_of(compile)(_ast.fix_missing_locations(_ast.Expression(value)), "<doctest>", "eval")  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_expression)  #147 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def safeEval(  #151 (line in Coconut source)
    repl: Interpreter,  #152 (line in Coconut source)
    scope: T.Dict[str, T.Any],  #153 (line in Coconut source)
    expression: str  #154 (line in Coconut source)
    ) -> Either[str, str]:  #155 (line in Coconut source)
    """
    safeEval :: Interpreter -> String -> IO (Either String String)
    -- what an example prints, to stdout or stderr. An IO action is run, and what's shown is
    --  its result; None and () aren't shown. An exception is printed like in ghci:
    --  *** Exception: ValueError: message
    """  #161 (line in Coconut source)
    _coconut_case_match_to_0 = _block(expression)  #162 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #163 (line in Coconut source)
    if TYPE_CHECKING:  #163 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #163 (line in Coconut source)
        _coconut_match_set_name_message = _coconut.unmatched  #163 (line in Coconut source)
        message = _coconut.unmatched  #163 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #163 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #163 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #163 (line in Coconut source)
            _coconut_match_set_name_message = _coconut_match_temp_2[0]  #163 (line in Coconut source)
            _coconut_case_match_check_0 = True  #163 (line in Coconut source)
    if _coconut_case_match_check_0:  #163 (line in Coconut source)
        message = _coconut_match_set_name_message  #163 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #163 (line in Coconut source)
        return _coconut_tail_call_of(Left)(message)  #164 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #165 (line in Coconut source)
        if TYPE_CHECKING:  #165 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #165 (line in Coconut source)
            _coconut_match_set_name_code = _coconut.unmatched  #165 (line in Coconut source)
            code = _coconut.unmatched  #165 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #165 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #165 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #165 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_temp_3[0]  #165 (line in Coconut source)
                _coconut_case_match_check_0 = True  #165 (line in Coconut source)
        if _coconut_case_match_check_0:  #165 (line in Coconut source)
            code = _coconut_match_set_name_code  #165 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #165 (line in Coconut source)
            output = _io.StringIO()  #166 (line in Coconut source)
            with _contextlib.redirect_stdout(output), _contextlib.redirect_stderr(  #167 (line in Coconut source)
                output):  #168 (line in Coconut source)
                _run(repl, scope, code)  #170 (line in Coconut source)
            return _coconut_tail_call_of(Right)(output.getvalue())  #171 (line in Coconut source)


    # Properties:


    if _coconut_case_match_check_0 is False:  #162 (line in Coconut source)
        if TYPE_CHECKING:  #162 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #162 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #162 (line in Coconut source)
                _coconut.match_already_handled()  #162 (line in Coconut source)
            else:  #162 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #162 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #162 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(safeEval)  #151 (line in Coconut source)


class _coconut_union_PropertyResult(_coconut.union_base):  #177 (line in Coconut source)
    """
    data PropertyResult = Success | Failure String | Error String
    """  #180 (line in Coconut source)
    __slots__ = ()  #177 (line in Coconut source)
    if TYPE_CHECKING:  #177 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PropertySuccess], _coconut.typing.Type[PropertyFailure], _coconut.typing.Type[PropertyError]], ...]]'  #177 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PropertyResult]]'  #177 (line in Coconut source)
    else:  #177 (line in Coconut source)
        _coconut_union_variants = ('PropertySuccess', 'PropertyFailure', 'PropertyError')  #177 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_PropertyResult = _coconut.class_named(_coconut_py_str('PropertyResult'))(_coconut_union_PropertyResult)  #177 (line in Coconut source)
class PropertySuccess(_coconut_union_PropertyResult, _coconut.collections.namedtuple("PropertySuccess", ()), _coconut.union_variant):  #181 (line in Coconut source)
    __slots__ = ()  #181 (line in Coconut source)
    _coconut_is_data = True  #181 (line in Coconut source)
    __match_args__ = ()  #181 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #181 (line in Coconut source)
    def __eq__(self, other):  #181 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #181 (line in Coconut source)
    def __hash__(self):  #181 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #181 (line in Coconut source)
    if not TYPE_CHECKING:  #181 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #181 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #181 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #181 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #181 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #181 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #181 (line in Coconut source)

class PropertyFailure(_coconut_union_PropertyResult, _coconut.NamedTuple("PropertyFailure", [("message", 'str')]), _coconut.union_variant):  #182 (line in Coconut source)
    __slots__ = ()  #182 (line in Coconut source)
    _coconut_is_data = True  #182 (line in Coconut source)
    __match_args__ = ('message',)  #182 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #182 (line in Coconut source)
    def __eq__(self, other):  #182 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #182 (line in Coconut source)
    def __hash__(self):  #182 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #182 (line in Coconut source)
    if not TYPE_CHECKING:  #182 (line in Coconut source)
        message: str  #182 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #182 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #182 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #182 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #182 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #182 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #182 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #182 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #182 (line in Coconut source)
class PropertyError(_coconut_union_PropertyResult, _coconut.NamedTuple("PropertyError", [("message", 'str')]), _coconut.union_variant):  #183 (line in Coconut source)
    __slots__ = ()  #183 (line in Coconut source)
    _coconut_is_data = True  #183 (line in Coconut source)
    __match_args__ = ('message',)  #183 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #183 (line in Coconut source)
    def __eq__(self, other):  #183 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #183 (line in Coconut source)
    def __hash__(self):  #183 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #183 (line in Coconut source)
    if not TYPE_CHECKING:  #183 (line in Coconut source)
        message: str  #183 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #183 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #183 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #183 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #183 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #183 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #183 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #183 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #183 (line in Coconut source)


if TYPE_CHECKING:  #177 (line in Coconut source)
    PropertyResult: _coconut.typing.TypeAlias = PropertySuccess | PropertyFailure | PropertyError  #177 (line in Coconut source)
else:  #177 (line in Coconut source)
    _coconut_union_PropertyResult.__union_variants__ = (PropertySuccess, PropertyFailure, PropertyError)  #177 (line in Coconut source)
    _coconut_union_PropertyResult.__union__ = _coconut_union_PropertyResult  #177 (line in Coconut source)
    PropertyResult = _coconut_union_PropertyResult  #177 (line in Coconut source)

@_coconut_tco  #186 (line in Coconut source)
def _globals_in(table: _symtable.SymbolTable) -> frozenset[str]:  #186 (line in Coconut source)
    """The names that some code gets from outside of it."""  #187 (line in Coconut source)
    return _coconut_tail_call_of(frozenset(  #188 (line in Coconut source)
        (symbol.get_name()  #189 (line in Coconut source)
        for symbol in table.get_symbols()  #190 (line in Coconut source)
        if symbol.is_referenced()  #191 (line in Coconut source)
        and (symbol.is_global() or table.get_type() == "module"))  #192 (line in Coconut source)
        ).union)(*map(_globals_in, table.get_children()))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_globals_in)  #186 (line in Coconut source)


def freeVariables(scope: T.Mapping[str, T.Any], expression: _ast.expr) -> T.List[str]:  #196 (line in Coconut source)
    """
    freeVariables :: Interpreter -> String -> IO [String]
    -- the names in an expression that don't mean anything, in order
    """  #200 (line in Coconut source)
    used = _globals_in(_symtable.symtable(_ast.unparse(expression), "<doctest>", "exec"))  #201 (line in Coconut source)
    names = [  #202 (line in Coconut source)
        node.id  #203 (line in Coconut source)
        for node in sorted(  #204 (line in Coconut source)
            (node for node in _ast.walk(expression) if (isinstance)(node, _ast.Name)),  #205 (line in Coconut source)
            key=lambda node: (node.lineno, node.col_offset))  #206 (line in Coconut source)
        if node.id in used and node.id not in scope and not hasattr(_builtins, node.id)]  #208 (line in Coconut source)
    return list(dict.fromkeys(names))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(freeVariables)  #196 (line in Coconut source)


def _with_types(func: T.Any) -> T.Any:  #213 (line in Coconut source)
    """A function whose parameters are ints if nothing says what they are, as in polyQuickCheck."""  #214 (line in Coconut source)
    if not (isinstance)(func, _types.FunctionType):  #215 (line in Coconut source)
        return func  #216 (line in Coconut source)
    names = func.__code__.co_varnames[:func.__code__.co_argcount]  #217 (line in Coconut source)
    typed = _types.FunctionType(  #218 (line in Coconut source)
        func.__code__,  #219 (line in Coconut source)
        func.__globals__,  #220 (line in Coconut source)
        func.__name__,  #221 (line in Coconut source)
        func.__defaults__,  #222 (line in Coconut source)
        func.__closure__)  #223 (line in Coconut source)
    typed.__annotations__ = {**dict.fromkeys(names, int), **func.__annotations__}  # NOQA (it's new)  #225 (line in Coconut source)
    return typed  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_types)  #213 (line in Coconut source)


def runProperty(  #229 (line in Coconut source)
    repl: Interpreter,  #230 (line in Coconut source)
    scope: T.Dict[str, T.Any],  #231 (line in Coconut source)
    expression: str  #232 (line in Coconut source)
    ) -> PropertyResult:  #233 (line in Coconut source)
    """
    runProperty :: Interpreter -> Expression -> IO PropertyResult
    -- checks a property with QuickCheck: a function with annotated parameters, or an
    --  expression, whose free variables are arbitrary ints
    """  #238 (line in Coconut source)
    try:  #239 (line in Coconut source)
        tree = _compiled(repl, expression)  #240 (line in Coconut source)
        *before, last = tree.body  #241 (line in Coconut source)
        if not (isinstance)(last, _ast.Expr):  #242 (line in Coconut source)
            return PropertyError("a property has to be an expression")  #243 (line in Coconut source)
        exec(_as_code(before), scope)  #244 (line in Coconut source)
        value = T.cast(T.Any, last).value  #245 (line in Coconut source)
        names = freeVariables(scope, value)  #246 (line in Coconut source)
        prop = eval(_as_expression(_lambda(names, value) if names else value), scope)  #247 (line in Coconut source)
    except Exception as exc:  #248 (line in Coconut source)
        return PropertyError(_describe(exc))  #249 (line in Coconut source)
    result = unIO(  #250 (line in Coconut source)
        quickCheckWithResult(stdArgs._replace(chatty=False), _with_types(prop)))  #251 (line in Coconut source)
    return PropertySuccess() if (isinstance)(result, Success) else PropertyFailure(  #253 (line in Coconut source)
        result.output.strip())  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runProperty)  #229 (line in Coconut source)


@_coconut_tco  #258 (line in Coconut source)
def _lambda(names: _coconut.typing.Sequence[str], body: _ast.expr) -> _ast.expr:  #258 (line in Coconut source)
    return _coconut_tail_call_of(_ast.Lambda)(  #259 (line in Coconut source)
        _ast.arguments(  #260 (line in Coconut source)
            posonlyargs=[],  #261 (line in Coconut source)
            args=[_ast.arg(name, None) for name in names],  #262 (line in Coconut source)
            kwonlyargs=[],  #263 (line in Coconut source)
            kw_defaults=[],  #264 (line in Coconut source)
            defaults=[]),  #265 (line in Coconut source)
        body)  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lambda)  #258 (line in Coconut source)


__all__ = [  #271 (line in Coconut source)
    "Interpreter",  #272 (line in Coconut source)
    "loadModule",  #273 (line in Coconut source)
    "newInterpreter",  #274 (line in Coconut source)
    "newScope",  #275 (line in Coconut source)
    "safeEval",  #276 (line in Coconut source)
    "PropertyResult",  #277 (line in Coconut source)
    "PropertySuccess",  #278 (line in Coconut source)
    "PropertyFailure",  #279 (line in Coconut source)
    "PropertyError",  #280 (line in Coconut source)
    "freeVariables",  #281 (line in Coconut source)
    "runProperty"]  #282 (line in Coconut source)
