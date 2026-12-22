#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x52895517

# Compiled with Coconut version 3.4.0-post_dev6
# This file was compiled from ../../../prelude-source/Text/Read/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Read: converting Strings to values.

Besides read and reads, this has the ReadPrec interface that Haskell's
Read instances are written in (see Text.ParserCombinators.ReadPrec):
readPrec reads any value that read knows, at the context's precedence,
lexP reads one Lexeme, and parens(p) also accepts p in any number of
parentheses.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev6', '39', True)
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #11 (line in Coconut source)

from prelude.base.read import Read  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.base.read import ReadS  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.base.read import lex  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.base.read import readsPrec  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.base.read import reads  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.base.read import readParen  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.base.read import readList  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.base.read import read  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.base.types import Unit  #23 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import nothing  #23 (line in Coconut source)
from prelude.base.types import Either  #23 (line in Coconut source)
from prelude.base.types import Left  #23 (line in Coconut source)
from prelude.base.types import Right  #23 (line in Coconut source)
from prelude.base.operators import _coconut_op_U2a_U3e  #24 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a  #24 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import ReadPrec  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import Prec  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import minPrec  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import lift  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import prec  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import step  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import reset  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import get  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import look  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import pfail  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import choice  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import readPrec_to_P  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import readP_to_Prec  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import readPrec_to_S  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import readS_to_Prec  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import _coconut_op_U2b_U2b_U2b  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import _coconut_op_U3c_U2b_U2b  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Read.Lex import Lexeme  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Text.Read.Lex import Char  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Text.Read.Lex import String  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Text.Read.Lex import Punc  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Text.Read.Lex import Ident  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Text.Read.Lex import Symbol  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Text.Read.Lex import Number  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Text.Read.Lex import EOF  # NOQA (re-exported)  #43 (line in Coconut source)
import prelude.Text.Read.Lex as _L  #44 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def readEither(s: str, typ: T.Any=None) -> Either[str, T.Any]:  #47 (line in Coconut source)
    """
    readEither :: Read a => String -> Either String a
    -- Left contains "Prelude.read: no parse" or
    --  "Prelude.read: ambiguous parse"
    """  #52 (line in Coconut source)
    try:  #53 (line in Coconut source)
        return Right(read(s, typ))  #54 (line in Coconut source)
    except ValueError as err:  #55 (line in Coconut source)
        return _coconut_tail_call_of(Left)(str(err))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readEither)  #47 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def readMaybe(s: str, typ: T.Any=None) -> Maybe[T.Any]:  #59 (line in Coconut source)
    """
    readMaybe :: Read a => String -> Maybe a
    """  #62 (line in Coconut source)
    _coconut_match_to_0 = readEither(s, typ)  #63 (line in Coconut source)
    _coconut_match_check_0 = False  #63 (line in Coconut source)
    if TYPE_CHECKING:  #63 (line in Coconut source)
        _coconut_match_temp_0 = False  # type: _coconut.bool  #63 (line in Coconut source)
        x = _coconut_sentinel  #63 (line in Coconut source)
    _coconut_match_temp_1 = Right  #63 (line in Coconut source)
    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_to_0, _coconut_match_temp_1)):  #63 (line in Coconut source)
        _coconut_match_temp_2 = _coconut.getattr(_coconut_match_temp_1, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_1)  #63 (line in Coconut source)
        _coconut_match_check_0 = True  #63 (line in Coconut source)
    if _coconut_match_check_0:  #63 (line in Coconut source)
        _coconut_match_check_0 = False  #63 (line in Coconut source)
        if not _coconut_match_check_0 and not TYPE_CHECKING:  #63 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #63 (line in Coconut source)
            if _coconut_match_temp_2:  #63 (line in Coconut source)
                if TYPE_CHECKING:  #63 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_to_0  #63 (line in Coconut source)
                else:  #63 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_tuple_getitem(_coconut_match_to_0, _coconut_all_fields)  #63 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_3) >= 1:  #63 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3[0]  #63 (line in Coconut source)
                    _coconut_match_temp_4 = (_coconut.len(_coconut_match_temp_3) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_3) <= _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_3[i] == _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_3) == 1  #63 (line in Coconut source)
                    if _coconut_match_temp_4:  #63 (line in Coconut source)
                        _coconut_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #63 (line in Coconut source)
                    x = _coconut_match_set_name_x  #63 (line in Coconut source)

        if not _coconut_match_check_0:  #63 (line in Coconut source)
            if not _coconut_match_temp_2:  #63 (line in Coconut source)
                if TYPE_CHECKING:  #63 (line in Coconut source)
                    assert _coconut.isinstance(_coconut_match_to_0, Right)  #63 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_self_match(Right, _coconut_match_to_0)  #63 (line in Coconut source)
                else:  #63 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_self_match(Right, _coconut_match_to_0)  #63 (line in Coconut source)
                _coconut_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)
                _coconut_match_check_0 = False  #63 (line in Coconut source)
                if not _coconut_match_check_0 and not TYPE_CHECKING:  #63 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #63 (line in Coconut source)
                    if _coconut_match_temp_0:  #63 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_to_0  #63 (line in Coconut source)
                        _coconut_match_check_0 = True  #63 (line in Coconut source)
                    if _coconut_match_check_0:  #63 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #63 (line in Coconut source)
                            x = _coconut_match_set_name_x  #63 (line in Coconut source)

                if not _coconut_match_check_0:  #63 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #63 (line in Coconut source)
                    if not _coconut_match_temp_0:  #63 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #63 (line in Coconut source)
                        if _coconut_type(_coconut_match_temp_5) is not _coconut.tuple:  #63 (line in Coconut source)
                            raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #63 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_5) < 1:  #63 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_5),))  #63 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_5[0], _coconut_sentinel)  #63 (line in Coconut source)
                        if _coconut_match_temp_6 is not _coconut_sentinel:  #63 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_6  #63 (line in Coconut source)
                            _coconut_match_check_0 = True  #63 (line in Coconut source)
                    if _coconut_match_check_0:  #63 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #63 (line in Coconut source)
                            x = _coconut_match_set_name_x  #63 (line in Coconut source)




    if _coconut_match_check_0:  #63 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x)  #64 (line in Coconut source)
    return nothing  #65 (line in Coconut source)


#: readPrec :: Read a => ReadPrec a
#: -- reads anything read knows, at the context's precedence
if not TYPE_CHECKING: _coconut_lazy_annotate_def(readMaybe)  #59 (line in Coconut source)


readPrec: ReadPrec = readS_to_Prec(lambda n: _coconut_partial(readsPrec, n))  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)

#: readListPrec :: Read a => ReadPrec [a]
readListPrec: ReadPrec = readS_to_Prec(lambda _: readList)  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)

#: readListDefault :: Read a => ReadS [a]
readListDefault = readList  #76 (line in Coconut source)

#: readListPrecDefault :: Read a => ReadPrec [a]
readListPrecDefault: ReadPrec = readListPrec  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #79 (line in Coconut source)

#: lexP :: ReadPrec Lexeme
#: -- skips whitespace, then reads one token
lexP: ReadPrec = lift(_L.lex)  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)


def expectP(lexeme: Lexeme) -> ReadPrec[Unit]:  #86 (line in Coconut source)
    """
    expectP :: Lexeme -> ReadPrec ()
    -- succeeds (consuming it) if the next token is lexeme
    """  #90 (line in Coconut source)
    return lift(_L.expect(lexeme))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expectP)  #86 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #94 (line in Coconut source)

@_coconut_tco  #94 (line in Coconut source)
def paren(p: ReadPrec[_coconut_typevar_A_0]) -> ReadPrec[_coconut_typevar_A_0]:  #94 (line in Coconut source)
    """
    paren :: ReadPrec a -> ReadPrec a
    -- p, at precedence 0, inside one pair of parentheses
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U2a))((_coconut_op_U2a_U3e)(expectP(Punc("(")), reset(p)), expectP(Punc(")")))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(paren)  #94 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #102 (line in Coconut source)

def parens(p: ReadPrec[_coconut_typevar_A_1]) -> ReadPrec[_coconut_typevar_A_1]:  #102 (line in Coconut source)
    """
    parens :: ReadPrec a -> ReadPrec a
    -- p, in any number of parentheses (at precedence 0 inside them)
    """  #106 (line in Coconut source)
    _coconut_where_optional_0: ReadPrec = ReadPrec(lambda n: ((_coconut_op_U2b_U2b_U2b)(p, _coconut_where_mandatory_0)).run(n))  #108 (line in Coconut source)
    _coconut_where_mandatory_0: ReadPrec = paren(_coconut_where_optional_0)  #109 (line in Coconut source)


    return _coconut_where_optional_0  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parens)  #102 (line in Coconut source)


__all__ = ["Read", "ReadS", "lex", "readsPrec", "reads", "readParen", "readList", "read", "readEither", "readMaybe", "readPrec", "readListPrec", "readListDefault", "readListPrecDefault", "Lexeme", "Char", "String", "Punc", "Ident", "Symbol", "Number", "EOF", "lexP", "expectP", "paren", "parens", "ReadPrec", "Prec", "minPrec", "lift", "prec", "step", "reset", "get", "look", "pfail", "choice", "readPrec_to_P", "readP_to_Prec", "readPrec_to_S", "readS_to_Prec", "_coconut_op_U2b_U2b_U2b", "_coconut_op_U3c_U2b_U2b"]  #112 (line in Coconut source)
