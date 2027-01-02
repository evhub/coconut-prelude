#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5b71b0aa

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/Fields/Parser.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.Fields.Parser: reads the fields and sections of a file, in the
format that .cabal files have, whatever they're called.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.Distribution.Fields.Field import AnyField  #8 (line in Coconut source)
from prelude.Distribution.Fields.Field import Field  #8 (line in Coconut source)
from prelude.Distribution.Fields.Field import FieldLine  #8 (line in Coconut source)
from prelude.Distribution.Fields.Field import Name  #8 (line in Coconut source)
from prelude.Distribution.Fields.Field import SecArgName  #8 (line in Coconut source)
from prelude.Distribution.Fields.Field import SecArgOther  #8 (line in Coconut source)
from prelude.Distribution.Fields.Field import SecArgStr  #8 (line in Coconut source)
from prelude.Distribution.Fields.Field import Section  #8 (line in Coconut source)
from prelude.Distribution.Fields.Field import SectionArg  #8 (line in Coconut source)
from prelude.Distribution.Fields.Field import mkName  #8 (line in Coconut source)
from prelude.Distribution.Fields.Lexer import Colon  #20 (line in Coconut source)
from prelude.Distribution.Fields.Lexer import CloseBrace  #20 (line in Coconut source)
from prelude.Distribution.Fields.Lexer import EOF  #20 (line in Coconut source)
from prelude.Distribution.Fields.Lexer import Indent  #20 (line in Coconut source)
from prelude.Distribution.Fields.Lexer import LexBraces  #20 (line in Coconut source)
from prelude.Distribution.Fields.Lexer import LexInconsistentIndentation  #20 (line in Coconut source)
from prelude.Distribution.Fields.Lexer import LexState  #20 (line in Coconut source)
from prelude.Distribution.Fields.Lexer import LexWarning  #20 (line in Coconut source)
from prelude.Distribution.Fields.Lexer import Lexed  #20 (line in Coconut source)
from prelude.Distribution.Fields.Lexer import Mode  #20 (line in Coconut source)
from prelude.Distribution.Fields.Lexer import OpenBrace  #20 (line in Coconut source)
from prelude.Distribution.Fields.Lexer import TokFieldLine  #20 (line in Coconut source)
from prelude.Distribution.Fields.Lexer import TokOther  #20 (line in Coconut source)
from prelude.Distribution.Fields.Lexer import TokStr  #20 (line in Coconut source)
from prelude.Distribution.Fields.Lexer import TokSym  #20 (line in Coconut source)
from prelude.Distribution.Fields.Lexer import Token  #20 (line in Coconut source)
from prelude.Distribution.Fields.Lexer import describeToken  #20 (line in Coconut source)
from prelude.Distribution.Fields.Lexer import lexToken  #20 (line in Coconut source)
from prelude.Distribution.Parsec import bind  #40 (line in Coconut source)
from prelude.Distribution.Parsec.Position import Position  #41 (line in Coconut source)
from prelude.Text.Parsec import ParseError  #42 (line in Coconut source)
from prelude.Text.Parsec import Parsec  #42 (line in Coconut source)
from prelude.Text.Parsec import SysUnExpect  #42 (line in Coconut source)
from prelude.Text.Parsec import UnExpect  #42 (line in Coconut source)
from prelude.Text.Parsec import _Err  #42 (line in Coconut source)
from prelude.Text.Parsec import _Error  #42 (line in Coconut source)
from prelude.Text.Parsec import _Ok  #42 (line in Coconut source)
from prelude.Text.Parsec import _Prim  #42 (line in Coconut source)
from prelude.Text.Parsec import _State  #42 (line in Coconut source)
from prelude.Text.Parsec import _set  #42 (line in Coconut source)
from prelude.Text.Parsec import _unknown  #42 (line in Coconut source)
from prelude.Text.Parsec import lazy  #42 (line in Coconut source)
from prelude.Text.Parsec import many  #42 (line in Coconut source)
from prelude.Text.Parsec import newPos  #42 (line in Coconut source)
from prelude.Text.Parsec import _coconut_op_U3c_U3f_U3e  #42 (line in Coconut source)
from prelude.Text.Parsec import option  #42 (line in Coconut source)
from prelude.Text.Parsec import optional  #42 (line in Coconut source)
from prelude.Text.Parsec import parserZero  #42 (line in Coconut source)
from prelude.Text.Parsec import runParser  #42 (line in Coconut source)
from prelude.Text.Parsec import try_ as attempt  #63 (line in Coconut source)
from prelude.base.classes import pure  #64 (line in Coconut source)
from prelude.base.operators import _coconut_op_U2a_U3e  #65 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a  #65 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #65 (line in Coconut source)
from prelude.base.types import Either  #66 (line in Coconut source)
from prelude.base.types import Unit  #66 (line in Coconut source)


class _Input(_coconut.NamedTuple("_Input", [("state", 'LexState'), ("lexed", 'Lexed')])):  #69 (line in Coconut source)
    """
    The state of the lexer, with the token that's next.
    """  #72 (line in Coconut source)


    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('state', 'lexed')  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        state: LexState  #69 (line in Coconut source)
        lexed: Lexed  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (state, lexed,) = _coconut.data_field_getters(2)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('state', 'lexed'))  #69 (line in Coconut source)

def _input(state: LexState) -> _Input:  #75 (line in Coconut source)
    return _Input(state, lexToken(state))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_input)  #75 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #78 (line in Coconut source)

@_coconut_tco  #78 (line in Coconut source)
def _take(test: _coconut.typing.Callable[[Position, Token], _coconut.typing.Optional[_coconut_typevar_A_0]]) -> Parsec[_coconut_typevar_A_0]:  #78 (line in Coconut source)
    return _coconut_tail_call_of(_Prim)(_coconut_partial(_taken, test))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_take)  #78 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def _taken(test: T.Any, st: _State, idx: int) -> T.Any:  #81 (line in Coconut source)
    pos, token, after = st.inp.lexed  #82 (line in Coconut source)
    if token == EOF():  #83 (line in Coconut source)
        return _coconut_tail_call_of(_Error)(_Err(idx, (SysUnExpect(""),), st), False)  #84 (line in Coconut source)
    found = test(pos, token)  #85 (line in Coconut source)
    if found is None:  #86 (line in Coconut source)
        return _coconut_tail_call_of(_Error)(_Err(idx, (SysUnExpect(describeToken(token)),), st), False)  #87 (line in Coconut source)
    new = _State(  #88 (line in Coconut source)
        _input(after), idx + 1, newPos("", pos.row, pos.column), idx + 1, st.user)  #89 (line in Coconut source)
    return _coconut_tail_call_of(_Ok)(found, idx + 1, new, _unknown(idx + 1, new))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_taken)  #81 (line in Coconut source)


_symbol: Parsec[Name[Position]] = (_coconut_op_U3c_U3f_U3e)(_take(  #94 (line in Coconut source)
    lambda pos, token: mkName(pos, token.s) if (isinstance)(token, TokSym) else None),  #95 (line in Coconut source)
    "field or section name")  #96 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #94 (line in Coconut source)


if TYPE_CHECKING:  #99 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    def _as_arg(pos: Position, token: Token) -> _coconut.typing.Optional[SectionArg[Position]]:  #99 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, TokSym, 'TokSym', 1)  # type: _coconut_matched_fields  #101 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, TokStr, 'TokStr', 1)  # type: _coconut_matched_fields  #102 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, TokOther, 'TokOther', 1)  # type: _coconut_matched_fields  #103 (line in Coconut source)
        if _coconut.isinstance(token, TokSym):  #101 (line in Coconut source)
            _coconut_case_s_0 = _coconut.data_fields_tuple(_coconut.fields_of(TokSym)(token))[0]  #101 (line in Coconut source)
            return SecArgName(pos, _coconut_case_s_0)  #101 (line in Coconut source)
        if _coconut.isinstance(token, TokStr):  #102 (line in Coconut source)
            _coconut_case_s_1 = _coconut.data_fields_tuple(_coconut.fields_of(TokStr)(token))[0]  #102 (line in Coconut source)
            return SecArgStr(pos, _coconut_case_s_1)  #102 (line in Coconut source)
        if _coconut.isinstance(token, TokOther):  #103 (line in Coconut source)
            _coconut_case_s_2 = _coconut.data_fields_tuple(_coconut.fields_of(TokOther)(token))[0]  #103 (line in Coconut source)
            return SecArgOther(pos, _coconut_case_s_2)  #103 (line in Coconut source)
        return None  #104 (line in Coconut source)


else:  #99 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    @_coconut_match_params('2 pos, token', {"pos": 'Position', "token": 'Token', "return": '_coconut.typing.Optional[SectionArg[Position]]'})  #99 (line in Coconut source)
    def _as_arg(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #99 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #99 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #99 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #99 (line in Coconut source)
        if not _coconut_match_check_0:  #101 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pos" not in _coconut_match_kwargs):  #101 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_match_args[0]  #101 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #101 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, TokSym if TYPE_CHECKING or _coconut_type(TokSym) is _coconut_type else _coconut_checkable(TokSym)):  #101 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, TokSym, 'TokSym', 1)  # type: _coconut_matched_fields  #101 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #101 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_1[0]  #101 (line in Coconut source)
                        if not _coconut_match_kwargs:  #101 (line in Coconut source)
                            _coconut_match_check_0 = True  #101 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #101 (line in Coconut source)
                        _coconut_match_check_0 = None  #101 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, TokSym, 'TokSym', 1, ())  #101 (line in Coconut source)
            if _coconut_match_check_0:  #101 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #101 (line in Coconut source)
                s = _coconut_match_set_name_s  #101 (line in Coconut source)

                return _coconut_tail_call_of(SecArgName)(pos, s)  #101 (line in Coconut source)

        if not _coconut_match_check_0:  #102 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pos" not in _coconut_match_kwargs):  #102 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_match_args[0]  #102 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #102 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, TokStr if TYPE_CHECKING or _coconut_type(TokStr) is _coconut_type else _coconut_checkable(TokStr)):  #102 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, TokStr, 'TokStr', 1)  # type: _coconut_matched_fields  #102 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #102 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_3[0]  #102 (line in Coconut source)
                        if not _coconut_match_kwargs:  #102 (line in Coconut source)
                            _coconut_match_check_0 = True  #102 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #102 (line in Coconut source)
                        _coconut_match_check_0 = None  #102 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, TokStr, 'TokStr', 1, ())  #102 (line in Coconut source)
            if _coconut_match_check_0:  #102 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #102 (line in Coconut source)
                s = _coconut_match_set_name_s  #102 (line in Coconut source)

                return _coconut_tail_call_of(SecArgStr)(pos, s)  #102 (line in Coconut source)

        if not _coconut_match_check_0:  #103 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pos" not in _coconut_match_kwargs):  #103 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_match_args[0]  #103 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #103 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, TokOther if TYPE_CHECKING or _coconut_type(TokOther) is _coconut_type else _coconut_checkable(TokOther)):  #103 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, TokOther, 'TokOther', 1)  # type: _coconut_matched_fields  #103 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #103 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_5[0]  #103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #103 (line in Coconut source)
                            _coconut_match_check_0 = True  #103 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #103 (line in Coconut source)
                        _coconut_match_check_0 = None  #103 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, TokOther, 'TokOther', 1, ())  #103 (line in Coconut source)
            if _coconut_match_check_0:  #103 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #103 (line in Coconut source)
                s = _coconut_match_set_name_s  #103 (line in Coconut source)

                return _coconut_tail_call_of(SecArgOther)(pos, s)  #103 (line in Coconut source)

        if not _coconut_match_check_0:  #104 (line in Coconut source)
            if _coconut_match_args_len == 2:  #104 (line in Coconut source)
                if not _coconut_match_kwargs:  #104 (line in Coconut source)
                    _coconut_match_check_0 = True  #104 (line in Coconut source)
            if _coconut_match_check_0:  #104 (line in Coconut source)

                return None  #104 (line in Coconut source)



        if not _coconut_match_check_0:  #99 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_arg', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #99 (line in Coconut source)




_argument: Parsec[SectionArg[Position]] = (_coconut_op_U3c_U3f_U3e)(_take(_as_arg), "section parameter")  #107 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #107 (line in Coconut source)

_indent: Parsec[int] = _take(  #109 (line in Coconut source)
    lambda _, token: token.size if (isinstance)(token, Indent) else None)  #110 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #109 (line in Coconut source)

_colon: Parsec[Position] = ((_coconut_op_U3c_U3f_U3e)(  #113 (line in Coconut source)
    _take(lambda pos, token: pos if token == Colon() else None), '":"'))  #114 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #113 (line in Coconut source)

_content: Parsec[FieldLine[Position]] = (_coconut_op_U3c_U3f_U3e)(_take(  #117 (line in Coconut source)
    lambda pos, token: FieldLine(pos, token.s) if (isinstance)(token, TokFieldLine) else None),  #118 (line in Coconut source)
    "field contents")  #119 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #117 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def _change(func: _coconut.typing.Callable[[LexState], LexState]) -> Parsec[Unit]:  #122 (line in Coconut source)
    return _coconut_tail_call_of(_set)(lambda st, idx: st._replace(inp=_input(func(st.inp.state)), base=idx))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_change)  #122 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #126 (line in Coconut source)

@_coconut_tco  #127 (line in Coconut source)
def _in_mode(mode: Mode, p: Parsec[_coconut_typevar_A_1]) -> Parsec[_coconut_typevar_A_1]:  #126 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U2a))((_coconut_op_U2a_U3e)(_change(_coconut.operator.methodcaller("_replace", mode=mode)), p), _change(_coconut.operator.methodcaller("_replace", mode=Mode.SECTION)))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_mode)  #126 (line in Coconut source)


_open_brace: Parsec[Unit] = (  #130 (line in Coconut source)
    bind)(((_coconut_op_U3c_U3f_U3e)(  #132 (line in Coconut source)
    _take(lambda pos, token: pos if token == OpenBrace() else None), '"{"')),  #131 (line in Coconut source)
    (lambda pos: _change(  #133 (line in Coconut source)
        lambda state: state._replace(warnings=[LexWarning(LexBraces(), pos), *state.warnings]))))  #134 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #130 (line in Coconut source)

_close_brace: Parsec[Position] = (_coconut_op_U3c_U3f_U3e)(_take(  #138 (line in Coconut source)
    lambda pos, token: pos if token == CloseBrace() else None),  #139 (line in Coconut source)
    '"}"')  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #138 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def _indent_of(least: int) -> Parsec[int]:  #143 (line in Coconut source)
    return _coconut_tail_call_of(attempt)(  #144 (line in Coconut source)
        (bind)  #145 (line in Coconut source)
        (  #144 (line in Coconut source)
        _indent,  #145 (line in Coconut source)
            (lambda size: pure(size)  #146 (line in Coconut source)
            if size >= least  #147 (line in Coconut source)
            else (_coconut_op_U3c_U3f_U3e)(parserZero, f"indentation of at least {least}"))))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indent_of)  #143 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def _elements(least: int) -> Parsec[_coconut.typing.Sequence[AnyField[Position]]]:  #153 (line in Coconut source)
    return _coconut_tail_call_of(many)(_element(least))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_elements)  #153 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def _element(least: int) -> Parsec[AnyField[Position]]:  #156 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U7c_U3e))(((bind)(  #159 (line in Coconut source)
            _indent_of(least),  #158 (line in Coconut source)
            (lambda size: (bind)(_symbol, (lambda name: _laid_out(size + 1, name)))))),  #159 (line in Coconut source)
        ((bind)(_symbol, _in_line)))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_element)  #156 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def _section(  #165 (line in Coconut source)
    name: Name[Position],  #166 (line in Coconut source)
    body: Parsec[_coconut.typing.Sequence[AnyField[Position]]]  #167 (line in Coconut source)
    ) -> Parsec[AnyField[Position]]:  #168 (line in Coconut source)
    return _coconut_tail_call_of((bind))(many(_argument), (lambda args: body.__fmap__(_coconut_partial(T.cast(T.Any, Section), name, args))))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_section)  #165 (line in Coconut source)


_elements_in_braces: Parsec[_coconut.typing.Sequence[AnyField[Position]]] = ((_coconut_op_U3c_U2a)((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(  #172 (line in Coconut source)
    _open_brace, lazy(lambda: _elements(0))), optional(_indent)), _close_brace))  #173 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #172 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def _laid_out(least: int, name: Name[Position]) -> Parsec[AnyField[Position]]:  #177 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U7c_U3e))(((_coconut_op_U2a_U3e)(_colon, ((_coconut_op_U3c_U7c_U3e)(  #179 (line in Coconut source)
                _lines_in_braces(name), _in_mode(Mode.FIELD, _laid_out_lines(least, name)))))),  #180 (line in Coconut source)
        _section(name, (_coconut_op_U3c_U7c_U3e)(_elements_in_braces, lazy(lambda: _elements(least)))))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_laid_out)  #177 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def _in_line(name: Name[Position]) -> Parsec[AnyField[Position]]:  #187 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U7c_U3e))(((_coconut_op_U2a_U3e)(_colon, ((_coconut_op_U3c_U7c_U3e)(  #189 (line in Coconut source)
                _lines_in_braces(name),  #190 (line in Coconut source)
                _in_mode(  #191 (line in Coconut source)
                    Mode.BRACES, option([], _content.__fmap__(lambda line: [line,]))  #192 (line in Coconut source)
                ).__fmap__(_coconut_partial(Field, name)))))),  #193 (line in Coconut source)
        _section(name, _elements_in_braces))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_line)  #187 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def _lines_in_braces(name: Name[Position]) -> Parsec[AnyField[Position]]:  #200 (line in Coconut source)
    return _coconut_tail_call_of(((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(_open_brace, _in_mode(Mode.BRACES, many(_content))), _close_brace)).__fmap__)(_coconut_partial(  #201 (line in Coconut source)
        Field, name))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lines_in_braces)  #200 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def _laid_out_lines(least: int, name: Name[Position]) -> Parsec[AnyField[Position]]:  #206 (line in Coconut source)
    return _coconut_tail_call_of((bind))(option([], _content.__fmap__(lambda line: [line,])),  #207 (line in Coconut source)
        (lambda first: many((_coconut_op_U2a_U3e)(_indent_of(least), _content)).__fmap__(  #208 (line in Coconut source)
            lambda rest: Field(name, [*first, *rest]))))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_laid_out_lines)  #206 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def _ended(st: _State, idx: int) -> T.Any:  #214 (line in Coconut source)
    _pos, token, _after = st.inp.lexed  #215 (line in Coconut source)
    if token == EOF():  #216 (line in Coconut source)
        return _coconut_tail_call_of(_Ok)(st.inp.state.warnings, idx, st, _unknown(idx, st))  #217 (line in Coconut source)
    return _coconut_tail_call_of(_Error)(_Err(idx, (UnExpect(describeToken(token)),), st), False)  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ended)  #214 (line in Coconut source)


_file: Parsec[(_coconut.typing.Tuple[_coconut.typing.Sequence[AnyField[Position]], _coconut.typing.Sequence[LexWarning]])] = (bind)(_elements(0),  #221 (line in Coconut source)
    (lambda fields: ((_coconut_op_U3c_U3f_U3e)(_Prim(_ended), "end of file")).__fmap__(  #222 (line in Coconut source)
        lambda warnings: (fields, [*reversed(warnings), *_jumps(fields)]))))  #223 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #221 (line in Coconut source)


def _jumps(fields: _coconut.typing.Sequence[AnyField[Position]]) -> _coconut.typing.Sequence[LexWarning]:  #228 (line in Coconut source)
    # where a field doesn't start below the one before it
    return [  #230 (line in Coconut source)
        warning  #231 (line in Coconut source)
        for before, field in zip([None, *fields], fields)  #232 (line in Coconut source)
        for warning in [*(  #233 (line in Coconut source)
                [LexWarning(LexInconsistentIndentation(), field.name.ann),]  #235 (line in Coconut source)
                if before is not None and before.name.ann.column != field.name.ann.column  #236 (line in Coconut source)
                else []),  #237 (line in Coconut source)
            *(_jumps(field.fields) if (isinstance)(field, Section) else [])]]  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_jumps)  #228 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def readFields(source: bytes) -> Either[ParseError, _coconut.typing.Sequence[AnyField[Position]]]:  #244 (line in Coconut source)
    """
    readFields :: ByteString -> Either ParseError [Field Position]
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(readFields_(source).__fmap__)(_coconut.operator.itemgetter((0)))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFields)  #244 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def readFields_(  #251 (line in Coconut source)
    source: bytes  #252 (line in Coconut source)
    ) -> Either[ParseError, (_coconut.typing.Tuple[_coconut.typing.Sequence[AnyField[Position]], _coconut.typing.Sequence[LexWarning]])]:  #253 (line in Coconut source)
    """
    readFields' :: ByteString -> Either ParseError ([Field Position], [LexWarning])
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(runParser)(_file, (), "the input", _input(LexState(source)))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFields_)  #251 (line in Coconut source)


__all__ = [  #260 (line in Coconut source)
    "readFields",  #261 (line in Coconut source)
    "readFields_"]  #262 (line in Coconut source)
