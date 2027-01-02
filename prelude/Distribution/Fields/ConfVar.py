#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4e9249c1

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/Fields/ConfVar.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.Fields.ConfVar: reads the conditions of .cabal files' if sections.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.Distribution.Compiler import CompilerFlavor  #7 (line in Coconut source)
from prelude.Distribution.Fields.Field import SecArgName  #8 (line in Coconut source)
from prelude.Distribution.Fields.Field import SecArgOther  #8 (line in Coconut source)
from prelude.Distribution.Fields.Field import Section  #8 (line in Coconut source)
from prelude.Distribution.Fields.Field import SectionArg  #8 (line in Coconut source)
from prelude.Distribution.Fields.ParseResult import ParseResult  #14 (line in Coconut source)
from prelude.Distribution.Fields.ParseResult import parseFailure  #14 (line in Coconut source)
from prelude.Distribution.Fields.Parser import readFields  #15 (line in Coconut source)
from prelude.Distribution.Parsec import ParsecParser  #16 (line in Coconut source)
from prelude.Distribution.Parsec import parsec  #16 (line in Coconut source)
from prelude.Distribution.Parsec import runParsecParser  #16 (line in Coconut source)
from prelude.Distribution.Parsec.Position import Position  #17 (line in Coconut source)
from prelude.Distribution.System import Arch  #18 (line in Coconut source)
from prelude.Distribution.System import OS  #18 (line in Coconut source)
from prelude.Distribution.Types.Condition import CAnd  #19 (line in Coconut source)
from prelude.Distribution.Types.Condition import CNot  #19 (line in Coconut source)
from prelude.Distribution.Types.Condition import COr  #19 (line in Coconut source)
from prelude.Distribution.Types.Condition import Condition  #19 (line in Coconut source)
from prelude.Distribution.Types.Condition import Lit  #19 (line in Coconut source)
from prelude.Distribution.Types.Condition import Var  #19 (line in Coconut source)
from prelude.Distribution.Types.ConfVar import Arch_  #20 (line in Coconut source)
from prelude.Distribution.Types.ConfVar import ConfVar  #20 (line in Coconut source)
from prelude.Distribution.Types.ConfVar import Impl  #20 (line in Coconut source)
from prelude.Distribution.Types.ConfVar import OS_  #20 (line in Coconut source)
from prelude.Distribution.Types.ConfVar import PackageFlag_  #20 (line in Coconut source)
from prelude.Distribution.Types.Flag import FlagName  #21 (line in Coconut source)
from prelude.Distribution.Types.Version import Version  #22 (line in Coconut source)
from prelude.Distribution.Types.Version import mkVersion  #22 (line in Coconut source)
from prelude.Distribution.Types.Version import versionDigitParser  #22 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import VersionRange  #23 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import anyVersion  #23 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import earlierVersion  #23 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import intersectVersionRanges  #23 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import laterVersion  #23 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import majorBoundVersion  #23 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import noVersion  #23 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import orEarlierVersion  #23 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import orLaterVersion  #23 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import thisVersion  #23 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import unionVersionRanges  #23 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import withinVersion  #23 (line in Coconut source)
from prelude.Text.Parsec import Msg  #37 (line in Coconut source)
from prelude.Text.Parsec import ParseError  #37 (line in Coconut source)
from prelude.Text.Parsec import Parsec  #37 (line in Coconut source)
from prelude.Text.Parsec import between  #37 (line in Coconut source)
from prelude.Text.Parsec import char  #37 (line in Coconut source)
from prelude.Text.Parsec import choice  #37 (line in Coconut source)
from prelude.Text.Parsec import eof  #37 (line in Coconut source)
from prelude.Text.Parsec import errorPos  #37 (line in Coconut source)
from prelude.Text.Parsec import initialPos  #37 (line in Coconut source)
from prelude.Text.Parsec import lazy  #37 (line in Coconut source)
from prelude.Text.Parsec import many1  #37 (line in Coconut source)
from prelude.Text.Parsec import errorMessages  #37 (line in Coconut source)
from prelude.Text.Parsec import newPos  #37 (line in Coconut source)
from prelude.Text.Parsec import option  #37 (line in Coconut source)
from prelude.Text.Parsec import parserFail  #37 (line in Coconut source)
from prelude.Text.Parsec import runParser  #37 (line in Coconut source)
from prelude.Text.Parsec import sepBy1  #37 (line in Coconut source)
from prelude.Text.Parsec import setPosition  #37 (line in Coconut source)
from prelude.Text.Parsec import showErrorMessages  #37 (line in Coconut source)
from prelude.Text.Parsec import sourceColumn  #37 (line in Coconut source)
from prelude.Text.Parsec import sourceLine  #37 (line in Coconut source)
from prelude.Text.Parsec import tokenPrim  #37 (line in Coconut source)
from prelude.Text.Parsec import try_ as attempt  #61 (line in Coconut source)
from prelude.base.classes import pure  #62 (line in Coconut source)
from prelude.base.operators import _coconut_op_U2a_U3e  #63 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a  #63 (line in Coconut source)
from prelude.base.show import show  #64 (line in Coconut source)
from prelude.base.types import Either  #65 (line in Coconut source)
from prelude.base.types import Just  #65 (line in Coconut source)
from prelude.base.types import Left  #65 (line in Coconut source)
from prelude.base.types import Maybe  #65 (line in Coconut source)
from prelude.base.types import Right  #65 (line in Coconut source)
from prelude.base.types import nothing  #65 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def _next_place(pos: T.Any, arg: SectionArg[Position], _rest: T.Any) -> T.Any:  #68 (line in Coconut source)
    return _coconut_tail_call_of(newPos)(pos.sourceName, arg.ann.row, arg.ann.column)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_place)  #68 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #72 (line in Coconut source)

@_coconut_tco  #73 (line in Coconut source)
def _taking(test: _coconut.typing.Callable[[SectionArg[Position]], Maybe[_coconut_typevar_A_0]]) -> Parsec[_coconut_typevar_A_0]:  #72 (line in Coconut source)
    return _coconut_tail_call_of(tokenPrim)(show, _next_place, test)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_taking)  #72 (line in Coconut source)


_word: Parsec[str] = _taking(  #76 (line in Coconut source)
    lambda arg: Just(arg.arg) if (isinstance)(arg, SecArgName) else nothing)  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def _name(s: str) -> Parsec[str]:  #81 (line in Coconut source)
    return _coconut_tail_call_of(_taking)(  #82 (line in Coconut source)
        lambda arg: Just(s) if (isinstance)(arg, SecArgName) and arg.arg == s else nothing)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name)  #81 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def _oper(s: str) -> Parsec[str]:  #87 (line in Coconut source)
    return _coconut_tail_call_of(_taking)(  #88 (line in Coconut source)
        lambda arg: Just(s) if (isinstance)(arg, SecArgOther) and arg.arg == s else nothing)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_oper)  #87 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #93 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def _parens(p: Parsec[_coconut_typevar_A_1]) -> Parsec[_coconut_typevar_A_1]:  #93 (line in Coconut source)
    return _coconut_tail_call_of(between)(_oper("("), _oper(")"), p)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parens)  #93 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #96 (line in Coconut source)

@_coconut_tco  # a word that another parser reads  #97 (line in Coconut source)
def _reading(p: ParsecParser[_coconut_typevar_A_2]) -> Parsec[_coconut_typevar_A_2]:  #96 (line in Coconut source)

    return _coconut_tail_call_of(_word.__bind__)(lambda word: _read_word(p, word))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reading)  #96 (line in Coconut source)


if TYPE_CHECKING:  #101 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    def _read_word_result(result: Either[ParseError, T.Any]) -> Parsec[T.Any]:  #101 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #101 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #101 (line in Coconut source)
                pass  #101 (line in Coconut source)
            else:  #101 (line in Coconut source)
                _coconut.match_must_be_total(result)  #101 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #103 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #104 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #103 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #103 (line in Coconut source)
            return pure(x)  #103 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #104 (line in Coconut source)
            err = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #104 (line in Coconut source)
            return parserFail(show(err))  #104 (line in Coconut source)


        raise _coconut.NotImplementedError  #101 (line in Coconut source)
else:  #101 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[ParseError, T.Any]', "return": 'Parsec[T.Any]'})  #101 (line in Coconut source)
    def _read_word_result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #101 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #101 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #101 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #101 (line in Coconut source)
        if not _coconut_match_check_0:  #103 (line in Coconut source)
            if _coconut_match_args_len == 1:  #103 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #103 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #103 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #103 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #103 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #103 (line in Coconut source)
                            _coconut_match_check_0 = True  #103 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #103 (line in Coconut source)
                        _coconut_match_check_0 = None  #103 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Right, 'Right', 1, ())  #103 (line in Coconut source)
            if _coconut_match_check_0:  #103 (line in Coconut source)
                x = _coconut_match_set_name_x  #103 (line in Coconut source)

                return _coconut_tail_call_of(pure)(x)  #103 (line in Coconut source)

        if not _coconut_match_check_0:  #104 (line in Coconut source)
            if _coconut_match_args_len == 1:  #104 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #104 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #104 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #104 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #104 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_3[0]  #104 (line in Coconut source)
                        if not _coconut_match_kwargs:  #104 (line in Coconut source)
                            _coconut_match_check_0 = True  #104 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #104 (line in Coconut source)
                        _coconut_match_check_0 = None  #104 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Left, 'Left', 1, ())  #104 (line in Coconut source)
            if _coconut_match_check_0:  #104 (line in Coconut source)
                err = _coconut_match_set_name_err  #104 (line in Coconut source)

                return _coconut_tail_call_of(parserFail)(show(err))  #104 (line in Coconut source)



        if not _coconut_match_check_0:  #101 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_word_result', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #101 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #108 (line in Coconut source)
def _read_word(p: ParsecParser[_coconut_typevar_A_3], word: str) -> Parsec[_coconut_typevar_A_3]:  #107 (line in Coconut source)
    return _coconut_tail_call_of(_read_word_result)(runParsecParser(p, "<fromParsec'>", word))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_word)  #107 (line in Coconut source)


_BOOLS = {"True": True, "true": True, "False": False, "false": False}  #111 (line in Coconut source)

_boolean: Parsec[bool] = _taking(  #113 (line in Coconut source)
    lambda arg: Just(_BOOLS[arg.arg])  #114 (line in Coconut source)
    if (isinstance)(arg, SecArgName) and arg.arg in _BOOLS  #115 (line in Coconut source)
    else nothing)  #116 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #113 (line in Coconut source)

_RANGES: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Callable[[Version], VersionRange]])] = [  #119 (line in Coconut source)
    ("<", earlierVersion),  #120 (line in Coconut source)
    ("<=", orEarlierVersion),  #121 (line in Coconut source)
    (">", laterVersion),  #122 (line in Coconut source)
    (">=", orLaterVersion),  #123 (line in Coconut source)
    ("^>=", majorBoundVersion),  #124 (line in Coconut source)
    ("==", thisVersion)]  #125 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #119 (line in Coconut source)

_wildcard: Parsec[VersionRange] = attempt((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(  #128 (line in Coconut source)
    _oper("=="), _reading(many1((_coconut_op_U3c_U2a)(versionDigitParser, char("."))))), _oper("*"))  #129 (line in Coconut source)
    ).__fmap__(lambda digits: withinVersion(mkVersion(digits)))  #130 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #128 (line in Coconut source)

_factor: Parsec[VersionRange] = choice([  #132 (line in Coconut source)
    _parens(lazy(lambda: _versions)),  #133 (line in Coconut source)
    _name("-any").__fmap__(const(anyVersion)),  #134 (line in Coconut source)
    _name("-none").__fmap__(const(noVersion)),  #135 (line in Coconut source)
    _wildcard, *(  #136 (line in Coconut source)
        attempt((_coconut_op_U2a_U3e)(_oper(op), _reading(parsec(Version)))).__fmap__(make)  #138 (line in Coconut source)
        for op, make in _RANGES)])  #139 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #132 (line in Coconut source)

_versions: Parsec[VersionRange] = sepBy1(  #143 (line in Coconut source)
    sepBy1(_factor, _oper("&&")).__fmap__(_coconut_partial(reduce, intersectVersionRanges)), _oper("||")  #144 (line in Coconut source)
    ).__fmap__(_coconut_partial(reduce, unionVersionRanges))  #145 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #143 (line in Coconut source)

_variable: Parsec[ConfVar] = choice([(_coconut_op_U2a_U3e)(  #147 (line in Coconut source)
    _name("os"), _parens(_reading(parsec(OS))).__fmap__(OS_)), (_coconut_op_U2a_U3e)(  #148 (line in Coconut source)
    _name("arch"), _parens(_reading(parsec(Arch))).__fmap__(Arch_)), (_coconut_op_U2a_U3e)(  #149 (line in Coconut source)
    _name("flag"), _parens(_reading(parsec(FlagName))).__fmap__(PackageFlag_)), (_coconut_op_U2a_U3e)(  #150 (line in Coconut source)
    _name("impl"), _parens(  #151 (line in Coconut source)
        _reading(parsec(CompilerFlavor)).__bind__(  #152 (line in Coconut source)
            lambda compiler: option(anyVersion, _versions).__fmap__(_coconut_partial(Impl, compiler)))))])  #153 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #147 (line in Coconut source)

_simple: Parsec[Condition[ConfVar]] = choice([  #158 (line in Coconut source)
    _boolean.__fmap__(Lit),  #159 (line in Coconut source)
    _parens(lazy(lambda: _condition)), (_coconut_op_U2a_U3e)(  #160 (line in Coconut source)
    _oper("!"), lazy(lambda: _simple).__fmap__(CNot)),  #161 (line in Coconut source)
    _variable.__fmap__(Var)])  #162 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #158 (line in Coconut source)

_condition: Parsec[Condition[ConfVar]] = sepBy1(  #165 (line in Coconut source)
    sepBy1(_simple, _oper("&&")).__fmap__(lambda xs: reduce(CAnd, xs)), _oper("||")  #166 (line in Coconut source)
    ).__fmap__(lambda xs: reduce(COr, xs))  #167 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #165 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def parseConditionConfVarFromClause(  #170 (line in Coconut source)
    clause: bytes  #171 (line in Coconut source)
    ) -> Either[ParseError, Condition[ConfVar]]:  #172 (line in Coconut source)
    """
    parseConditionConfVarFromClause :: ByteString -> Either ParseError (Condition ConfVar)
    -- a whole line, such as b"if os(linux)"
    """  #176 (line in Coconut source)
    _coconut_case_match_to_0 = readFields(clause)  #177 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #178 (line in Coconut source)
    if TYPE_CHECKING:  #178 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #178 (line in Coconut source)
        _coconut_match_set_name_err = _coconut.unmatched  #178 (line in Coconut source)
        err = _coconut.unmatched  #178 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #178 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #178 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #178 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_4[0]  #178 (line in Coconut source)
            _coconut_case_match_check_0 = True  #178 (line in Coconut source)
    if _coconut_case_match_check_0:  #178 (line in Coconut source)
        err = _coconut_match_set_name_err  #178 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #178 (line in Coconut source)
        return _coconut_tail_call_of(Left)(err)  #179 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #180 (line in Coconut source)
        if TYPE_CHECKING:  #180 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #180 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut.unmatched  #180 (line in Coconut source)
            fields = _coconut.unmatched  #180 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #180 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #180 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #180 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_5[0]  #180 (line in Coconut source)
                _coconut_case_match_check_0 = True  #180 (line in Coconut source)
        if _coconut_case_match_check_0:  #180 (line in Coconut source)
            fields = _coconut_match_set_name_fields  #180 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #180 (line in Coconut source)
            if fields and (isinstance)(fields[0], Section):  #183 (line in Coconut source)
                return _coconut_tail_call_of(runParser)((_coconut_op_U3c_U2a)(_condition, eof), (), "<condition>", fields[0].args)  #182 (line in Coconut source)
            return _coconut_tail_call_of(Left)(  #184 (line in Coconut source)
                    ParseError(initialPos("<condition>"), (Msg("No fields in clause"),)))  #185 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #177 (line in Coconut source)
        if TYPE_CHECKING:  #177 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #177 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #177 (line in Coconut source)
                _coconut.match_already_handled()  #177 (line in Coconut source)
            else:  #177 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #177 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #177 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseConditionConfVarFromClause)  #170 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def parseConditionConfVar(  #190 (line in Coconut source)
    start: Position,  #191 (line in Coconut source)
    args: _coconut.typing.Sequence[SectionArg[Position]]  #192 (line in Coconut source)
    ) -> ParseResult[Condition[ConfVar]]:  #193 (line in Coconut source)
    """
    parseConditionConfVar :: Position -> [SectionArg Position]
        -> ParseResult src (Condition ConfVar)
    """  #197 (line in Coconut source)
    _coconut_case_match_to_1 = runParser((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(  #198 (line in Coconut source)
        setPosition(newPos("<condition>", start.row, start.column)), _condition), eof), (),  #199 (line in Coconut source)
        "<condition>",  #201 (line in Coconut source)
        args)  #202 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #204 (line in Coconut source)
    if TYPE_CHECKING:  #204 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #204 (line in Coconut source)
        _coconut_match_set_name_condition = _coconut.unmatched  #204 (line in Coconut source)
        condition = _coconut.unmatched  #204 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #204 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #204 (line in Coconut source)
        if _coconut_match_temp_6 is not None:  #204 (line in Coconut source)
            _coconut_match_set_name_condition = _coconut_match_temp_6[0]  #204 (line in Coconut source)
            _coconut_case_match_check_1 = True  #204 (line in Coconut source)
    if _coconut_case_match_check_1:  #204 (line in Coconut source)
        condition = _coconut_match_set_name_condition  #204 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #204 (line in Coconut source)
        return _coconut_tail_call_of(ParseResult)(Just(condition))  #205 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #206 (line in Coconut source)
        if TYPE_CHECKING:  #206 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #206 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #206 (line in Coconut source)
            err = _coconut.unmatched  #206 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #206 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #206 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #206 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_7[0]  #206 (line in Coconut source)
                _coconut_case_match_check_1 = True  #206 (line in Coconut source)
        if _coconut_case_match_check_1:  #206 (line in Coconut source)
            err = _coconut_match_set_name_err  #206 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #206 (line in Coconut source)
            pos = errorPos(err)  #207 (line in Coconut source)
            return _coconut_tail_call_of(parseFailure(  #208 (line in Coconut source)
                Position(sourceLine(pos), sourceColumn(pos)),  #209 (line in Coconut source)
                showErrorMessages(errorMessages(err))  #210 (line in Coconut source)
                ).__fmap__)(const(Lit(True)))  #211 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #198 (line in Coconut source)
        if TYPE_CHECKING:  #198 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #198 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #198 (line in Coconut source)
                _coconut.match_already_handled()  #198 (line in Coconut source)
            else:  #198 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #198 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #198 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseConditionConfVar)  #190 (line in Coconut source)


__all__ = [  #214 (line in Coconut source)
    "parseConditionConfVar",  #215 (line in Coconut source)
    "parseConditionConfVarFromClause"]  #216 (line in Coconut source)
