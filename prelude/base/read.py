#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x54d22029

# Compiled with Coconut version 3.4.0-post_dev10
# This file was compiled from ../../prelude-source/base/read.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The Read type class: parsing values from Haskell syntax.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev10', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)
from fractions import Fraction as _Fraction  #6 (line in Coconut source)

from prelude.util import readable_constructors  #8 (line in Coconut source)
from prelude.util import readable_infix_constructors  #8 (line in Coconut source)
from prelude.util import unalias  #8 (line in Coconut source)


class Read(T.Protocol):  #11 (line in Coconut source)
    """
    class Read a where
        readsPrec :: Int -> ReadS a
        readList :: ReadS [a]
    -- since Python can't dispatch on return types, read parses any Haskell
    --  syntax it knows: numbers, Chars and Strings (as strs), lists, tuples
    --  (with () as the empty tuple), Bools, Rationals ("n % d"), complex
    --  numbers ("re :+ im"), "fromList [...]" (as a dict or set), and the
    --  constructors of data types with deriving(Read), such as Maybe,
    --  Either, and Ordering (e.g. read("Just (-1)") == Just(-1)); read
    --  optionally takes the type to read, as in read("1", float) == 1.0
    """  #23 (line in Coconut source)


#: type ReadS a = String -> [(a, String)]
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #27 (line in Coconut source)
if TYPE_CHECKING:  #27 (line in Coconut source)
    ReadS: _coconut.typing.TypeAlias = '_coconut.typing.Callable[[str], _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_0, str])]]'  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    ReadS = _coconut_type_alias('ReadS', '_coconut.typing.Callable[[str], _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_0, str])]]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #27 (line in Coconut source)



# Lexing:

_single_chars = ",;()[]{}_`"  #32 (line in Coconut source)
_symbol_chars = "!@#$%&*+./<=>?\\^|:-~"  #33 (line in Coconut source)


def _is_id_char(c: str) -> bool:  #36 (line in Coconut source)
    return c.isalnum() or c in "_'"  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_id_char)  #36 (line in Coconut source)


def _span(pred: _coconut.typing.Callable[[str], bool], s: str) -> (_coconut.typing.Tuple[str, str]):  #40 (line in Coconut source)
    _coconut_where_n_0 = ((len)((tuple)((takewhile)(pred, s))))  #42 (line in Coconut source)


    return (s[:_coconut_where_n_0], s[_coconut_where_n_0:])  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_span)  #40 (line in Coconut source)


def lexDigits(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #50 (line in Coconut source)
    """
    import Numeric
    lexDigits :: ReadS String
    """  #54 (line in Coconut source)
    _coconut_where_ds_0, _coconut_where_rest_0 = _span(((lambda _coconut_obj: _coconut_obj.isdigit()) if TYPE_CHECKING else _coconut.operator.methodcaller("isdigit")), s)  #56 (line in Coconut source)


    return [(_coconut_where_ds_0, _coconut_where_rest_0),] if _coconut_where_ds_0 else []  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lexDigits)  #50 (line in Coconut source)


if TYPE_CHECKING:  #59 (line in Coconut source)
    def _lex_exp(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #59 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    @_coconut_mark_as_match  #59 (line in Coconut source)
    def _lex_exp(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #59 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #59 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #59 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #59 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #59 (line in Coconut source)
        if TYPE_CHECKING:  #59 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #59 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #59 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #59 (line in Coconut source)
        if not _coconut_match_check_0:  #61 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #61 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #61 (line in Coconut source)
            if TYPE_CHECKING:  #61 (line in Coconut source)
                s = _coconut_sentinel  #61 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #61 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_0  #61 (line in Coconut source)
                if not _coconut_match_kwargs:  #61 (line in Coconut source)
                    _coconut_match_check_0 = True  #61 (line in Coconut source)
            if _coconut_match_check_0:  #61 (line in Coconut source)
                if _coconut_match_set_name_s is not _coconut_sentinel:  #61 (line in Coconut source)
                    s = _coconut_match_set_name_s  #61 (line in Coconut source)
            if _coconut_match_check_0 and not (s[:1] in ("e", "E")):  #61 (line in Coconut source)
                _coconut_match_check_0 = False  #61 (line in Coconut source)

            if _coconut_match_check_0:  #61 (line in Coconut source)

                    if TYPE_CHECKING:  #61 (line in Coconut source)
                        assert s[:1] in ("e", "E")  #61 (line in Coconut source)
                    signed = [(s[:2] + ds, u) for ds, u in lexDigits(s[2:])] if s[1:2] in ("+", "-") else []  #62 (line in Coconut source)
                    unsigned = [(s[0] + ds, u) for ds, u in lexDigits(s[1:])]  #63 (line in Coconut source)
                    return (signed + unsigned) or [("", s),]  #64 (line in Coconut source)

        if not _coconut_match_check_0:  #65 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #65 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #65 (line in Coconut source)
            if TYPE_CHECKING:  #65 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #65 (line in Coconut source)
                s = _coconut_sentinel  #65 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #65 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_1  #65 (line in Coconut source)
                if not _coconut_match_kwargs:  #65 (line in Coconut source)
                    _coconut_match_check_0 = True  #65 (line in Coconut source)
            if _coconut_match_check_0:  #65 (line in Coconut source)
                if _coconut_match_set_name_s is not _coconut_sentinel:  #65 (line in Coconut source)
                    s = _coconut_match_set_name_s  #65 (line in Coconut source)

            if _coconut_match_check_0:  #65 (line in Coconut source)

                    return [("", s),]  #65 (line in Coconut source)



        if _coconut_match_check_0 is False:  #59 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lex_exp:', _coconut_match_args)  #59 (line in Coconut source)




if TYPE_CHECKING:  #68 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    def _lex_frac_exp(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #68 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #68 (line in Coconut source)
else:  #68 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    @_coconut_mark_as_match  #69 (line in Coconut source)
    def _lex_frac_exp(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #68 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #68 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #68 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #68 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #68 (line in Coconut source)
        if TYPE_CHECKING:  #68 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #68 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #68 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #68 (line in Coconut source)
        if not _coconut_match_check_1:  #70 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #70 (line in Coconut source)
            _coconut_match_set_name_frac = _coconut_sentinel  #70 (line in Coconut source)
            if TYPE_CHECKING:  #70 (line in Coconut source)
                frac = _coconut_sentinel  #70 (line in Coconut source)
            if _coconut_match_args_len == 1:  #70 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith(".")):  #70 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0][1:]  #70 (line in Coconut source)
                    _coconut_match_set_name_frac = _coconut_match_temp_2  #70 (line in Coconut source)
                    if not _coconut_match_kwargs:  #70 (line in Coconut source)
                        _coconut_match_check_1 = True  #70 (line in Coconut source)
            if _coconut_match_check_1:  #70 (line in Coconut source)
                if _coconut_match_set_name_frac is not _coconut_sentinel:  #70 (line in Coconut source)
                    frac = _coconut_match_set_name_frac  #70 (line in Coconut source)
            if _coconut_match_check_1 and not (frac[:1].isdigit()):  #70 (line in Coconut source)
                _coconut_match_check_1 = False  #70 (line in Coconut source)

            if _coconut_match_check_1:  #70 (line in Coconut source)

                    if TYPE_CHECKING:  #70 (line in Coconut source)
                        assert frac[:1].isdigit()  #70 (line in Coconut source)
                    return [("." + ds + e, u) for ds, t in lexDigits(frac) for e, u in _lex_exp(t)]  #70 (line in Coconut source)

        if not _coconut_match_check_1:  #71 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #71 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #71 (line in Coconut source)
            if TYPE_CHECKING:  #71 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #71 (line in Coconut source)
                s = _coconut_sentinel  #71 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #71 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_3  #71 (line in Coconut source)
                if not _coconut_match_kwargs:  #71 (line in Coconut source)
                    _coconut_match_check_1 = True  #71 (line in Coconut source)
            if _coconut_match_check_1:  #71 (line in Coconut source)
                if _coconut_match_set_name_s is not _coconut_sentinel:  #71 (line in Coconut source)
                    s = _coconut_match_set_name_s  #71 (line in Coconut source)

            if _coconut_match_check_1:  #71 (line in Coconut source)

                    return _coconut_tail_call_of(_lex_exp)(s)  #71 (line in Coconut source)



        if _coconut_match_check_1 is False:  #68 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lex_frac_exp:', _coconut_match_args)  #68 (line in Coconut source)




_ascii_names: T.Tuple[str, ...] = ("NUL", "SOH", "STX", "ETX", "EOT", "ENQ", "ACK", "BEL", "BS", "HT", "LF", "VT", "FF", "CR", "SO", "SI", "DLE", "DC1", "DC2", "DC3", "DC4", "NAK", "SYN", "ETB", "CAN", "EM", "SUB", "ESC", "FS", "GS", "RS", "US", "SP")  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)

#: the characters with ASCII control names (and SP and DEL)
_ascii_codes: T.Dict[str, str] = {**{name: chr(i) for i, name in enumerate(_ascii_names)}, "DEL": "\x7f"}  #81 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #81 (line in Coconut source)

#: longest first, so that SOH isn't read as SO followed by H
_ascii_by_length: T.List[str] = sorted(_ascii_codes, key=len, reverse=True)  #84 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)

_simple_escapes: T.Dict[str, str] = {"a": "\a", "b": "\b", "f": "\f", "n": "\n", "r": "\r", "t": "\t", "v": "\v", "\\": "\\", '"': '"', "'": "'"}  #86 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #86 (line in Coconut source)


def _char_in_base(base: int, digits: str, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #100 (line in Coconut source)
    _coconut_where_ds_1, _coconut_where_rest_1 = _span(lambda c: c in digits, s)  #102 (line in Coconut source)


    return [(chr(int(_coconut_where_ds_1, base)), _coconut_where_rest_1),] if _coconut_where_ds_1 else []  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_char_in_base)  #100 (line in Coconut source)


if TYPE_CHECKING:  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    def readLitChar(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #105 (line in Coconut source)
        """
    import Data.Char
    readLitChar :: ReadS Char
    -- reads one (possibly escaped) character, as it would appear in a
    --  Haskell character or string literal
    """  #105 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #105 (line in Coconut source)
else:  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    @_coconut_mark_as_match  #111 (line in Coconut source)
    def readLitChar(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #105 (line in Coconut source)
        """
    import Data.Char
    readLitChar :: ReadS Char
    -- reads one (possibly escaped) character, as it would appear in a
    --  Haskell character or string literal
    """  #105 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #105 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #105 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #105 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #105 (line in Coconut source)
        if TYPE_CHECKING:  #105 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #105 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #105 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #105 (line in Coconut source)
        if not _coconut_match_check_2:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #113 (line in Coconut source)
            if _coconut_match_args_len == 1:  #113 (line in Coconut source)
                if _coconut_match_args[0] == "":  #113 (line in Coconut source)
                    if not _coconut_match_kwargs:  #113 (line in Coconut source)
                        _coconut_match_check_2 = True  #113 (line in Coconut source)

            if _coconut_match_check_2:  #113 (line in Coconut source)

                    return []  #113 (line in Coconut source)

        if not _coconut_match_check_2:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #114 (line in Coconut source)
            _coconut_match_set_name_esc = _coconut_sentinel  #114 (line in Coconut source)
            if TYPE_CHECKING:  #114 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #114 (line in Coconut source)
                esc = _coconut_sentinel  #114 (line in Coconut source)
            if _coconut_match_args_len == 1:  #114 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("\\")):  #114 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0][1:]  #114 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_4  #114 (line in Coconut source)
                    if not _coconut_match_kwargs:  #114 (line in Coconut source)
                        _coconut_match_check_2 = True  #114 (line in Coconut source)
            if _coconut_match_check_2:  #114 (line in Coconut source)
                if _coconut_match_set_name_esc is not _coconut_sentinel:  #114 (line in Coconut source)
                    esc = _coconut_match_set_name_esc  #114 (line in Coconut source)
            if _coconut_match_check_2 and not (esc[:1] in _simple_escapes and esc[:1]):  #114 (line in Coconut source)
                _coconut_match_check_2 = False  #114 (line in Coconut source)

            if _coconut_match_check_2:  #114 (line in Coconut source)

                    if TYPE_CHECKING:  #114 (line in Coconut source)
                        assert esc[:1] in _simple_escapes and esc[:1]  #114 (line in Coconut source)
                    return [(_simple_escapes[esc[0]], esc[1:]),]  #114 (line in Coconut source)

        if not _coconut_match_check_2:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #115 (line in Coconut source)
            _coconut_match_set_name_esc = _coconut_sentinel  #115 (line in Coconut source)
            if TYPE_CHECKING:  #115 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #115 (line in Coconut source)
                esc = _coconut_sentinel  #115 (line in Coconut source)
            if _coconut_match_args_len == 1:  #115 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 2) and (_coconut_match_args[0].startswith("\\^")):  #115 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0][2:]  #115 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_5  #115 (line in Coconut source)
                    if not _coconut_match_kwargs:  #115 (line in Coconut source)
                        _coconut_match_check_2 = True  #115 (line in Coconut source)
            if _coconut_match_check_2:  #115 (line in Coconut source)
                if _coconut_match_set_name_esc is not _coconut_sentinel:  #115 (line in Coconut source)
                    esc = _coconut_match_set_name_esc  #115 (line in Coconut source)
            if _coconut_match_check_2 and not (esc[:1] and "@" <= esc[0] <= "_"):  #115 (line in Coconut source)
                _coconut_match_check_2 = False  #115 (line in Coconut source)

            if _coconut_match_check_2:  #115 (line in Coconut source)

                    if TYPE_CHECKING:  #115 (line in Coconut source)
                        assert esc[:1] and "@" <= esc[0] <= "_"  #115 (line in Coconut source)
                    return [(chr(ord(esc[0]) - 64), esc[1:]),]  #115 (line in Coconut source)

        if not _coconut_match_check_2:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #116 (line in Coconut source)
            _coconut_match_set_name_esc = _coconut_sentinel  #116 (line in Coconut source)
            if TYPE_CHECKING:  #116 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #116 (line in Coconut source)
                esc = _coconut_sentinel  #116 (line in Coconut source)
            if _coconut_match_args_len == 1:  #116 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("\\")):  #116 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0][1:]  #116 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_6  #116 (line in Coconut source)
                    if not _coconut_match_kwargs:  #116 (line in Coconut source)
                        _coconut_match_check_2 = True  #116 (line in Coconut source)
            if _coconut_match_check_2:  #116 (line in Coconut source)
                if _coconut_match_set_name_esc is not _coconut_sentinel:  #116 (line in Coconut source)
                    esc = _coconut_match_set_name_esc  #116 (line in Coconut source)
            if _coconut_match_check_2 and not (esc[:1].isdigit()):  #116 (line in Coconut source)
                _coconut_match_check_2 = False  #116 (line in Coconut source)

            if _coconut_match_check_2:  #116 (line in Coconut source)

                    if TYPE_CHECKING:  #116 (line in Coconut source)
                        assert esc[:1].isdigit()  #116 (line in Coconut source)
                    return _coconut_tail_call_of(_char_in_base)(10, "0123456789", esc)  #116 (line in Coconut source)

        if not _coconut_match_check_2:  #117 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #117 (line in Coconut source)
            _coconut_match_set_name_esc = _coconut_sentinel  #117 (line in Coconut source)
            if TYPE_CHECKING:  #117 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #117 (line in Coconut source)
                esc = _coconut_sentinel  #117 (line in Coconut source)
            if _coconut_match_args_len == 1:  #117 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 2) and (_coconut_match_args[0].startswith("\\x")):  #117 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0][2:]  #117 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_7  #117 (line in Coconut source)
                    if not _coconut_match_kwargs:  #117 (line in Coconut source)
                        _coconut_match_check_2 = True  #117 (line in Coconut source)
            if _coconut_match_check_2:  #117 (line in Coconut source)
                if _coconut_match_set_name_esc is not _coconut_sentinel:  #117 (line in Coconut source)
                    esc = _coconut_match_set_name_esc  #117 (line in Coconut source)

            if _coconut_match_check_2:  #117 (line in Coconut source)

                    return _coconut_tail_call_of(_char_in_base)(16, "0123456789abcdefABCDEF", esc)  #117 (line in Coconut source)

        if not _coconut_match_check_2:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #118 (line in Coconut source)
            _coconut_match_set_name_esc = _coconut_sentinel  #118 (line in Coconut source)
            if TYPE_CHECKING:  #118 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #118 (line in Coconut source)
                esc = _coconut_sentinel  #118 (line in Coconut source)
            if _coconut_match_args_len == 1:  #118 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 2) and (_coconut_match_args[0].startswith("\\o")):  #118 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0][2:]  #118 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_8  #118 (line in Coconut source)
                    if not _coconut_match_kwargs:  #118 (line in Coconut source)
                        _coconut_match_check_2 = True  #118 (line in Coconut source)
            if _coconut_match_check_2:  #118 (line in Coconut source)
                if _coconut_match_set_name_esc is not _coconut_sentinel:  #118 (line in Coconut source)
                    esc = _coconut_match_set_name_esc  #118 (line in Coconut source)

            if _coconut_match_check_2:  #118 (line in Coconut source)

                    return _coconut_tail_call_of(_char_in_base)(8, "01234567", esc)  #118 (line in Coconut source)

        if not _coconut_match_check_2:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #119 (line in Coconut source)
            _coconut_match_set_name_esc = _coconut_sentinel  #119 (line in Coconut source)
            if TYPE_CHECKING:  #119 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #119 (line in Coconut source)
                esc = _coconut_sentinel  #119 (line in Coconut source)
            if _coconut_match_args_len == 1:  #119 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("\\")):  #119 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0][1:]  #119 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_9  #119 (line in Coconut source)
                    if not _coconut_match_kwargs:  #119 (line in Coconut source)
                        _coconut_match_check_2 = True  #119 (line in Coconut source)
            if _coconut_match_check_2:  #119 (line in Coconut source)
                if _coconut_match_set_name_esc is not _coconut_sentinel:  #119 (line in Coconut source)
                    esc = _coconut_match_set_name_esc  #119 (line in Coconut source)

            if _coconut_match_check_2:  #119 (line in Coconut source)

                    return [(_ascii_codes[name], esc[len(name):]) for name in _ascii_by_length if esc.startswith(name)][:1]  #119 (line in Coconut source)

        if not _coconut_match_check_2:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #122 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #122 (line in Coconut source)
            if TYPE_CHECKING:  #122 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #122 (line in Coconut source)
                s = _coconut_sentinel  #122 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #122 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_10  #122 (line in Coconut source)
                if not _coconut_match_kwargs:  #122 (line in Coconut source)
                    _coconut_match_check_2 = True  #122 (line in Coconut source)
            if _coconut_match_check_2:  #122 (line in Coconut source)
                if _coconut_match_set_name_s is not _coconut_sentinel:  #122 (line in Coconut source)
                    s = _coconut_match_set_name_s  #122 (line in Coconut source)

            if _coconut_match_check_2:  #122 (line in Coconut source)

                    return [(s[0], s[1:]),]  #122 (line in Coconut source)



        if _coconut_match_check_2 is False:  #105 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def readLitChar:', _coconut_match_args)  #105 (line in Coconut source)




def lexLitChar(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #125 (line in Coconut source)
    """
    import Data.Char
    lexLitChar :: ReadS String
    -- like readLitChar, but returns the unprocessed text of the character
    """  #130 (line in Coconut source)
    return [(s[:len(s) - len(rest)], rest) for _, rest in readLitChar(s)]  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lexLitChar)  #125 (line in Coconut source)


if TYPE_CHECKING:  #134 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    def _read_string_body(acc: T.Tuple[str, ...], rest: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #134 (line in Coconut source)
        """Read the rest of a string literal after its opening quote, after the characters in acc."""  #134 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #134 (line in Coconut source)
else:  #134 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    @_coconut_mark_as_match  #135 (line in Coconut source)
    def _read_string_body(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #134 (line in Coconut source)
        """Read the rest of a string literal after its opening quote, after the characters in acc."""  #134 (line in Coconut source)
        def _coconut_mock_0(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #134 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #134 (line in Coconut source)
        while True:  #134 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #134 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #134 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #134 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #134 (line in Coconut source)
            if TYPE_CHECKING:  #134 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #134 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #134 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #134 (line in Coconut source)
            if not _coconut_match_check_3:  #137 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #137 (line in Coconut source)
                if _coconut_match_args_len == 2:  #137 (line in Coconut source)
                    if _coconut_match_args[1] == "":  #137 (line in Coconut source)
                        if not _coconut_match_kwargs:  #137 (line in Coconut source)
                            _coconut_match_check_3 = True  #137 (line in Coconut source)

                if _coconut_match_check_3:  #137 (line in Coconut source)

                        return []  #137 (line in Coconut source)

            if not _coconut_match_check_3:  #138 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #138 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #138 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #138 (line in Coconut source)
                if TYPE_CHECKING:  #138 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #138 (line in Coconut source)
                    acc = _coconut_sentinel  #138 (line in Coconut source)
                    rest = _coconut_sentinel  #138 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #138 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith('"')):  #138 (line in Coconut source)
                        _coconut_match_set_name_acc = _coconut_match_args[0]  #138 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_args[1][1:]  #138 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_11  #138 (line in Coconut source)
                        if not _coconut_match_kwargs:  #138 (line in Coconut source)
                            _coconut_match_check_3 = True  #138 (line in Coconut source)
                if _coconut_match_check_3:  #138 (line in Coconut source)
                    if _coconut_match_set_name_acc is not _coconut_sentinel:  #138 (line in Coconut source)
                        acc = _coconut_match_set_name_acc  #138 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #138 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #138 (line in Coconut source)

                if _coconut_match_check_3:  #138 (line in Coconut source)

                        return [("".join(acc), rest),]  #138 (line in Coconut source)

            if not _coconut_match_check_3:  #139 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #139 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #139 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #139 (line in Coconut source)
                if TYPE_CHECKING:  #139 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #139 (line in Coconut source)
                    acc = _coconut_sentinel  #139 (line in Coconut source)
                    rest = _coconut_sentinel  #139 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #139 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 2) and (_coconut_match_args[1].startswith("\\&")):  #139 (line in Coconut source)
                        _coconut_match_set_name_acc = _coconut_match_args[0]  #139 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_args[1][2:]  #139 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_12  #139 (line in Coconut source)
                        if not _coconut_match_kwargs:  #139 (line in Coconut source)
                            _coconut_match_check_3 = True  #139 (line in Coconut source)
                if _coconut_match_check_3:  #139 (line in Coconut source)
                    if _coconut_match_set_name_acc is not _coconut_sentinel:  #139 (line in Coconut source)
                        acc = _coconut_match_set_name_acc  #139 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #139 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #139 (line in Coconut source)
# a string gap: backslash, whitespace, backslash
                if _coconut_match_check_3:  #139 (line in Coconut source)

                        try:  #139 (line in Coconut source)
                            _coconut_tre_check_0 = _read_string_body is _coconut_recursive_func_0  #139 (line in Coconut source)
                        except _coconut.NameError:  #139 (line in Coconut source)
                            _coconut_tre_check_0 = False  #139 (line in Coconut source)
                        if _coconut_tre_check_0:  #139 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(acc, rest)  #139 (line in Coconut source)
                            continue  #139 (line in Coconut source)
                        else:  #139 (line in Coconut source)
                            return _coconut_tail_call_of(_read_string_body)(acc, rest)  #139 (line in Coconut source)



            if not _coconut_match_check_3:  #141 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #141 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #141 (line in Coconut source)
                _coconut_match_set_name_gap = _coconut_sentinel  #141 (line in Coconut source)
                if TYPE_CHECKING:  #141 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #141 (line in Coconut source)
                    acc = _coconut_sentinel  #141 (line in Coconut source)
                    gap = _coconut_sentinel  #141 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #141 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith("\\")):  #141 (line in Coconut source)
                        _coconut_match_set_name_acc = _coconut_match_args[0]  #141 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_args[1][1:]  #141 (line in Coconut source)
                        _coconut_match_set_name_gap = _coconut_match_temp_13  #141 (line in Coconut source)
                        if not _coconut_match_kwargs:  #141 (line in Coconut source)
                            _coconut_match_check_3 = True  #141 (line in Coconut source)
                if _coconut_match_check_3:  #141 (line in Coconut source)
                    if _coconut_match_set_name_acc is not _coconut_sentinel:  #141 (line in Coconut source)
                        acc = _coconut_match_set_name_acc  #141 (line in Coconut source)
                    if _coconut_match_set_name_gap is not _coconut_sentinel:  #141 (line in Coconut source)
                        gap = _coconut_match_set_name_gap  #141 (line in Coconut source)
                if _coconut_match_check_3 and not (gap[:1].isspace()):  #141 (line in Coconut source)
                    _coconut_match_check_3 = False  #141 (line in Coconut source)

                if _coconut_match_check_3:  #141 (line in Coconut source)

                        if TYPE_CHECKING:  #141 (line in Coconut source)
                            assert gap[:1].isspace()  #141 (line in Coconut source)
                        gap_end = gap.find("\\")  #142 (line in Coconut source)
                        if gap_end >= 0:  #143 (line in Coconut source)
                            try:  #143 (line in Coconut source)
                                _coconut_tre_check_0 = _read_string_body is _coconut_recursive_func_0  #143 (line in Coconut source)
                            except _coconut.NameError:  #143 (line in Coconut source)
                                _coconut_tre_check_0 = False  #143 (line in Coconut source)
                            if _coconut_tre_check_0:  #143 (line in Coconut source)
                                (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(acc, gap[gap_end + 1:])  #143 (line in Coconut source)
                                continue  #143 (line in Coconut source)
                            else:  #143 (line in Coconut source)
                                return _coconut_tail_call_of(_read_string_body)(acc, gap[gap_end + 1:])  #143 (line in Coconut source)

                        return []  #143 (line in Coconut source)

            if not _coconut_match_check_3:  #144 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #144 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #144 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #144 (line in Coconut source)
                if TYPE_CHECKING:  #144 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #144 (line in Coconut source)
                    acc = _coconut_sentinel  #144 (line in Coconut source)
                    rest = _coconut_sentinel  #144 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #144 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("acc")  #144 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #144 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_match_temp_14  #144 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_15  #144 (line in Coconut source)
                    if not _coconut_match_kwargs:  #144 (line in Coconut source)
                        _coconut_match_check_3 = True  #144 (line in Coconut source)
                if _coconut_match_check_3:  #144 (line in Coconut source)
                    if _coconut_match_set_name_acc is not _coconut_sentinel:  #144 (line in Coconut source)
                        acc = _coconut_match_set_name_acc  #144 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #144 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #144 (line in Coconut source)
                if _coconut_match_check_3 and not (readLitChar(rest)):  #144 (line in Coconut source)
                    _coconut_match_check_3 = False  #144 (line in Coconut source)

                if _coconut_match_check_3:  #144 (line in Coconut source)

                        if TYPE_CHECKING:  #144 (line in Coconut source)
                            assert readLitChar(rest)  #144 (line in Coconut source)
                        [(c, after)] = readLitChar(rest)  #145 (line in Coconut source)
                        try:  #146 (line in Coconut source)
                            _coconut_tre_check_0 = _read_string_body is _coconut_recursive_func_0  #146 (line in Coconut source)
                        except _coconut.NameError:  #146 (line in Coconut source)
                            _coconut_tre_check_0 = False  #146 (line in Coconut source)
                        if _coconut_tre_check_0:  #146 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(acc + (c,), after)  #146 (line in Coconut source)
                            continue  #146 (line in Coconut source)
                        else:  #146 (line in Coconut source)
                            return _coconut_tail_call_of(_read_string_body)(acc + (c,), after)  #146 (line in Coconut source)


            if not _coconut_match_check_3:  #147 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #147 (line in Coconut source)
                if TYPE_CHECKING:  #147 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #147 (line in Coconut source)
                if _coconut_match_args_len == 2:  #147 (line in Coconut source)
                    if not _coconut_match_kwargs:  #147 (line in Coconut source)
                        _coconut_match_check_3 = True  #147 (line in Coconut source)

                if _coconut_match_check_3:  #147 (line in Coconut source)

                        return []  #147 (line in Coconut source)


#: the digits of each base that a number literal can be written in

            if _coconut_match_check_3 is False:  #134 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _read_string_body:', _coconut_match_args)  #134 (line in Coconut source)
            return None  #134 (line in Coconut source)

    _coconut_recursive_func_0 = _read_string_body  #134 (line in Coconut source)



_base_digits: T.Dict[str, str] = {"x": "0123456789abcdefABCDEF", "o": "01234567", "b": "01"}  #151 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #151 (line in Coconut source)


if TYPE_CHECKING:  #154 (line in Coconut source)
    @_coconut_tco  #154 (line in Coconut source)
    def lex(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #154 (line in Coconut source)
        """
    lex :: ReadS String
    -- lex reads a single Haskell token from the beginning of a string,
    --  skipping leading whitespace, as in the Haskell Report
    """  #154 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #154 (line in Coconut source)
else:  #154 (line in Coconut source)
    @_coconut_tco  #154 (line in Coconut source)
    @_coconut_mark_as_match  #159 (line in Coconut source)
    def lex(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #154 (line in Coconut source)
        """
    lex :: ReadS String
    -- lex reads a single Haskell token from the beginning of a string,
    --  skipping leading whitespace, as in the Haskell Report
    """  #154 (line in Coconut source)
        def _coconut_mock_1(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #154 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #154 (line in Coconut source)
        while True:  #154 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #154 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #154 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #154 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #154 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #154 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #154 (line in Coconut source)
            if not _coconut_match_check_4:  #161 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #161 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #161 (line in Coconut source)
                if TYPE_CHECKING:  #161 (line in Coconut source)
                    s = _coconut_sentinel  #161 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #161 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_16  #161 (line in Coconut source)
                    if not _coconut_match_kwargs:  #161 (line in Coconut source)
                        _coconut_match_check_4 = True  #161 (line in Coconut source)
                if _coconut_match_check_4:  #161 (line in Coconut source)
                    if _coconut_match_set_name_s is not _coconut_sentinel:  #161 (line in Coconut source)
                        s = _coconut_match_set_name_s  #161 (line in Coconut source)
                if _coconut_match_check_4 and not (s[:1].isspace()):  #161 (line in Coconut source)
                    _coconut_match_check_4 = False  #161 (line in Coconut source)

                if _coconut_match_check_4:  #161 (line in Coconut source)

                        if TYPE_CHECKING:  #161 (line in Coconut source)
                            assert s[:1].isspace()  #161 (line in Coconut source)
                        try:  #161 (line in Coconut source)
                            _coconut_tre_check_0 = lex is _coconut_recursive_func_1  #161 (line in Coconut source)
                        except _coconut.NameError:  #161 (line in Coconut source)
                            _coconut_tre_check_0 = False  #161 (line in Coconut source)
                        if _coconut_tre_check_0:  #161 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(s.lstrip())  #161 (line in Coconut source)
                            continue  #161 (line in Coconut source)
                        else:  #161 (line in Coconut source)
                            return _coconut_tail_call_of(lex)(s.lstrip())  #161 (line in Coconut source)


            if not _coconut_match_check_4:  #162 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #162 (line in Coconut source)
                if TYPE_CHECKING:  #162 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #162 (line in Coconut source)
                if _coconut_match_args_len == 1:  #162 (line in Coconut source)
                    if _coconut_match_args[0] == "":  #162 (line in Coconut source)
                        if not _coconut_match_kwargs:  #162 (line in Coconut source)
                            _coconut_match_check_4 = True  #162 (line in Coconut source)

                if _coconut_match_check_4:  #162 (line in Coconut source)

                        return [("", ""),]  #162 (line in Coconut source)

            if not _coconut_match_check_4:  #163 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #163 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #163 (line in Coconut source)
                if TYPE_CHECKING:  #163 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #163 (line in Coconut source)
                    rest = _coconut_sentinel  #163 (line in Coconut source)
                if _coconut_match_args_len == 1:  #163 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("'")):  #163 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_args[0][1:]  #163 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_17  #163 (line in Coconut source)
                        if not _coconut_match_kwargs:  #163 (line in Coconut source)
                            _coconut_match_check_4 = True  #163 (line in Coconut source)
                if _coconut_match_check_4:  #163 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #163 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #163 (line in Coconut source)

                if _coconut_match_check_4:  #163 (line in Coconut source)

                        return [("'" + ch + "'", t[1:]) for ch, t in lexLitChar(rest) if ch != "'" and t[:1] == "'"]  #163 (line in Coconut source)

            if not _coconut_match_check_4:  #168 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #168 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #168 (line in Coconut source)
                if TYPE_CHECKING:  #168 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #168 (line in Coconut source)
                    rest = _coconut_sentinel  #168 (line in Coconut source)
                if _coconut_match_args_len == 1:  #168 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith('"')):  #168 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_args[0][1:]  #168 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_18  #168 (line in Coconut source)
                        if not _coconut_match_kwargs:  #168 (line in Coconut source)
                            _coconut_match_check_4 = True  #168 (line in Coconut source)
                if _coconut_match_check_4:  #168 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #168 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #168 (line in Coconut source)

                if _coconut_match_check_4:  #168 (line in Coconut source)

                        return [('"' + rest[:len(rest) - len(t)], t) for _, t in _read_string_body((), rest)]  #168 (line in Coconut source)

            if not _coconut_match_check_4:  #169 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #169 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #169 (line in Coconut source)
                if TYPE_CHECKING:  #169 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #169 (line in Coconut source)
                    s = _coconut_sentinel  #169 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #169 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #169 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_19  #169 (line in Coconut source)
                    if not _coconut_match_kwargs:  #169 (line in Coconut source)
                        _coconut_match_check_4 = True  #169 (line in Coconut source)
                if _coconut_match_check_4:  #169 (line in Coconut source)
                    if _coconut_match_set_name_s is not _coconut_sentinel:  #169 (line in Coconut source)
                        s = _coconut_match_set_name_s  #169 (line in Coconut source)
                if _coconut_match_check_4 and not (s[0] in _single_chars):  #169 (line in Coconut source)
                    _coconut_match_check_4 = False  #169 (line in Coconut source)

                if _coconut_match_check_4:  #169 (line in Coconut source)

                        if TYPE_CHECKING:  #169 (line in Coconut source)
                            assert s[0] in _single_chars  #169 (line in Coconut source)
                        return [(s[0], s[1:]),]  #169 (line in Coconut source)

            if not _coconut_match_check_4:  #170 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #170 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #170 (line in Coconut source)
                if TYPE_CHECKING:  #170 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #170 (line in Coconut source)
                    s = _coconut_sentinel  #170 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #170 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_20  #170 (line in Coconut source)
                    if not _coconut_match_kwargs:  #170 (line in Coconut source)
                        _coconut_match_check_4 = True  #170 (line in Coconut source)
                if _coconut_match_check_4:  #170 (line in Coconut source)
                    if _coconut_match_set_name_s is not _coconut_sentinel:  #170 (line in Coconut source)
                        s = _coconut_match_set_name_s  #170 (line in Coconut source)
                if _coconut_match_check_4 and not (s[0] in _symbol_chars):  #170 (line in Coconut source)
                    _coconut_match_check_4 = False  #170 (line in Coconut source)

                if _coconut_match_check_4:  #170 (line in Coconut source)

                        if TYPE_CHECKING:  #170 (line in Coconut source)
                            assert s[0] in _symbol_chars  #170 (line in Coconut source)
                        return [_span(lambda x: x in _symbol_chars, s),]  #170 (line in Coconut source)

            if not _coconut_match_check_4:  #171 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #171 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #171 (line in Coconut source)
                if TYPE_CHECKING:  #171 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #171 (line in Coconut source)
                    s = _coconut_sentinel  #171 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #171 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #171 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_21  #171 (line in Coconut source)
                    if not _coconut_match_kwargs:  #171 (line in Coconut source)
                        _coconut_match_check_4 = True  #171 (line in Coconut source)
                if _coconut_match_check_4:  #171 (line in Coconut source)
                    if _coconut_match_set_name_s is not _coconut_sentinel:  #171 (line in Coconut source)
                        s = _coconut_match_set_name_s  #171 (line in Coconut source)
                if _coconut_match_check_4 and not (s[0].isalpha()):  #171 (line in Coconut source)
                    _coconut_match_check_4 = False  #171 (line in Coconut source)

                if _coconut_match_check_4:  #171 (line in Coconut source)

                        if TYPE_CHECKING:  #171 (line in Coconut source)
                            assert s[0].isalpha()  #171 (line in Coconut source)
                        return [_span(_is_id_char, s),]  #171 (line in Coconut source)

            if not _coconut_match_check_4:  #172 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #172 (line in Coconut source)
                _coconut_match_set_name_based = _coconut_sentinel  #172 (line in Coconut source)
                if TYPE_CHECKING:  #172 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #172 (line in Coconut source)
                    based = _coconut_sentinel  #172 (line in Coconut source)
                if _coconut_match_args_len == 1:  #172 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("0")):  #172 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_args[0][1:]  #172 (line in Coconut source)
                        _coconut_match_set_name_based = _coconut_match_temp_22  #172 (line in Coconut source)
                        if not _coconut_match_kwargs:  #172 (line in Coconut source)
                            _coconut_match_check_4 = True  #172 (line in Coconut source)
                if _coconut_match_check_4:  #172 (line in Coconut source)
                    if _coconut_match_set_name_based is not _coconut_sentinel:  #172 (line in Coconut source)
                        based = _coconut_match_set_name_based  #172 (line in Coconut source)
                if _coconut_match_check_4 and not (based[:1].lower() in _base_digits and based[1:2] and based[1] in _base_digits[based[0].lower()]):  #172 (line in Coconut source)
                    _coconut_match_check_4 = False  #172 (line in Coconut source)

                if _coconut_match_check_4:  #172 (line in Coconut source)

                        if TYPE_CHECKING:  #172 (line in Coconut source)
                            assert based[:1].lower() in _base_digits and based[1:2] and based[1] in _base_digits[based[0].lower()]  #172 (line in Coconut source)
                        _coconut_where_ds_2, _coconut_where_rest_2 = _span(lambda x: x in _base_digits[based[0].lower()], based[1:])  #176 (line in Coconut source)
                        return [("0" + based[0] + _coconut_where_ds_2, _coconut_where_rest_2),]  #175 (line in Coconut source)


            if not _coconut_match_check_4:  #177 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #177 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #177 (line in Coconut source)
                if TYPE_CHECKING:  #177 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #177 (line in Coconut source)
                    s = _coconut_sentinel  #177 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #177 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #177 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_23  #177 (line in Coconut source)
                    if not _coconut_match_kwargs:  #177 (line in Coconut source)
                        _coconut_match_check_4 = True  #177 (line in Coconut source)
                if _coconut_match_check_4:  #177 (line in Coconut source)
                    if _coconut_match_set_name_s is not _coconut_sentinel:  #177 (line in Coconut source)
                        s = _coconut_match_set_name_s  #177 (line in Coconut source)
                if _coconut_match_check_4 and not (s[0].isdigit()):  #177 (line in Coconut source)
                    _coconut_match_check_4 = False  #177 (line in Coconut source)

                if _coconut_match_check_4:  #177 (line in Coconut source)

                        if TYPE_CHECKING:  #177 (line in Coconut source)
                            assert s[0].isdigit()  #177 (line in Coconut source)
                        _coconut_where_ds_3, _coconut_where_t_0 = _span(((lambda _coconut_obj: _coconut_obj.isdigit()) if TYPE_CHECKING else _coconut.operator.methodcaller("isdigit")), s)  #179 (line in Coconut source)
                        return [(_coconut_where_ds_3 + fe, u) for fe, u in _lex_frac_exp(_coconut_where_t_0)]  #178 (line in Coconut source)


            if not _coconut_match_check_4:  #180 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #180 (line in Coconut source)
                if TYPE_CHECKING:  #180 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #180 (line in Coconut source)
                if _coconut_match_args_len == 1:  #180 (line in Coconut source)
                    if not _coconut_match_kwargs:  #180 (line in Coconut source)
                        _coconut_match_check_4 = True  #180 (line in Coconut source)

                if _coconut_match_check_4:  #180 (line in Coconut source)

                        return []  #180 (line in Coconut source)


# Parsing:



            if _coconut_match_check_4 is False:  #154 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def lex:', _coconut_match_args)  #154 (line in Coconut source)
            return None  #154 (line in Coconut source)

    _coconut_recursive_func_1 = lex  #154 (line in Coconut source)



def _expect(token: str, s: str) -> _coconut.typing.Optional[str]:  #186 (line in Coconut source)
    """The rest of s after token, if token comes next."""  #187 (line in Coconut source)
    _coconut_match_to_0 = lex(s)  #188 (line in Coconut source)
    _coconut_match_check_5 = False  #188 (line in Coconut source)
    _coconut_match_temp_24 = False  #188 (line in Coconut source)
    _coconut_match_temp_25 = False  #188 (line in Coconut source)
    _coconut_match_set_name_rest = _coconut_sentinel  #188 (line in Coconut source)
    if TYPE_CHECKING:  #188 (line in Coconut source)
        rest = _coconut_sentinel  #188 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_match_to_0, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_to_0) == 1):  #188 (line in Coconut source)
        _coconut_match_temp_24 = _coconut.isinstance(_coconut_match_to_0, _coconut.str_like_types)  #188 (line in Coconut source)
        _coconut_match_temp_26 = _coconut_match_to_0[0]  #188 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_26, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_26) == 2) and (_coconut_match_temp_26[0] == token):  #188 (line in Coconut source)
            _coconut_match_temp_25 = _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)  #188 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_26[1]  #188 (line in Coconut source)
            _coconut_match_check_5 = True  #188 (line in Coconut source)
    if _coconut_match_check_5:  #188 (line in Coconut source)
        if _coconut_match_set_name_rest is not _coconut_sentinel:  #188 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #188 (line in Coconut source)
    if _coconut_match_check_5 and (_coconut_match_temp_24 or _coconut_match_temp_25):  #188 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match [(==token, rest)] in lex(s):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #188 (line in Coconut source)
    if _coconut_match_check_5:  #188 (line in Coconut source)
        return rest  #189 (line in Coconut source)
    return None  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expect)  #186 (line in Coconut source)


def _after(tokens: _coconut.typing.Iterable[str], s: str) -> _coconut.typing.Sequence[str]:  #193 (line in Coconut source)
    """The rest of s after tokens, if they come next (as a list of zero or one strs)."""  #194 (line in Coconut source)
    return reduce(lambda rests, token: [u for t in rests for u in (_expect(token, t),) if u is not None], tokens, [s,])  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after)  #193 (line in Coconut source)


if TYPE_CHECKING:  #198 (line in Coconut source)
    def _read_number_token(token: str) -> T.Any:  #198 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #198 (line in Coconut source)
else:  #198 (line in Coconut source)
    @_coconut_mark_as_match  #198 (line in Coconut source)
    def _read_number_token(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #198 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #198 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #198 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #198 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #198 (line in Coconut source)
        if TYPE_CHECKING:  #198 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #198 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #198 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #198 (line in Coconut source)
        if not _coconut_match_check_6:  #200 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #200 (line in Coconut source)
            _coconut_match_set_name_token = _coconut_sentinel  #200 (line in Coconut source)
            if TYPE_CHECKING:  #200 (line in Coconut source)
                token = _coconut_sentinel  #200 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #200 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #200 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_27  #200 (line in Coconut source)
                if not _coconut_match_kwargs:  #200 (line in Coconut source)
                    _coconut_match_check_6 = True  #200 (line in Coconut source)
            if _coconut_match_check_6:  #200 (line in Coconut source)
                if _coconut_match_set_name_token is not _coconut_sentinel:  #200 (line in Coconut source)
                    token = _coconut_match_set_name_token  #200 (line in Coconut source)
            if _coconut_match_check_6 and not (token[:2].lower() in ("0x", "0o", "0b")):  #200 (line in Coconut source)
                _coconut_match_check_6 = False  #200 (line in Coconut source)

            if _coconut_match_check_6:  #200 (line in Coconut source)

                    if TYPE_CHECKING:  #200 (line in Coconut source)
                        assert token[:2].lower() in ("0x", "0o", "0b")  #200 (line in Coconut source)
                    return int(token, 0)  #200 (line in Coconut source)

        if not _coconut_match_check_6:  #201 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #201 (line in Coconut source)
            _coconut_match_set_name_token = _coconut_sentinel  #201 (line in Coconut source)
            if TYPE_CHECKING:  #201 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #201 (line in Coconut source)
                token = _coconut_sentinel  #201 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #201 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #201 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_28  #201 (line in Coconut source)
                if not _coconut_match_kwargs:  #201 (line in Coconut source)
                    _coconut_match_check_6 = True  #201 (line in Coconut source)
            if _coconut_match_check_6:  #201 (line in Coconut source)
                if _coconut_match_set_name_token is not _coconut_sentinel:  #201 (line in Coconut source)
                    token = _coconut_match_set_name_token  #201 (line in Coconut source)
            if _coconut_match_check_6 and not (any((c in token for c in ".eE"))):  #201 (line in Coconut source)
                _coconut_match_check_6 = False  #201 (line in Coconut source)

            if _coconut_match_check_6:  #201 (line in Coconut source)

                    if TYPE_CHECKING:  #201 (line in Coconut source)
                        assert any((c in token for c in ".eE"))  #201 (line in Coconut source)
                    return float(token)  #201 (line in Coconut source)

        if not _coconut_match_check_6:  #202 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #202 (line in Coconut source)
            _coconut_match_set_name_token = _coconut_sentinel  #202 (line in Coconut source)
            if TYPE_CHECKING:  #202 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #202 (line in Coconut source)
                token = _coconut_sentinel  #202 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #202 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #202 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_29  #202 (line in Coconut source)
                if not _coconut_match_kwargs:  #202 (line in Coconut source)
                    _coconut_match_check_6 = True  #202 (line in Coconut source)
            if _coconut_match_check_6:  #202 (line in Coconut source)
                if _coconut_match_set_name_token is not _coconut_sentinel:  #202 (line in Coconut source)
                    token = _coconut_match_set_name_token  #202 (line in Coconut source)

            if _coconut_match_check_6:  #202 (line in Coconut source)

                    return int(token)  #202 (line in Coconut source)



        if _coconut_match_check_6 is False:  #198 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_number_token:', _coconut_match_args)  #198 (line in Coconut source)




if TYPE_CHECKING:  #205 (line in Coconut source)
    @_coconut_tco  #205 (line in Coconut source)
    def _read_items(close: str, states: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], str])], done: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]:  #205 (line in Coconut source)
        """
    Read the rest of comma-separated sequences up to close: states holds the
    partial parses (items so far, rest of the input), and done the complete
    ones. Tail-recursive, so long lists don't overflow the stack.
    """  #205 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #205 (line in Coconut source)
else:  #205 (line in Coconut source)
    @_coconut_tco  #205 (line in Coconut source)
    @_coconut_mark_as_match  #210 (line in Coconut source)
    def _read_items(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #205 (line in Coconut source)
        """
    Read the rest of comma-separated sequences up to close: states holds the
    partial parses (items so far, rest of the input), and done the complete
    ones. Tail-recursive, so long lists don't overflow the stack.
    """  #205 (line in Coconut source)
        def _coconut_mock_2(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #205 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #205 (line in Coconut source)
        while True:  #205 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #205 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #205 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #205 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #205 (line in Coconut source)
            if TYPE_CHECKING:  #205 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #205 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #205 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #205 (line in Coconut source)
            if not _coconut_match_check_7:  #212 (line in Coconut source)
                if TYPE_CHECKING or ((2 <= _coconut_match_args_len <= 3)) and ((_coconut.isinstance(_coconut_match_args[1], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[1]) == 0):  #212 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #212 (line in Coconut source)
                    _coconut_match_temp_30 = False  #212 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_sentinel  #212 (line in Coconut source)
                    if TYPE_CHECKING:  #212 (line in Coconut source)
                        done = _coconut_sentinel  #212 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #212 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_args[1]  #212 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #212 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_31, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_31) == 0):  #212 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)  #212 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_32  #212 (line in Coconut source)
                            if not _coconut_match_kwargs:  #212 (line in Coconut source)
                                _coconut_match_check_7 = True  #212 (line in Coconut source)
                    if _coconut_match_check_7:  #212 (line in Coconut source)
                        if _coconut_match_set_name_done is not _coconut_sentinel:  #212 (line in Coconut source)
                            done = _coconut_match_set_name_done  #212 (line in Coconut source)
                    if _coconut_match_check_7 and (_coconut_match_temp_30):  #212 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _read_items:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #212 (line in Coconut source)

                if _coconut_match_check_7:  #212 (line in Coconut source)

                        return done  #212 (line in Coconut source)

            if not _coconut_match_check_7:  #213 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #213 (line in Coconut source)
                _coconut_match_set_name_close = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_states = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_sentinel  #213 (line in Coconut source)
                if TYPE_CHECKING:  #213 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #213 (line in Coconut source)
                    close = _coconut_sentinel  #213 (line in Coconut source)
                    states = _coconut_sentinel  #213 (line in Coconut source)
                    done = _coconut_sentinel  #213 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("close" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("states" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #213 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("close")  #213 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("states")  #213 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #213 (line in Coconut source)
                    _coconut_match_set_name_close = _coconut_match_temp_33  #213 (line in Coconut source)
                    _coconut_match_set_name_states = _coconut_match_temp_34  #213 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_35  #213 (line in Coconut source)
                    if not _coconut_match_kwargs:  #213 (line in Coconut source)
                        _coconut_match_check_7 = True  #213 (line in Coconut source)
                if _coconut_match_check_7:  #213 (line in Coconut source)
                    if _coconut_match_set_name_close is not _coconut_sentinel:  #213 (line in Coconut source)
                        close = _coconut_match_set_name_close  #213 (line in Coconut source)
                    if _coconut_match_set_name_states is not _coconut_sentinel:  #213 (line in Coconut source)
                        states = _coconut_match_set_name_states  #213 (line in Coconut source)
                    if _coconut_match_set_name_done is not _coconut_sentinel:  #213 (line in Coconut source)
                        done = _coconut_match_set_name_done  #213 (line in Coconut source)

                if _coconut_match_check_7:  #213 (line in Coconut source)

                        try:  #213 (line in Coconut source)
                            _coconut_tre_check_0 = _read_items is _coconut_recursive_func_2  #213 (line in Coconut source)
                        except _coconut.NameError:  #213 (line in Coconut source)
                            _coconut_tre_check_0 = False  #213 (line in Coconut source)
                        if _coconut_tre_check_0:  #213 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2(close, [(acc + (x,), u) for acc, t in states for v in _after([",",], t) for x, u in readsPrec(0, v)], list(done) + [(list(acc), end) for acc, t in states for end in _after([close,], t)])  #213 (line in Coconut source)
                            continue  #213 (line in Coconut source)
                        else:  #213 (line in Coconut source)
                            return _coconut_tail_call_of(_read_items)(close, [(acc + (x,), u) for acc, t in states for v in _after([",",], t) for x, u in readsPrec(0, v)], list(done) + [(list(acc), end) for acc, t in states for end in _after([close,], t)])  #213 (line in Coconut source)




            if _coconut_match_check_7 is False:  #205 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _read_items:', _coconut_match_args)  #205 (line in Coconut source)
            return None  #205 (line in Coconut source)

    _coconut_recursive_func_2 = _read_items  #205 (line in Coconut source)



def _read_sequence(close: str, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]:  #220 (line in Coconut source)
    """Read a comma-separated sequence up to close (after the opening bracket)."""  #221 (line in Coconut source)
    return [([], end) for end in _after([close,], s)] or _read_items(close, [((x,), t) for x, t in readsPrec(0, s)], [])  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_sequence)  #220 (line in Coconut source)


if TYPE_CHECKING:  #225 (line in Coconut source)
    def _read_constructor_args(con: T.Any, acc: T.Tuple[T.Any, ...], s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #225 (line in Coconut source)
        """Read the rest of a constructor's arguments (after the ones in acc)."""  #225 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #225 (line in Coconut source)
else:  #225 (line in Coconut source)
    @_coconut_mark_as_match  #225 (line in Coconut source)
    def _read_constructor_args(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #225 (line in Coconut source)
        """Read the rest of a constructor's arguments (after the ones in acc)."""  #225 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #225 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #225 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #225 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #225 (line in Coconut source)
        if TYPE_CHECKING:  #225 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #225 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #225 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #225 (line in Coconut source)
        if not _coconut_match_check_8:  #228 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #228 (line in Coconut source)
            _coconut_match_set_name_con = _coconut_sentinel  #228 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_sentinel  #228 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #228 (line in Coconut source)
            if TYPE_CHECKING:  #228 (line in Coconut source)
                con = _coconut_sentinel  #228 (line in Coconut source)
                acc = _coconut_sentinel  #228 (line in Coconut source)
                s = _coconut_sentinel  #228 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #228 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #228 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #228 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #228 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_36  #228 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_37  #228 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_38  #228 (line in Coconut source)
                if not _coconut_match_kwargs:  #228 (line in Coconut source)
                    _coconut_match_check_8 = True  #228 (line in Coconut source)
            if _coconut_match_check_8:  #228 (line in Coconut source)
                if _coconut_match_set_name_con is not _coconut_sentinel:  #228 (line in Coconut source)
                    con = _coconut_match_set_name_con  #228 (line in Coconut source)
                if _coconut_match_set_name_acc is not _coconut_sentinel:  #228 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #228 (line in Coconut source)
                if _coconut_match_set_name_s is not _coconut_sentinel:  #228 (line in Coconut source)
                    s = _coconut_match_set_name_s  #228 (line in Coconut source)
            if _coconut_match_check_8 and not (len(acc) == len(con._fields)):  #228 (line in Coconut source)
                _coconut_match_check_8 = False  #228 (line in Coconut source)

            if _coconut_match_check_8:  #228 (line in Coconut source)

                    if TYPE_CHECKING:  #228 (line in Coconut source)
                        assert len(acc) == len(con._fields)  #228 (line in Coconut source)
                    return [(con(*acc), s),]  #228 (line in Coconut source)

        if not _coconut_match_check_8:  #229 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #229 (line in Coconut source)
            _coconut_match_set_name_con = _coconut_sentinel  #229 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_sentinel  #229 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #229 (line in Coconut source)
            if TYPE_CHECKING:  #229 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #229 (line in Coconut source)
                con = _coconut_sentinel  #229 (line in Coconut source)
                acc = _coconut_sentinel  #229 (line in Coconut source)
                s = _coconut_sentinel  #229 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #229 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #229 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #229 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #229 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_39  #229 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_40  #229 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_41  #229 (line in Coconut source)
                if not _coconut_match_kwargs:  #229 (line in Coconut source)
                    _coconut_match_check_8 = True  #229 (line in Coconut source)
            if _coconut_match_check_8:  #229 (line in Coconut source)
                if _coconut_match_set_name_con is not _coconut_sentinel:  #229 (line in Coconut source)
                    con = _coconut_match_set_name_con  #229 (line in Coconut source)
                if _coconut_match_set_name_acc is not _coconut_sentinel:  #229 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #229 (line in Coconut source)
                if _coconut_match_set_name_s is not _coconut_sentinel:  #229 (line in Coconut source)
                    s = _coconut_match_set_name_s  #229 (line in Coconut source)

            if _coconut_match_check_8:  #229 (line in Coconut source)

                    return [r for x, t in readsPrec(11, s) for r in _read_constructor_args(con, acc + (x,), t)]  #229 (line in Coconut source)



        if _coconut_match_check_8 is False:  #225 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_constructor_args:', _coconut_match_args)  #225 (line in Coconut source)




if TYPE_CHECKING:  #232 (line in Coconut source)
    def _read_record(con: T.Any, acc: T.Tuple[T.Any, ...], s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #232 (line in Coconut source)
        """Read the rest of the {field = value, ...} part of record syntax (after the fields in acc)."""  #232 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #232 (line in Coconut source)
else:  #232 (line in Coconut source)
    @_coconut_mark_as_match  #232 (line in Coconut source)
    def _read_record(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #232 (line in Coconut source)
        """Read the rest of the {field = value, ...} part of record syntax (after the fields in acc)."""  #232 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #232 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #232 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #232 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #232 (line in Coconut source)
        if TYPE_CHECKING:  #232 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #232 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #232 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #232 (line in Coconut source)
        if not _coconut_match_check_9:  #235 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #235 (line in Coconut source)
            _coconut_match_set_name_con = _coconut_sentinel  #235 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_sentinel  #235 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #235 (line in Coconut source)
            if TYPE_CHECKING:  #235 (line in Coconut source)
                con = _coconut_sentinel  #235 (line in Coconut source)
                acc = _coconut_sentinel  #235 (line in Coconut source)
                s = _coconut_sentinel  #235 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #235 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #235 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #235 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #235 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_42  #235 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_43  #235 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_44  #235 (line in Coconut source)
                if not _coconut_match_kwargs:  #235 (line in Coconut source)
                    _coconut_match_check_9 = True  #235 (line in Coconut source)
            if _coconut_match_check_9:  #235 (line in Coconut source)
                if _coconut_match_set_name_con is not _coconut_sentinel:  #235 (line in Coconut source)
                    con = _coconut_match_set_name_con  #235 (line in Coconut source)
                if _coconut_match_set_name_acc is not _coconut_sentinel:  #235 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #235 (line in Coconut source)
                if _coconut_match_set_name_s is not _coconut_sentinel:  #235 (line in Coconut source)
                    s = _coconut_match_set_name_s  #235 (line in Coconut source)
            if _coconut_match_check_9 and not (len(acc) == len(con._fields)):  #235 (line in Coconut source)
                _coconut_match_check_9 = False  #235 (line in Coconut source)

            if _coconut_match_check_9:  #235 (line in Coconut source)

                    if TYPE_CHECKING:  #235 (line in Coconut source)
                        assert len(acc) == len(con._fields)  #235 (line in Coconut source)
                    return [(con(*acc), t) for t in _after(["}",], s)]  #235 (line in Coconut source)

        if not _coconut_match_check_9:  #236 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #236 (line in Coconut source)
            _coconut_match_set_name_con = _coconut_sentinel  #236 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_sentinel  #236 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #236 (line in Coconut source)
            if TYPE_CHECKING:  #236 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #236 (line in Coconut source)
                con = _coconut_sentinel  #236 (line in Coconut source)
                acc = _coconut_sentinel  #236 (line in Coconut source)
                s = _coconut_sentinel  #236 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #236 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #236 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #236 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #236 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_45  #236 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_46  #236 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_47  #236 (line in Coconut source)
                if not _coconut_match_kwargs:  #236 (line in Coconut source)
                    _coconut_match_check_9 = True  #236 (line in Coconut source)
            if _coconut_match_check_9:  #236 (line in Coconut source)
                if _coconut_match_set_name_con is not _coconut_sentinel:  #236 (line in Coconut source)
                    con = _coconut_match_set_name_con  #236 (line in Coconut source)
                if _coconut_match_set_name_acc is not _coconut_sentinel:  #236 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #236 (line in Coconut source)
                if _coconut_match_set_name_s is not _coconut_sentinel:  #236 (line in Coconut source)
                    s = _coconut_match_set_name_s  #236 (line in Coconut source)

            if _coconut_match_check_9:  #236 (line in Coconut source)

                    return [r for t in _after(["," if acc else "{", con._fields[len(acc)], "="], s) for x, u in readsPrec(0, t) for r in _read_record(con, acc + (x,), u)]  #236 (line in Coconut source)



        if _coconut_match_check_9 is False:  #232 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_record:', _coconut_match_args)  #232 (line in Coconut source)




if TYPE_CHECKING:  #244 (line in Coconut source)
    @_coconut_tco  #244 (line in Coconut source)
    def _read_constructor(d: int, con: T.Any, rest: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #244 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #244 (line in Coconut source)
else:  #244 (line in Coconut source)
    @_coconut_tco  #244 (line in Coconut source)
    @_coconut_mark_as_match  #245 (line in Coconut source)
    def _read_constructor(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #244 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #244 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #244 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #244 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #244 (line in Coconut source)
        if TYPE_CHECKING:  #244 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #244 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #244 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #244 (line in Coconut source)
        if not _coconut_match_check_10:  #246 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #246 (line in Coconut source)
            _coconut_match_set_name_con = _coconut_sentinel  #246 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #246 (line in Coconut source)
            if TYPE_CHECKING:  #246 (line in Coconut source)
                con = _coconut_sentinel  #246 (line in Coconut source)
                rest = _coconut_sentinel  #246 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #246 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("con")  #246 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #246 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_48  #246 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_49  #246 (line in Coconut source)
                if not _coconut_match_kwargs:  #246 (line in Coconut source)
                    _coconut_match_check_10 = True  #246 (line in Coconut source)
            if _coconut_match_check_10:  #246 (line in Coconut source)
                if _coconut_match_set_name_con is not _coconut_sentinel:  #246 (line in Coconut source)
                    con = _coconut_match_set_name_con  #246 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #246 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #246 (line in Coconut source)
            if _coconut_match_check_10 and not (not con._fields):  #246 (line in Coconut source)
                _coconut_match_check_10 = False  #246 (line in Coconut source)

            if _coconut_match_check_10:  #246 (line in Coconut source)

                    if TYPE_CHECKING:  #246 (line in Coconut source)
                        assert not con._fields  #246 (line in Coconut source)
                    return [(con(), rest),]  #246 (line in Coconut source)

        if not _coconut_match_check_10:  #247 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #247 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #247 (line in Coconut source)
            _coconut_match_set_name_con = _coconut_sentinel  #247 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #247 (line in Coconut source)
            if TYPE_CHECKING:  #247 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #247 (line in Coconut source)
                d = _coconut_sentinel  #247 (line in Coconut source)
                con = _coconut_sentinel  #247 (line in Coconut source)
                rest = _coconut_sentinel  #247 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #247 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #247 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("con")  #247 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #247 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_50  #247 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_51  #247 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_52  #247 (line in Coconut source)
                if not _coconut_match_kwargs:  #247 (line in Coconut source)
                    _coconut_match_check_10 = True  #247 (line in Coconut source)
            if _coconut_match_check_10:  #247 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #247 (line in Coconut source)
                    d = _coconut_match_set_name_d  #247 (line in Coconut source)
                if _coconut_match_set_name_con is not _coconut_sentinel:  #247 (line in Coconut source)
                    con = _coconut_match_set_name_con  #247 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #247 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #247 (line in Coconut source)
            if _coconut_match_check_10 and not (getattr(con, "__record_syntax__", False) and d <= 11):  #247 (line in Coconut source)
                _coconut_match_check_10 = False  #247 (line in Coconut source)

            if _coconut_match_check_10:  #247 (line in Coconut source)

                    if TYPE_CHECKING:  #247 (line in Coconut source)
                        assert getattr(con, "__record_syntax__", False) and d <= 11  #247 (line in Coconut source)
                    return _coconut_tail_call_of(_read_record)(con, (), rest)  #247 (line in Coconut source)

        if not _coconut_match_check_10:  #248 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #248 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #248 (line in Coconut source)
            _coconut_match_set_name_con = _coconut_sentinel  #248 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #248 (line in Coconut source)
            if TYPE_CHECKING:  #248 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #248 (line in Coconut source)
                d = _coconut_sentinel  #248 (line in Coconut source)
                con = _coconut_sentinel  #248 (line in Coconut source)
                rest = _coconut_sentinel  #248 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #248 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #248 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("con")  #248 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #248 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_53  #248 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_54  #248 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_55  #248 (line in Coconut source)
                if not _coconut_match_kwargs:  #248 (line in Coconut source)
                    _coconut_match_check_10 = True  #248 (line in Coconut source)
            if _coconut_match_check_10:  #248 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #248 (line in Coconut source)
                    d = _coconut_match_set_name_d  #248 (line in Coconut source)
                if _coconut_match_set_name_con is not _coconut_sentinel:  #248 (line in Coconut source)
                    con = _coconut_match_set_name_con  #248 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #248 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #248 (line in Coconut source)
            if _coconut_match_check_10 and not (d <= 10):  #248 (line in Coconut source)
                _coconut_match_check_10 = False  #248 (line in Coconut source)

            if _coconut_match_check_10:  #248 (line in Coconut source)

                    if TYPE_CHECKING:  #248 (line in Coconut source)
                        assert d <= 10  #248 (line in Coconut source)
                    return _coconut_tail_call_of(_read_constructor_args)(con, (), rest)  #248 (line in Coconut source)

        if not _coconut_match_check_10:  #249 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #249 (line in Coconut source)
            if TYPE_CHECKING:  #249 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #249 (line in Coconut source)
            if _coconut_match_args_len == 3:  #249 (line in Coconut source)
                if not _coconut_match_kwargs:  #249 (line in Coconut source)
                    _coconut_match_check_10 = True  #249 (line in Coconut source)

            if _coconut_match_check_10:  #249 (line in Coconut source)

                    return []  #249 (line in Coconut source)



        if _coconut_match_check_10 is False:  #244 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_constructor:', _coconut_match_args)  #244 (line in Coconut source)




if TYPE_CHECKING:  #252 (line in Coconut source)
    @_coconut_tco  #252 (line in Coconut source)
    def _read_token(d: int, token: str, rest: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #252 (line in Coconut source)
        """Read the value that starts with token (with rest after it) at precedence d."""  #252 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #252 (line in Coconut source)
else:  #252 (line in Coconut source)
    @_coconut_tco  #252 (line in Coconut source)
    @_coconut_mark_as_match  #253 (line in Coconut source)
    def _read_token(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #252 (line in Coconut source)
        """Read the value that starts with token (with rest after it) at precedence d."""  #252 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #252 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #252 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #252 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #252 (line in Coconut source)
        if TYPE_CHECKING:  #252 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #252 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #252 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #252 (line in Coconut source)
        if not _coconut_match_check_11:  #255 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #255 (line in Coconut source)
            if _coconut_match_args_len == 3:  #255 (line in Coconut source)
                if _coconut_match_args[1] == "":  #255 (line in Coconut source)
                    if not _coconut_match_kwargs:  #255 (line in Coconut source)
                        _coconut_match_check_11 = True  #255 (line in Coconut source)

            if _coconut_match_check_11:  #255 (line in Coconut source)

                    return []  #255 (line in Coconut source)

        if not _coconut_match_check_11:  #256 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #256 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #256 (line in Coconut source)
            if TYPE_CHECKING:  #256 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #256 (line in Coconut source)
                rest = _coconut_sentinel  #256 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #256 (line in Coconut source)
                if _coconut_match_args[1] == "(":  #256 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #256 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_56  #256 (line in Coconut source)
                    if not _coconut_match_kwargs:  #256 (line in Coconut source)
                        _coconut_match_check_11 = True  #256 (line in Coconut source)
            if _coconut_match_check_11:  #256 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #256 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #256 (line in Coconut source)

            if _coconut_match_check_11:  #256 (line in Coconut source)

                    return [(items[0] if len(items) == 1 else tuple(items), t) for items, t in _read_sequence(")", rest)]  #256 (line in Coconut source)

        if not _coconut_match_check_11:  #259 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #259 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #259 (line in Coconut source)
            if TYPE_CHECKING:  #259 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #259 (line in Coconut source)
                rest = _coconut_sentinel  #259 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #259 (line in Coconut source)
                if _coconut_match_args[1] == "[":  #259 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #259 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_57  #259 (line in Coconut source)
                    if not _coconut_match_kwargs:  #259 (line in Coconut source)
                        _coconut_match_check_11 = True  #259 (line in Coconut source)
            if _coconut_match_check_11:  #259 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #259 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #259 (line in Coconut source)

            if _coconut_match_check_11:  #259 (line in Coconut source)

                    return _coconut_tail_call_of(_read_sequence)("]", rest)  #259 (line in Coconut source)

        if not _coconut_match_check_11:  #260 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #260 (line in Coconut source)
            _coconut_match_set_name_token = _coconut_sentinel  #260 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #260 (line in Coconut source)
            if TYPE_CHECKING:  #260 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #260 (line in Coconut source)
                token = _coconut_sentinel  #260 (line in Coconut source)
                rest = _coconut_sentinel  #260 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #260 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #260 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #260 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_58  #260 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_59  #260 (line in Coconut source)
                if not _coconut_match_kwargs:  #260 (line in Coconut source)
                    _coconut_match_check_11 = True  #260 (line in Coconut source)
            if _coconut_match_check_11:  #260 (line in Coconut source)
                if _coconut_match_set_name_token is not _coconut_sentinel:  #260 (line in Coconut source)
                    token = _coconut_match_set_name_token  #260 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #260 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #260 (line in Coconut source)
            if _coconut_match_check_11 and not (token[0].isdigit()):  #260 (line in Coconut source)
                _coconut_match_check_11 = False  #260 (line in Coconut source)

            if _coconut_match_check_11:  #260 (line in Coconut source)

                    if TYPE_CHECKING:  #260 (line in Coconut source)
                        assert token[0].isdigit()  #260 (line in Coconut source)
                    return [(_read_number_token(token), rest),]  #260 (line in Coconut source)

        if not _coconut_match_check_11:  #261 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #261 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #261 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #261 (line in Coconut source)
            if TYPE_CHECKING:  #261 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #261 (line in Coconut source)
                d = _coconut_sentinel  #261 (line in Coconut source)
                rest = _coconut_sentinel  #261 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("d" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #261 (line in Coconut source)
                if _coconut_match_args[1] == "-":  #261 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #261 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #261 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_60  #261 (line in Coconut source)
                    if not _coconut_match_kwargs:  #261 (line in Coconut source)
                        _coconut_match_check_11 = True  #261 (line in Coconut source)
            if _coconut_match_check_11:  #261 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #261 (line in Coconut source)
                    d = _coconut_match_set_name_d  #261 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #261 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #261 (line in Coconut source)
            if _coconut_match_check_11 and not (d <= 6):  #261 (line in Coconut source)
                _coconut_match_check_11 = False  #261 (line in Coconut source)

            if _coconut_match_check_11:  #261 (line in Coconut source)

                    if TYPE_CHECKING:  #261 (line in Coconut source)
                        assert d <= 6  #261 (line in Coconut source)
                    return [(-x, t) for x, t in _read_atom(7, rest) if (isinstance)(x, (int, float, _Fraction))]  #261 (line in Coconut source)

        if not _coconut_match_check_11:  #262 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #262 (line in Coconut source)
            _coconut_match_set_name_body = _coconut_sentinel  #262 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #262 (line in Coconut source)
            if TYPE_CHECKING:  #262 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #262 (line in Coconut source)
                body = _coconut_sentinel  #262 (line in Coconut source)
                rest = _coconut_sentinel  #262 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #262 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith('"')):  #262 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #262 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[1][1:]  #262 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_61  #262 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_62  #262 (line in Coconut source)
                    if not _coconut_match_kwargs:  #262 (line in Coconut source)
                        _coconut_match_check_11 = True  #262 (line in Coconut source)
            if _coconut_match_check_11:  #262 (line in Coconut source)
                if _coconut_match_set_name_body is not _coconut_sentinel:  #262 (line in Coconut source)
                    body = _coconut_match_set_name_body  #262 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #262 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #262 (line in Coconut source)

            if _coconut_match_check_11:  #262 (line in Coconut source)

                    return [(val, rest) for val, _ in _read_string_body((), body)]  #262 (line in Coconut source)

        if not _coconut_match_check_11:  #263 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #263 (line in Coconut source)
            _coconut_match_set_name_body = _coconut_sentinel  #263 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #263 (line in Coconut source)
            if TYPE_CHECKING:  #263 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #263 (line in Coconut source)
                body = _coconut_sentinel  #263 (line in Coconut source)
                rest = _coconut_sentinel  #263 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #263 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith("'")):  #263 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #263 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[1][1:]  #263 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_63  #263 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_64  #263 (line in Coconut source)
                    if not _coconut_match_kwargs:  #263 (line in Coconut source)
                        _coconut_match_check_11 = True  #263 (line in Coconut source)
            if _coconut_match_check_11:  #263 (line in Coconut source)
                if _coconut_match_set_name_body is not _coconut_sentinel:  #263 (line in Coconut source)
                    body = _coconut_match_set_name_body  #263 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #263 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #263 (line in Coconut source)

            if _coconut_match_check_11:  #263 (line in Coconut source)

                    return [(c, rest) for c, _ in readLitChar(body[:-1])]  #263 (line in Coconut source)

        if not _coconut_match_check_11:  #264 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #264 (line in Coconut source)
            _coconut_match_set_name_token = _coconut_sentinel  #264 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #264 (line in Coconut source)
            if TYPE_CHECKING:  #264 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #264 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_sentinel  #264 (line in Coconut source)
                token = _coconut_sentinel  #264 (line in Coconut source)
                rest = _coconut_sentinel  #264 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #264 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #264 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #264 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_65  #264 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_66  #264 (line in Coconut source)
                if not _coconut_match_kwargs:  #264 (line in Coconut source)
                    _coconut_match_check_11 = True  #264 (line in Coconut source)
            if _coconut_match_check_11:  #264 (line in Coconut source)
                _coconut_match_check_11 = False  #264 (line in Coconut source)
                if not _coconut_match_check_11:  #264 (line in Coconut source)
                    if _coconut_match_temp_65 == "True":  #264 (line in Coconut source)
                        _coconut_match_check_11 = True  #264 (line in Coconut source)

                if not _coconut_match_check_11:  #264 (line in Coconut source)
                    if _coconut_match_temp_65 == "False":  #264 (line in Coconut source)
                        _coconut_match_check_11 = True  #264 (line in Coconut source)


            if _coconut_match_check_11:  #264 (line in Coconut source)
                if _coconut_match_set_name_token is not _coconut_sentinel:  #264 (line in Coconut source)
                    token = _coconut_match_set_name_token  #264 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #264 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #264 (line in Coconut source)

            if _coconut_match_check_11:  #264 (line in Coconut source)

                    return [(token == "True", rest),]  #264 (line in Coconut source)

        if not _coconut_match_check_11:  #265 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #265 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #265 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #265 (line in Coconut source)
            if TYPE_CHECKING:  #265 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #265 (line in Coconut source)
                d = _coconut_sentinel  #265 (line in Coconut source)
                rest = _coconut_sentinel  #265 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("d" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #265 (line in Coconut source)
                if _coconut_match_args[1] == "fromList":  #265 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #265 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #265 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_67  #265 (line in Coconut source)
                    if not _coconut_match_kwargs:  #265 (line in Coconut source)
                        _coconut_match_check_11 = True  #265 (line in Coconut source)
            if _coconut_match_check_11:  #265 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #265 (line in Coconut source)
                    d = _coconut_match_set_name_d  #265 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #265 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #265 (line in Coconut source)
            if _coconut_match_check_11 and not (d <= 10):  #265 (line in Coconut source)
                _coconut_match_check_11 = False  #265 (line in Coconut source)

            if _coconut_match_check_11:  #265 (line in Coconut source)

                    if TYPE_CHECKING:  #265 (line in Coconut source)
                        assert d <= 10  #265 (line in Coconut source)
                    return [(dict(items) if all(((isinstance)(i, tuple) and len(i) == 2 for i in items)) else set(items), t) for items, t in readsPrec(11, rest) if (isinstance)(items, list)]  #265 (line in Coconut source)

        if not _coconut_match_check_11:  #270 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #270 (line in Coconut source)
            _coconut_match_set_name_token = _coconut_sentinel  #270 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #270 (line in Coconut source)
            if TYPE_CHECKING:  #270 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #270 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_sentinel  #270 (line in Coconut source)
                token = _coconut_sentinel  #270 (line in Coconut source)
                rest = _coconut_sentinel  #270 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #270 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #270 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #270 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_68  #270 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_69  #270 (line in Coconut source)
                if not _coconut_match_kwargs:  #270 (line in Coconut source)
                    _coconut_match_check_11 = True  #270 (line in Coconut source)
            if _coconut_match_check_11:  #270 (line in Coconut source)
                _coconut_match_check_11 = False  #270 (line in Coconut source)
                if not _coconut_match_check_11:  #270 (line in Coconut source)
                    if _coconut_match_temp_68 == "NaN":  #270 (line in Coconut source)
                        _coconut_match_check_11 = True  #270 (line in Coconut source)

                if not _coconut_match_check_11:  #270 (line in Coconut source)
                    if _coconut_match_temp_68 == "Infinity":  #270 (line in Coconut source)
                        _coconut_match_check_11 = True  #270 (line in Coconut source)


            if _coconut_match_check_11:  #270 (line in Coconut source)
                if _coconut_match_set_name_token is not _coconut_sentinel:  #270 (line in Coconut source)
                    token = _coconut_match_set_name_token  #270 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #270 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #270 (line in Coconut source)

            if _coconut_match_check_11:  #270 (line in Coconut source)

                    return [(float(token.lower().replace("infinity", "inf")), rest),]  #270 (line in Coconut source)

        if not _coconut_match_check_11:  #271 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #271 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #271 (line in Coconut source)
            _coconut_match_set_name_token = _coconut_sentinel  #271 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #271 (line in Coconut source)
            if TYPE_CHECKING:  #271 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #271 (line in Coconut source)
                d = _coconut_sentinel  #271 (line in Coconut source)
                token = _coconut_sentinel  #271 (line in Coconut source)
                rest = _coconut_sentinel  #271 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #271 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #271 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #271 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #271 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_70  #271 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_71  #271 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_72  #271 (line in Coconut source)
                if not _coconut_match_kwargs:  #271 (line in Coconut source)
                    _coconut_match_check_11 = True  #271 (line in Coconut source)
            if _coconut_match_check_11:  #271 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #271 (line in Coconut source)
                    d = _coconut_match_set_name_d  #271 (line in Coconut source)
                if _coconut_match_set_name_token is not _coconut_sentinel:  #271 (line in Coconut source)
                    token = _coconut_match_set_name_token  #271 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #271 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #271 (line in Coconut source)
            if _coconut_match_check_11 and not (token in readable_constructors):  #271 (line in Coconut source)
                _coconut_match_check_11 = False  #271 (line in Coconut source)

            if _coconut_match_check_11:  #271 (line in Coconut source)

                    if TYPE_CHECKING:  #271 (line in Coconut source)
                        assert token in readable_constructors  #271 (line in Coconut source)
                    return [r for con in readable_constructors[token] for r in _read_constructor(d, con, rest)]  #271 (line in Coconut source)

        if not _coconut_match_check_11:  #274 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #274 (line in Coconut source)
            if TYPE_CHECKING:  #274 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #274 (line in Coconut source)
            if _coconut_match_args_len == 3:  #274 (line in Coconut source)
                if not _coconut_match_kwargs:  #274 (line in Coconut source)
                    _coconut_match_check_11 = True  #274 (line in Coconut source)

            if _coconut_match_check_11:  #274 (line in Coconut source)

                    return []  #274 (line in Coconut source)



        if _coconut_match_check_11 is False:  #252 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_token:', _coconut_match_args)  #252 (line in Coconut source)




def _read_atom(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #277 (line in Coconut source)
    return [r for token, rest in lex(s) for r in _read_token(d, token, rest)]  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_atom)  #277 (line in Coconut source)


if TYPE_CHECKING:  #281 (line in Coconut source)
    @_coconut_tco  #281 (line in Coconut source)
    def _read_operators(d: int, x: T.Any, t: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #281 (line in Coconut source)
        """Read any operators (%, :+, and infix constructors) that follow x."""  #281 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #281 (line in Coconut source)
else:  #281 (line in Coconut source)
    @_coconut_tco  #281 (line in Coconut source)
    @_coconut_mark_as_match  #282 (line in Coconut source)
    def _read_operators(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #281 (line in Coconut source)
        """Read any operators (%, :+, and infix constructors) that follow x."""  #281 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #281 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #281 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #281 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #281 (line in Coconut source)
        if TYPE_CHECKING:  #281 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #281 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #281 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #281 (line in Coconut source)
        if not _coconut_match_check_12:  #284 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #284 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #284 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #284 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #284 (line in Coconut source)
            if TYPE_CHECKING:  #284 (line in Coconut source)
                d = _coconut_sentinel  #284 (line in Coconut source)
                x = _coconut_sentinel  #284 (line in Coconut source)
                t = _coconut_sentinel  #284 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #284 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #284 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #284 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #284 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_74, int):  #284 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_73  #284 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_74  #284 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_75  #284 (line in Coconut source)
                    if not _coconut_match_kwargs:  #284 (line in Coconut source)
                        _coconut_match_check_12 = True  #284 (line in Coconut source)
            if _coconut_match_check_12:  #284 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #284 (line in Coconut source)
                    d = _coconut_match_set_name_d  #284 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #284 (line in Coconut source)
                    x = _coconut_match_set_name_x  #284 (line in Coconut source)
                if _coconut_match_set_name_t is not _coconut_sentinel:  #284 (line in Coconut source)
                    t = _coconut_match_set_name_t  #284 (line in Coconut source)
            if _coconut_match_check_12 and not (d <= 7 and _after(["%",], t)):  #284 (line in Coconut source)
                _coconut_match_check_12 = False  #284 (line in Coconut source)

            if _coconut_match_check_12:  #284 (line in Coconut source)

                    if TYPE_CHECKING:  #284 (line in Coconut source)
                        assert d <= 7 and _after(["%",], t)  #284 (line in Coconut source)
                    return [(_Fraction(x, y), v) for u in _after(["%",], t) for y, v in _read_atom(8, u) if (isinstance)(y, int)]  #284 (line in Coconut source)

        if not _coconut_match_check_12:  #287 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #287 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #287 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #287 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #287 (line in Coconut source)
            if TYPE_CHECKING:  #287 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #287 (line in Coconut source)
                d = _coconut_sentinel  #287 (line in Coconut source)
                x = _coconut_sentinel  #287 (line in Coconut source)
                t = _coconut_sentinel  #287 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #287 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #287 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #287 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #287 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_77, (int, float)):  #287 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_76  #287 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_77  #287 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_78  #287 (line in Coconut source)
                    if not _coconut_match_kwargs:  #287 (line in Coconut source)
                        _coconut_match_check_12 = True  #287 (line in Coconut source)
            if _coconut_match_check_12:  #287 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #287 (line in Coconut source)
                    d = _coconut_match_set_name_d  #287 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #287 (line in Coconut source)
                    x = _coconut_match_set_name_x  #287 (line in Coconut source)
                if _coconut_match_set_name_t is not _coconut_sentinel:  #287 (line in Coconut source)
                    t = _coconut_match_set_name_t  #287 (line in Coconut source)
            if _coconut_match_check_12 and not (d <= 6 and _after([":+",], t)):  #287 (line in Coconut source)
                _coconut_match_check_12 = False  #287 (line in Coconut source)

            if _coconut_match_check_12:  #287 (line in Coconut source)

                    if TYPE_CHECKING:  #287 (line in Coconut source)
                        assert d <= 6 and _after([":+",], t)  #287 (line in Coconut source)
                    return [(complex(x, y), v) for u in _after([":+",], t) for y, v in readsPrec(7, u) if (isinstance)(y, (int, float))]  #287 (line in Coconut source)

        if not _coconut_match_check_12:  #290 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #290 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #290 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #290 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #290 (line in Coconut source)
            if TYPE_CHECKING:  #290 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #290 (line in Coconut source)
                d = _coconut_sentinel  #290 (line in Coconut source)
                x = _coconut_sentinel  #290 (line in Coconut source)
                t = _coconut_sentinel  #290 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #290 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #290 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #290 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #290 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_79  #290 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_80  #290 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_81  #290 (line in Coconut source)
                if not _coconut_match_kwargs:  #290 (line in Coconut source)
                    _coconut_match_check_12 = True  #290 (line in Coconut source)
            if _coconut_match_check_12:  #290 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #290 (line in Coconut source)
                    d = _coconut_match_set_name_d  #290 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #290 (line in Coconut source)
                    x = _coconut_match_set_name_x  #290 (line in Coconut source)
                if _coconut_match_set_name_t is not _coconut_sentinel:  #290 (line in Coconut source)
                    t = _coconut_match_set_name_t  #290 (line in Coconut source)

            if _coconut_match_check_12:  #290 (line in Coconut source)

                    return _coconut_tail_call_of((_coconut_complex_partial(next, {1: [(x, t),]}, 2, ())))(([(con(x, y), v) for u in after_op for y, v in readsPrec(prec + 1, u)] for op, (prec, con) in readable_infix_constructors.items() if d <= prec for after_op in (_after([op,], t),) if after_op))  #290 (line in Coconut source)



        if _coconut_match_check_12 is False:  #281 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_operators:', _coconut_match_args)  #281 (line in Coconut source)




def readsPrec(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #299 (line in Coconut source)
    """
    readsPrec :: Read a => Int -> ReadS a
    -- d is the operator precedence of the enclosing context (0-11)
    """  #303 (line in Coconut source)
    return ([r for x, t in _read_atom(d, s) for r in _read_operators(d, x, t)] or [(x, v) for t in _after(["(",], s) for x, u in readsPrec(0, t) for v in _after([")",], u)])  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readsPrec)  #299 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def reads(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #310 (line in Coconut source)
    """
    reads :: Read a => ReadS a
    """  #313 (line in Coconut source)
    return _coconut_tail_call_of(readsPrec)(0, s)  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reads)  #310 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #317 (line in Coconut source)

def readParen(mandatory: bool, g: ReadS[_coconut_typevar_A_1]) -> ReadS[_coconut_typevar_A_1]:  #317 (line in Coconut source)
    """
    readParen :: Bool -> ReadS a -> ReadS a
    -- readParen(True, g) reads what g reads inside of mandatory parentheses,
    --  and readParen(False, g) inside of optional ones
    """  #322 (line in Coconut source)

    def optional(r: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_1, str])]:  #324 (line in Coconut source)
        return list(g(r)) + list(mandatory_(r))  #325 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional, None, {"str": lambda: str, "_coconut": lambda: _coconut, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #324 (line in Coconut source)


    def mandatory_(r: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_1, str])]:  #327 (line in Coconut source)
        return [(x, v) for s in _after(["(",], r) for x, t in optional(s) for v in _after([")",], t)]  #328 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(mandatory_, None, {"str": lambda: str, "_coconut": lambda: _coconut, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #327 (line in Coconut source)


    return mandatory_ if mandatory else optional  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readParen)  #317 (line in Coconut source)


def readList(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]:  #333 (line in Coconut source)
    """
    readList :: Read a => ReadS [a]
    """  #336 (line in Coconut source)
    return [r for r in reads(s) if (isinstance)(r[0], list)]  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readList)  #333 (line in Coconut source)


if TYPE_CHECKING:  #340 (line in Coconut source)
    @_coconut_tco  #340 (line in Coconut source)
    def _convert(x: T.Any, typ: T.Any) -> T.Any:  #340 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #340 (line in Coconut source)
else:  #340 (line in Coconut source)
    @_coconut_tco  #340 (line in Coconut source)
    @_coconut_mark_as_match  #341 (line in Coconut source)
    def _convert(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #340 (line in Coconut source)

        def _coconut_mock_3(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #340 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #340 (line in Coconut source)
        while True:  #340 (line in Coconut source)
            _coconut_match_check_13 = False  # type: _coconut.bool  #340 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #340 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #340 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #340 (line in Coconut source)
            if TYPE_CHECKING:  #340 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #340 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #340 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #340 (line in Coconut source)
            if not _coconut_match_check_13:  #342 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #342 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #342 (line in Coconut source)
                if TYPE_CHECKING:  #342 (line in Coconut source)
                    x = _coconut_sentinel  #342 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #342 (line in Coconut source)
                    if _coconut_match_args[1] is None:  #342 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #342 (line in Coconut source)
                        if not _coconut_match_kwargs:  #342 (line in Coconut source)
                            _coconut_match_check_13 = True  #342 (line in Coconut source)
                if _coconut_match_check_13:  #342 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #342 (line in Coconut source)
                        x = _coconut_match_set_name_x  #342 (line in Coconut source)

                if _coconut_match_check_13:  #342 (line in Coconut source)

                        return x  #342 (line in Coconut source)

            if not _coconut_match_check_13:  #343 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #343 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #343 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_sentinel  #343 (line in Coconut source)
                if TYPE_CHECKING:  #343 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #343 (line in Coconut source)
                    x = _coconut_sentinel  #343 (line in Coconut source)
                    typ = _coconut_sentinel  #343 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("typ" in _coconut_match_kwargs)):  #343 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #343 (line in Coconut source)
                    _coconut_match_temp_83 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ")  #343 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_82  #343 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_83  #343 (line in Coconut source)
                    if not _coconut_match_kwargs:  #343 (line in Coconut source)
                        _coconut_match_check_13 = True  #343 (line in Coconut source)
                if _coconut_match_check_13:  #343 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #343 (line in Coconut source)
                        x = _coconut_match_set_name_x  #343 (line in Coconut source)
                    if _coconut_match_set_name_typ is not _coconut_sentinel:  #343 (line in Coconut source)
                        typ = _coconut_match_set_name_typ  #343 (line in Coconut source)
                if _coconut_match_check_13 and not (unalias(typ) is not typ):  #343 (line in Coconut source)
                    _coconut_match_check_13 = False  #343 (line in Coconut source)

                if _coconut_match_check_13:  #343 (line in Coconut source)

                        if TYPE_CHECKING:  #343 (line in Coconut source)
                            assert unalias(typ) is not typ  #343 (line in Coconut source)
                        try:  #343 (line in Coconut source)
                            _coconut_tre_check_0 = _convert is _coconut_recursive_func_3  #343 (line in Coconut source)
                        except _coconut.NameError:  #343 (line in Coconut source)
                            _coconut_tre_check_0 = False  #343 (line in Coconut source)
                        if _coconut_tre_check_0:  #343 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_3(x, unalias(typ))  #343 (line in Coconut source)
                            continue  #343 (line in Coconut source)
                        else:  #343 (line in Coconut source)
                            return _coconut_tail_call_of(_convert)(x, unalias(typ))  #343 (line in Coconut source)


            if not _coconut_match_check_13:  #344 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #344 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #344 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_sentinel  #344 (line in Coconut source)
                if TYPE_CHECKING:  #344 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #344 (line in Coconut source)
                    x = _coconut_sentinel  #344 (line in Coconut source)
                    typ = _coconut_sentinel  #344 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("typ" in _coconut_match_kwargs)):  #344 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #344 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ")  #344 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_84, int):  #344 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_84  #344 (line in Coconut source)
                        _coconut_match_set_name_typ = _coconut_match_temp_85  #344 (line in Coconut source)
                        if not _coconut_match_kwargs:  #344 (line in Coconut source)
                            _coconut_match_check_13 = True  #344 (line in Coconut source)
                if _coconut_match_check_13:  #344 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #344 (line in Coconut source)
                        x = _coconut_match_set_name_x  #344 (line in Coconut source)
                    if _coconut_match_set_name_typ is not _coconut_sentinel:  #344 (line in Coconut source)
                        typ = _coconut_match_set_name_typ  #344 (line in Coconut source)
                if _coconut_match_check_13 and not (not (isinstance)(x, bool) and (issubclass)(typ, float)):  #344 (line in Coconut source)
                    _coconut_match_check_13 = False  #344 (line in Coconut source)

                if _coconut_match_check_13:  #344 (line in Coconut source)

                        if TYPE_CHECKING:  #344 (line in Coconut source)
                            assert not (isinstance)(x, bool) and (issubclass)(typ, float)  #344 (line in Coconut source)
                        return float(x)  #344 (line in Coconut source)

            if not _coconut_match_check_13:  #345 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #345 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #345 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_sentinel  #345 (line in Coconut source)
                if TYPE_CHECKING:  #345 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #345 (line in Coconut source)
                    x = _coconut_sentinel  #345 (line in Coconut source)
                    typ = _coconut_sentinel  #345 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("typ" in _coconut_match_kwargs)):  #345 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #345 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ")  #345 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_86, (int, float)):  #345 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_86  #345 (line in Coconut source)
                        _coconut_match_set_name_typ = _coconut_match_temp_87  #345 (line in Coconut source)
                        if not _coconut_match_kwargs:  #345 (line in Coconut source)
                            _coconut_match_check_13 = True  #345 (line in Coconut source)
                if _coconut_match_check_13:  #345 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #345 (line in Coconut source)
                        x = _coconut_match_set_name_x  #345 (line in Coconut source)
                    if _coconut_match_set_name_typ is not _coconut_sentinel:  #345 (line in Coconut source)
                        typ = _coconut_match_set_name_typ  #345 (line in Coconut source)
                if _coconut_match_check_13 and not (not (isinstance)(x, bool) and (issubclass)(typ, complex)):  #345 (line in Coconut source)
                    _coconut_match_check_13 = False  #345 (line in Coconut source)

                if _coconut_match_check_13:  #345 (line in Coconut source)

                        if TYPE_CHECKING:  #345 (line in Coconut source)
                            assert not (isinstance)(x, bool) and (issubclass)(typ, complex)  #345 (line in Coconut source)
                        return _coconut_tail_call_of(complex)(x)  #345 (line in Coconut source)

            if not _coconut_match_check_13:  #346 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #346 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #346 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_sentinel  #346 (line in Coconut source)
                if TYPE_CHECKING:  #346 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #346 (line in Coconut source)
                    x = _coconut_sentinel  #346 (line in Coconut source)
                    typ = _coconut_sentinel  #346 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("typ" in _coconut_match_kwargs)):  #346 (line in Coconut source)
                    _coconut_match_temp_88 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #346 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ")  #346 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_88, int):  #346 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_88  #346 (line in Coconut source)
                        _coconut_match_set_name_typ = _coconut_match_temp_89  #346 (line in Coconut source)
                        if not _coconut_match_kwargs:  #346 (line in Coconut source)
                            _coconut_match_check_13 = True  #346 (line in Coconut source)
                if _coconut_match_check_13:  #346 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #346 (line in Coconut source)
                        x = _coconut_match_set_name_x  #346 (line in Coconut source)
                    if _coconut_match_set_name_typ is not _coconut_sentinel:  #346 (line in Coconut source)
                        typ = _coconut_match_set_name_typ  #346 (line in Coconut source)
                if _coconut_match_check_13 and not (not (isinstance)(x, bool) and (issubclass)(typ, _Fraction)):  #346 (line in Coconut source)
                    _coconut_match_check_13 = False  #346 (line in Coconut source)

                if _coconut_match_check_13:  #346 (line in Coconut source)

                        if TYPE_CHECKING:  #346 (line in Coconut source)
                            assert not (isinstance)(x, bool) and (issubclass)(typ, _Fraction)  #346 (line in Coconut source)
                        return _coconut_tail_call_of(_Fraction)(x)  #346 (line in Coconut source)

            if not _coconut_match_check_13:  #347 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #347 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #347 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_sentinel  #347 (line in Coconut source)
                if TYPE_CHECKING:  #347 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #347 (line in Coconut source)
                    x = _coconut_sentinel  #347 (line in Coconut source)
                    typ = _coconut_sentinel  #347 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("typ" in _coconut_match_kwargs)):  #347 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #347 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ")  #347 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_90, str):  #347 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_90  #347 (line in Coconut source)
                        _coconut_match_set_name_typ = _coconut_match_temp_91  #347 (line in Coconut source)
                        if not _coconut_match_kwargs:  #347 (line in Coconut source)
                            _coconut_match_check_13 = True  #347 (line in Coconut source)
                if _coconut_match_check_13:  #347 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #347 (line in Coconut source)
                        x = _coconut_match_set_name_x  #347 (line in Coconut source)
                    if _coconut_match_set_name_typ is not _coconut_sentinel:  #347 (line in Coconut source)
                        typ = _coconut_match_set_name_typ  #347 (line in Coconut source)
                if _coconut_match_check_13 and not ((issubclass)(typ, str)):  #347 (line in Coconut source)
                    _coconut_match_check_13 = False  #347 (line in Coconut source)

                if _coconut_match_check_13:  #347 (line in Coconut source)

                        if TYPE_CHECKING:  #347 (line in Coconut source)
                            assert (issubclass)(typ, str)  #347 (line in Coconut source)
                        return x  #347 (line in Coconut source)

            if not _coconut_match_check_13:  #348 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #348 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #348 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_sentinel  #348 (line in Coconut source)
                if TYPE_CHECKING:  #348 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #348 (line in Coconut source)
                    x = _coconut_sentinel  #348 (line in Coconut source)
                    typ = _coconut_sentinel  #348 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("typ" in _coconut_match_kwargs)):  #348 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #348 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ")  #348 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_92  #348 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_93  #348 (line in Coconut source)
                    if not _coconut_match_kwargs:  #348 (line in Coconut source)
                        _coconut_match_check_13 = True  #348 (line in Coconut source)
                if _coconut_match_check_13:  #348 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #348 (line in Coconut source)
                        x = _coconut_match_set_name_x  #348 (line in Coconut source)
                    if _coconut_match_set_name_typ is not _coconut_sentinel:  #348 (line in Coconut source)
                        typ = _coconut_match_set_name_typ  #348 (line in Coconut source)
                if _coconut_match_check_13 and not ((isinstance)(x, typ)):  #348 (line in Coconut source)
                    _coconut_match_check_13 = False  #348 (line in Coconut source)

                if _coconut_match_check_13:  #348 (line in Coconut source)

                        if TYPE_CHECKING:  #348 (line in Coconut source)
                            assert (isinstance)(x, typ)  #348 (line in Coconut source)
                        return x  #348 (line in Coconut source)

            if not _coconut_match_check_13:  #349 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #349 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #349 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_sentinel  #349 (line in Coconut source)
                if TYPE_CHECKING:  #349 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #349 (line in Coconut source)
                    x = _coconut_sentinel  #349 (line in Coconut source)
                    typ = _coconut_sentinel  #349 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("typ" in _coconut_match_kwargs)):  #349 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #349 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ")  #349 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_94  #349 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_95  #349 (line in Coconut source)
                    if not _coconut_match_kwargs:  #349 (line in Coconut source)
                        _coconut_match_check_13 = True  #349 (line in Coconut source)
                if _coconut_match_check_13:  #349 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #349 (line in Coconut source)
                        x = _coconut_match_set_name_x  #349 (line in Coconut source)
                    if _coconut_match_set_name_typ is not _coconut_sentinel:  #349 (line in Coconut source)
                        typ = _coconut_match_set_name_typ  #349 (line in Coconut source)

                if _coconut_match_check_13:  #349 (line in Coconut source)

                        raise ValueError("Prelude.read: no parse (expected " + typ.__name__ + " but got " + repr(x) + ")")  #350 (line in Coconut source)



            if _coconut_match_check_13 is False:  #340 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _convert:', _coconut_match_args)  #340 (line in Coconut source)
            return None  #340 (line in Coconut source)

    _coconut_recursive_func_3 = _convert  #340 (line in Coconut source)



@_coconut_tco  #353 (line in Coconut source)
def read(s: str, typ: T.Any=None) -> T.Any:  #353 (line in Coconut source)
    """
    read :: Read a => String -> a
    -- read(s) parses s as Haskell syntax (see Read); read(s, T) also
    --  checks that the result is a T, converting numbers if necessary
    --  (e.g. read("1", float) == 1.0)
    """  #359 (line in Coconut source)
    _coconut_case_match_to_0 = [x for x, t in reads(s) if lex(t) == [("", ""),]]  #360 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #361 (line in Coconut source)
    _coconut_match_temp_96 = False  #361 (line in Coconut source)
    _coconut_match_set_name_x = _coconut_sentinel  #361 (line in Coconut source)
    if TYPE_CHECKING:  #361 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #361 (line in Coconut source)
        x = _coconut_sentinel  #361 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #361 (line in Coconut source)
        _coconut_match_temp_96 = _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)  #361 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_case_match_to_0[0]  #361 (line in Coconut source)
        _coconut_case_match_check_0 = True  #361 (line in Coconut source)
    if _coconut_case_match_check_0:  #361 (line in Coconut source)
        if _coconut_match_set_name_x is not _coconut_sentinel:  #361 (line in Coconut source)
            x = _coconut_match_set_name_x  #361 (line in Coconut source)
    if _coconut_case_match_check_0 and (_coconut_match_temp_96):  #361 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [x]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #361 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #361 (line in Coconut source)
        return _coconut_tail_call_of(_convert)(x, typ)  #362 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #363 (line in Coconut source)
        _coconut_match_temp_97 = False  #363 (line in Coconut source)
        if TYPE_CHECKING:  #363 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #363 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #363 (line in Coconut source)
            _coconut_match_temp_97 = _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)  #363 (line in Coconut source)
            _coconut_case_match_check_0 = True  #363 (line in Coconut source)
        if _coconut_case_match_check_0 and (_coconut_match_temp_97):  #363 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #363 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #363 (line in Coconut source)
            raise ValueError("Prelude.read: no parse")  #364 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #365 (line in Coconut source)
        raise ValueError("Prelude.read: ambiguous parse")  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(read)  #353 (line in Coconut source)


__all__ = ["Read", "ReadS", "lexDigits", "readLitChar", "lexLitChar", "lex", "readsPrec", "reads", "readParen", "readList", "read"]  #369 (line in Coconut source)
