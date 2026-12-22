#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5d15657a

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../prelude-source/base/read.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The Read type class: parsing values from Haskell syntax.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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

from prelude.base.instances import defines  #8 (line in Coconut source)
from prelude.base.instances import method  #8 (line in Coconut source)
from prelude.util import readable_constructors  #9 (line in Coconut source)
from prelude.util import readable_infix_constructors  #9 (line in Coconut source)
from prelude.util import unalias  #9 (line in Coconut source)


class Read(T.Protocol):  #12 (line in Coconut source)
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
    """  #24 (line in Coconut source)


#: type ReadS a = String -> [(a, String)]
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #28 (line in Coconut source)
if TYPE_CHECKING:  #28 (line in Coconut source)
    ReadS: _coconut.typing.TypeAlias = '_coconut.typing.Callable[[str], _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_0, str])]]'  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    ReadS = _coconut_type_alias('ReadS', '_coconut.typing.Callable[[str], _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_0, str])]]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #28 (line in Coconut source)



# Lexing:

_single_chars = ",;()[]{}_`"  #33 (line in Coconut source)
_symbol_chars = "!@#$%&*+./<=>?\\^|:-~"  #34 (line in Coconut source)


def _is_id_char(c: str) -> bool:  #37 (line in Coconut source)
    return c.isalnum() or c in "_'"  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_id_char)  #37 (line in Coconut source)


def _span(pred: _coconut.typing.Callable[[str], bool], s: str) -> (_coconut.typing.Tuple[str, str]):  #41 (line in Coconut source)
    _coconut_where_n_0 = ((len)((tuple)((takewhile)(pred, s))))  #43 (line in Coconut source)


    return (s[:_coconut_where_n_0], s[_coconut_where_n_0:])  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_span)  #41 (line in Coconut source)


def lexDigits(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #51 (line in Coconut source)
    """
    import Numeric
    lexDigits :: ReadS String
    """  #55 (line in Coconut source)
    _coconut_where_ds_0, _coconut_where_rest_0 = _span(((lambda _coconut_obj: _coconut_obj.isdigit()) if TYPE_CHECKING else _coconut.operator.methodcaller("isdigit")), s)  #57 (line in Coconut source)


    return [(_coconut_where_ds_0, _coconut_where_rest_0),] if _coconut_where_ds_0 else []  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lexDigits)  #51 (line in Coconut source)


if TYPE_CHECKING:  #60 (line in Coconut source)
    def _lex_exp(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #60 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'})  #60 (line in Coconut source)
    def _lex_exp(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #60 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #60 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #60 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #60 (line in Coconut source)
        if TYPE_CHECKING:  #60 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #60 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #60 (line in Coconut source)
        if not _coconut_match_check_0:  #62 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #62 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #62 (line in Coconut source)
            if TYPE_CHECKING:  #62 (line in Coconut source)
                s = _coconut_sentinel  #62 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #62 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #62 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_0  #62 (line in Coconut source)
                if not _coconut_match_kwargs:  #62 (line in Coconut source)
                    _coconut_match_check_0 = True  #62 (line in Coconut source)
            if _coconut_match_check_0:  #62 (line in Coconut source)
                if _coconut_match_set_name_s is not _coconut_sentinel:  #62 (line in Coconut source)
                    s = _coconut_match_set_name_s  #62 (line in Coconut source)
            if _coconut_match_check_0 and not (s[:1] in ("e", "E")):  #62 (line in Coconut source)
                _coconut_match_check_0 = False  #62 (line in Coconut source)

            if _coconut_match_check_0:  #62 (line in Coconut source)

                    if TYPE_CHECKING:  #62 (line in Coconut source)
                        assert s[:1] in ("e", "E")  #62 (line in Coconut source)
                    signed = [(s[:2] + ds, u) for ds, u in lexDigits(s[2:])] if s[1:2] in ("+", "-") else []  #63 (line in Coconut source)
                    unsigned = [(s[0] + ds, u) for ds, u in lexDigits(s[1:])]  #64 (line in Coconut source)
                    return (signed + unsigned) or [("", s),]  #65 (line in Coconut source)

        if not _coconut_match_check_0:  #66 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #66 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #66 (line in Coconut source)
            if TYPE_CHECKING:  #66 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #66 (line in Coconut source)
                s = _coconut_sentinel  #66 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #66 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_1  #66 (line in Coconut source)
                if not _coconut_match_kwargs:  #66 (line in Coconut source)
                    _coconut_match_check_0 = True  #66 (line in Coconut source)
            if _coconut_match_check_0:  #66 (line in Coconut source)
                if _coconut_match_set_name_s is not _coconut_sentinel:  #66 (line in Coconut source)
                    s = _coconut_match_set_name_s  #66 (line in Coconut source)

            if _coconut_match_check_0:  #66 (line in Coconut source)

                    return [("", s),]  #66 (line in Coconut source)



        if _coconut_match_check_0 is False:  #60 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lex_exp:', _coconut_match_args)  #60 (line in Coconut source)




if TYPE_CHECKING:  #69 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    def _lex_frac_exp(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #69 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'})  #70 (line in Coconut source)
    def _lex_frac_exp(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #69 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #69 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #69 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #69 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #69 (line in Coconut source)
        if TYPE_CHECKING:  #69 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #69 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #69 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #69 (line in Coconut source)
        if not _coconut_match_check_1:  #71 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #71 (line in Coconut source)
            _coconut_match_set_name_frac = _coconut_sentinel  #71 (line in Coconut source)
            if TYPE_CHECKING:  #71 (line in Coconut source)
                frac = _coconut_sentinel  #71 (line in Coconut source)
            if _coconut_match_args_len == 1:  #71 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith(".")):  #71 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0][1:]  #71 (line in Coconut source)
                    _coconut_match_set_name_frac = _coconut_match_temp_2  #71 (line in Coconut source)
                    if not _coconut_match_kwargs:  #71 (line in Coconut source)
                        _coconut_match_check_1 = True  #71 (line in Coconut source)
            if _coconut_match_check_1:  #71 (line in Coconut source)
                if _coconut_match_set_name_frac is not _coconut_sentinel:  #71 (line in Coconut source)
                    frac = _coconut_match_set_name_frac  #71 (line in Coconut source)
            if _coconut_match_check_1 and not (frac[:1].isdigit()):  #71 (line in Coconut source)
                _coconut_match_check_1 = False  #71 (line in Coconut source)

            if _coconut_match_check_1:  #71 (line in Coconut source)

                    if TYPE_CHECKING:  #71 (line in Coconut source)
                        assert frac[:1].isdigit()  #71 (line in Coconut source)
                    return [("." + ds + e, u) for ds, t in lexDigits(frac) for e, u in _lex_exp(t)]  #71 (line in Coconut source)

        if not _coconut_match_check_1:  #72 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #72 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #72 (line in Coconut source)
            if TYPE_CHECKING:  #72 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #72 (line in Coconut source)
                s = _coconut_sentinel  #72 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #72 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_3  #72 (line in Coconut source)
                if not _coconut_match_kwargs:  #72 (line in Coconut source)
                    _coconut_match_check_1 = True  #72 (line in Coconut source)
            if _coconut_match_check_1:  #72 (line in Coconut source)
                if _coconut_match_set_name_s is not _coconut_sentinel:  #72 (line in Coconut source)
                    s = _coconut_match_set_name_s  #72 (line in Coconut source)

            if _coconut_match_check_1:  #72 (line in Coconut source)

                    return _coconut_tail_call_of(_lex_exp)(s)  #72 (line in Coconut source)



        if _coconut_match_check_1 is False:  #69 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lex_frac_exp:', _coconut_match_args)  #69 (line in Coconut source)




_ascii_names: T.Tuple[str, ...] = ("NUL", "SOH", "STX", "ETX", "EOT", "ENQ", "ACK", "BEL", "BS", "HT", "LF", "VT", "FF", "CR", "SO", "SI", "DLE", "DC1", "DC2", "DC3", "DC4", "NAK", "SYN", "ETB", "CAN", "EM", "SUB", "ESC", "FS", "GS", "RS", "US", "SP")  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)

#: the characters with ASCII control names (and SP and DEL)
_ascii_codes: T.Dict[str, str] = {**{name: chr(i) for i, name in enumerate(_ascii_names)}, "DEL": "\x7f"}  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)

#: longest first, so that SOH isn't read as SO followed by H
_ascii_by_length: T.List[str] = sorted(_ascii_codes, key=len, reverse=True)  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)

_simple_escapes: T.Dict[str, str] = {"a": "\a", "b": "\b", "f": "\f", "n": "\n", "r": "\r", "t": "\t", "v": "\v", "\\": "\\", '"': '"', "'": "'"}  #87 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #87 (line in Coconut source)


def _char_in_base(base: int, digits: str, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #101 (line in Coconut source)
    _coconut_where_ds_1, _coconut_where_rest_1 = _span(lambda c: c in digits, s)  #103 (line in Coconut source)


    return [(chr(int(_coconut_where_ds_1, base)), _coconut_where_rest_1),] if _coconut_where_ds_1 else []  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_char_in_base)  #101 (line in Coconut source)


if TYPE_CHECKING:  #106 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    def readLitChar(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #106 (line in Coconut source)
        """
    import Data.Char
    readLitChar :: ReadS Char
    -- reads one (possibly escaped) character, as it would appear in a
    --  Haskell character or string literal
    """  #106 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #106 (line in Coconut source)
else:  #106 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'})  #112 (line in Coconut source)
    def readLitChar(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #106 (line in Coconut source)
        """
    import Data.Char
    readLitChar :: ReadS Char
    -- reads one (possibly escaped) character, as it would appear in a
    --  Haskell character or string literal
    """  #106 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #106 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #106 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #106 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #106 (line in Coconut source)
        if TYPE_CHECKING:  #106 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #106 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #106 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #106 (line in Coconut source)
        if not _coconut_match_check_2:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #114 (line in Coconut source)
            if _coconut_match_args_len == 1:  #114 (line in Coconut source)
                if _coconut_match_args[0] == "":  #114 (line in Coconut source)
                    if not _coconut_match_kwargs:  #114 (line in Coconut source)
                        _coconut_match_check_2 = True  #114 (line in Coconut source)

            if _coconut_match_check_2:  #114 (line in Coconut source)

                    return []  #114 (line in Coconut source)

        if not _coconut_match_check_2:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #115 (line in Coconut source)
            _coconut_match_set_name_esc = _coconut_sentinel  #115 (line in Coconut source)
            if TYPE_CHECKING:  #115 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #115 (line in Coconut source)
                esc = _coconut_sentinel  #115 (line in Coconut source)
            if _coconut_match_args_len == 1:  #115 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("\\")):  #115 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0][1:]  #115 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_4  #115 (line in Coconut source)
                    if not _coconut_match_kwargs:  #115 (line in Coconut source)
                        _coconut_match_check_2 = True  #115 (line in Coconut source)
            if _coconut_match_check_2:  #115 (line in Coconut source)
                if _coconut_match_set_name_esc is not _coconut_sentinel:  #115 (line in Coconut source)
                    esc = _coconut_match_set_name_esc  #115 (line in Coconut source)
            if _coconut_match_check_2 and not (esc[:1] in _simple_escapes and esc[:1]):  #115 (line in Coconut source)
                _coconut_match_check_2 = False  #115 (line in Coconut source)

            if _coconut_match_check_2:  #115 (line in Coconut source)

                    if TYPE_CHECKING:  #115 (line in Coconut source)
                        assert esc[:1] in _simple_escapes and esc[:1]  #115 (line in Coconut source)
                    return [(_simple_escapes[esc[0]], esc[1:]),]  #115 (line in Coconut source)

        if not _coconut_match_check_2:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #116 (line in Coconut source)
            _coconut_match_set_name_esc = _coconut_sentinel  #116 (line in Coconut source)
            if TYPE_CHECKING:  #116 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #116 (line in Coconut source)
                esc = _coconut_sentinel  #116 (line in Coconut source)
            if _coconut_match_args_len == 1:  #116 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 2) and (_coconut_match_args[0].startswith("\\^")):  #116 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0][2:]  #116 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_5  #116 (line in Coconut source)
                    if not _coconut_match_kwargs:  #116 (line in Coconut source)
                        _coconut_match_check_2 = True  #116 (line in Coconut source)
            if _coconut_match_check_2:  #116 (line in Coconut source)
                if _coconut_match_set_name_esc is not _coconut_sentinel:  #116 (line in Coconut source)
                    esc = _coconut_match_set_name_esc  #116 (line in Coconut source)
            if _coconut_match_check_2 and not (esc[:1] and "@" <= esc[0] <= "_"):  #116 (line in Coconut source)
                _coconut_match_check_2 = False  #116 (line in Coconut source)

            if _coconut_match_check_2:  #116 (line in Coconut source)

                    if TYPE_CHECKING:  #116 (line in Coconut source)
                        assert esc[:1] and "@" <= esc[0] <= "_"  #116 (line in Coconut source)
                    return [(chr(ord(esc[0]) - 64), esc[1:]),]  #116 (line in Coconut source)

        if not _coconut_match_check_2:  #117 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #117 (line in Coconut source)
            _coconut_match_set_name_esc = _coconut_sentinel  #117 (line in Coconut source)
            if TYPE_CHECKING:  #117 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #117 (line in Coconut source)
                esc = _coconut_sentinel  #117 (line in Coconut source)
            if _coconut_match_args_len == 1:  #117 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("\\")):  #117 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0][1:]  #117 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_6  #117 (line in Coconut source)
                    if not _coconut_match_kwargs:  #117 (line in Coconut source)
                        _coconut_match_check_2 = True  #117 (line in Coconut source)
            if _coconut_match_check_2:  #117 (line in Coconut source)
                if _coconut_match_set_name_esc is not _coconut_sentinel:  #117 (line in Coconut source)
                    esc = _coconut_match_set_name_esc  #117 (line in Coconut source)
            if _coconut_match_check_2 and not (esc[:1].isdigit()):  #117 (line in Coconut source)
                _coconut_match_check_2 = False  #117 (line in Coconut source)

            if _coconut_match_check_2:  #117 (line in Coconut source)

                    if TYPE_CHECKING:  #117 (line in Coconut source)
                        assert esc[:1].isdigit()  #117 (line in Coconut source)
                    return _coconut_tail_call_of(_char_in_base)(10, "0123456789", esc)  #117 (line in Coconut source)

        if not _coconut_match_check_2:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #118 (line in Coconut source)
            _coconut_match_set_name_esc = _coconut_sentinel  #118 (line in Coconut source)
            if TYPE_CHECKING:  #118 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #118 (line in Coconut source)
                esc = _coconut_sentinel  #118 (line in Coconut source)
            if _coconut_match_args_len == 1:  #118 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 2) and (_coconut_match_args[0].startswith("\\x")):  #118 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0][2:]  #118 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_7  #118 (line in Coconut source)
                    if not _coconut_match_kwargs:  #118 (line in Coconut source)
                        _coconut_match_check_2 = True  #118 (line in Coconut source)
            if _coconut_match_check_2:  #118 (line in Coconut source)
                if _coconut_match_set_name_esc is not _coconut_sentinel:  #118 (line in Coconut source)
                    esc = _coconut_match_set_name_esc  #118 (line in Coconut source)

            if _coconut_match_check_2:  #118 (line in Coconut source)

                    return _coconut_tail_call_of(_char_in_base)(16, "0123456789abcdefABCDEF", esc)  #118 (line in Coconut source)

        if not _coconut_match_check_2:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #119 (line in Coconut source)
            _coconut_match_set_name_esc = _coconut_sentinel  #119 (line in Coconut source)
            if TYPE_CHECKING:  #119 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #119 (line in Coconut source)
                esc = _coconut_sentinel  #119 (line in Coconut source)
            if _coconut_match_args_len == 1:  #119 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 2) and (_coconut_match_args[0].startswith("\\o")):  #119 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0][2:]  #119 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_8  #119 (line in Coconut source)
                    if not _coconut_match_kwargs:  #119 (line in Coconut source)
                        _coconut_match_check_2 = True  #119 (line in Coconut source)
            if _coconut_match_check_2:  #119 (line in Coconut source)
                if _coconut_match_set_name_esc is not _coconut_sentinel:  #119 (line in Coconut source)
                    esc = _coconut_match_set_name_esc  #119 (line in Coconut source)

            if _coconut_match_check_2:  #119 (line in Coconut source)

                    return _coconut_tail_call_of(_char_in_base)(8, "01234567", esc)  #119 (line in Coconut source)

        if not _coconut_match_check_2:  #120 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #120 (line in Coconut source)
            _coconut_match_set_name_esc = _coconut_sentinel  #120 (line in Coconut source)
            if TYPE_CHECKING:  #120 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #120 (line in Coconut source)
                esc = _coconut_sentinel  #120 (line in Coconut source)
            if _coconut_match_args_len == 1:  #120 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("\\")):  #120 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0][1:]  #120 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_9  #120 (line in Coconut source)
                    if not _coconut_match_kwargs:  #120 (line in Coconut source)
                        _coconut_match_check_2 = True  #120 (line in Coconut source)
            if _coconut_match_check_2:  #120 (line in Coconut source)
                if _coconut_match_set_name_esc is not _coconut_sentinel:  #120 (line in Coconut source)
                    esc = _coconut_match_set_name_esc  #120 (line in Coconut source)

            if _coconut_match_check_2:  #120 (line in Coconut source)

                    return [(_ascii_codes[name], esc[len(name):]) for name in _ascii_by_length if esc.startswith(name)][:1]  #120 (line in Coconut source)

        if not _coconut_match_check_2:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #123 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #123 (line in Coconut source)
            if TYPE_CHECKING:  #123 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #123 (line in Coconut source)
                s = _coconut_sentinel  #123 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #123 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_10  #123 (line in Coconut source)
                if not _coconut_match_kwargs:  #123 (line in Coconut source)
                    _coconut_match_check_2 = True  #123 (line in Coconut source)
            if _coconut_match_check_2:  #123 (line in Coconut source)
                if _coconut_match_set_name_s is not _coconut_sentinel:  #123 (line in Coconut source)
                    s = _coconut_match_set_name_s  #123 (line in Coconut source)

            if _coconut_match_check_2:  #123 (line in Coconut source)

                    return [(s[0], s[1:]),]  #123 (line in Coconut source)



        if _coconut_match_check_2 is False:  #106 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def readLitChar:', _coconut_match_args)  #106 (line in Coconut source)




def lexLitChar(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #126 (line in Coconut source)
    """
    import Data.Char
    lexLitChar :: ReadS String
    -- like readLitChar, but returns the unprocessed text of the character
    """  #131 (line in Coconut source)
    return [(s[:len(s) - len(rest)], rest) for _, rest in readLitChar(s)]  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lexLitChar)  #126 (line in Coconut source)


if TYPE_CHECKING:  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    def _read_string_body(acc: T.Tuple[str, ...], rest: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #135 (line in Coconut source)
        """Read the rest of a string literal after its opening quote, after the characters in acc."""  #135 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #135 (line in Coconut source)
else:  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    @_coconut_match_params('0 acc, rest', {"acc": 'T.Tuple[str, ...]', "rest": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'})  #136 (line in Coconut source)
    def _read_string_body(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #135 (line in Coconut source)
        """Read the rest of a string literal after its opening quote, after the characters in acc."""  #135 (line in Coconut source)
        def _coconut_mock_0(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #135 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #135 (line in Coconut source)
        while True:  #135 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #135 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #135 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #135 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #135 (line in Coconut source)
            if TYPE_CHECKING:  #135 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #135 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #135 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #135 (line in Coconut source)
            if not _coconut_match_check_3:  #138 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #138 (line in Coconut source)
                if _coconut_match_args_len == 2:  #138 (line in Coconut source)
                    if _coconut_match_args[1] == "":  #138 (line in Coconut source)
                        if not _coconut_match_kwargs:  #138 (line in Coconut source)
                            _coconut_match_check_3 = True  #138 (line in Coconut source)

                if _coconut_match_check_3:  #138 (line in Coconut source)

                        return []  #138 (line in Coconut source)

            if not _coconut_match_check_3:  #139 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #139 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #139 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #139 (line in Coconut source)
                if TYPE_CHECKING:  #139 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #139 (line in Coconut source)
                    acc = _coconut_sentinel  #139 (line in Coconut source)
                    rest = _coconut_sentinel  #139 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #139 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith('"')):  #139 (line in Coconut source)
                        _coconut_match_set_name_acc = _coconut_match_args[0]  #139 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_args[1][1:]  #139 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_11  #139 (line in Coconut source)
                        if not _coconut_match_kwargs:  #139 (line in Coconut source)
                            _coconut_match_check_3 = True  #139 (line in Coconut source)
                if _coconut_match_check_3:  #139 (line in Coconut source)
                    if _coconut_match_set_name_acc is not _coconut_sentinel:  #139 (line in Coconut source)
                        acc = _coconut_match_set_name_acc  #139 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #139 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #139 (line in Coconut source)

                if _coconut_match_check_3:  #139 (line in Coconut source)

                        return [("".join(acc), rest),]  #139 (line in Coconut source)

            if not _coconut_match_check_3:  #140 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #140 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #140 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #140 (line in Coconut source)
                if TYPE_CHECKING:  #140 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #140 (line in Coconut source)
                    acc = _coconut_sentinel  #140 (line in Coconut source)
                    rest = _coconut_sentinel  #140 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #140 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 2) and (_coconut_match_args[1].startswith("\\&")):  #140 (line in Coconut source)
                        _coconut_match_set_name_acc = _coconut_match_args[0]  #140 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_args[1][2:]  #140 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_12  #140 (line in Coconut source)
                        if not _coconut_match_kwargs:  #140 (line in Coconut source)
                            _coconut_match_check_3 = True  #140 (line in Coconut source)
                if _coconut_match_check_3:  #140 (line in Coconut source)
                    if _coconut_match_set_name_acc is not _coconut_sentinel:  #140 (line in Coconut source)
                        acc = _coconut_match_set_name_acc  #140 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #140 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #140 (line in Coconut source)
# a string gap: backslash, whitespace, backslash
                if _coconut_match_check_3:  #140 (line in Coconut source)

                        try:  #140 (line in Coconut source)
                            _coconut_tre_check_0 = _read_string_body is _coconut_recursive_func_0  #140 (line in Coconut source)
                        except _coconut.NameError:  #140 (line in Coconut source)
                            _coconut_tre_check_0 = False  #140 (line in Coconut source)
                        if _coconut_tre_check_0:  #140 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(acc, rest)  #140 (line in Coconut source)
                            continue  #140 (line in Coconut source)
                        else:  #140 (line in Coconut source)
                            return _coconut_tail_call_of(_read_string_body)(acc, rest)  #140 (line in Coconut source)



            if not _coconut_match_check_3:  #142 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #142 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #142 (line in Coconut source)
                _coconut_match_set_name_gap = _coconut_sentinel  #142 (line in Coconut source)
                if TYPE_CHECKING:  #142 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #142 (line in Coconut source)
                    acc = _coconut_sentinel  #142 (line in Coconut source)
                    gap = _coconut_sentinel  #142 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #142 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith("\\")):  #142 (line in Coconut source)
                        _coconut_match_set_name_acc = _coconut_match_args[0]  #142 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_args[1][1:]  #142 (line in Coconut source)
                        _coconut_match_set_name_gap = _coconut_match_temp_13  #142 (line in Coconut source)
                        if not _coconut_match_kwargs:  #142 (line in Coconut source)
                            _coconut_match_check_3 = True  #142 (line in Coconut source)
                if _coconut_match_check_3:  #142 (line in Coconut source)
                    if _coconut_match_set_name_acc is not _coconut_sentinel:  #142 (line in Coconut source)
                        acc = _coconut_match_set_name_acc  #142 (line in Coconut source)
                    if _coconut_match_set_name_gap is not _coconut_sentinel:  #142 (line in Coconut source)
                        gap = _coconut_match_set_name_gap  #142 (line in Coconut source)
                if _coconut_match_check_3 and not (gap[:1].isspace()):  #142 (line in Coconut source)
                    _coconut_match_check_3 = False  #142 (line in Coconut source)

                if _coconut_match_check_3:  #142 (line in Coconut source)

                        if TYPE_CHECKING:  #142 (line in Coconut source)
                            assert gap[:1].isspace()  #142 (line in Coconut source)
                        gap_end = gap.find("\\")  #143 (line in Coconut source)
                        if gap_end >= 0:  #144 (line in Coconut source)
                            try:  #144 (line in Coconut source)
                                _coconut_tre_check_0 = _read_string_body is _coconut_recursive_func_0  #144 (line in Coconut source)
                            except _coconut.NameError:  #144 (line in Coconut source)
                                _coconut_tre_check_0 = False  #144 (line in Coconut source)
                            if _coconut_tre_check_0:  #144 (line in Coconut source)
                                (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(acc, gap[gap_end + 1:])  #144 (line in Coconut source)
                                continue  #144 (line in Coconut source)
                            else:  #144 (line in Coconut source)
                                return _coconut_tail_call_of(_read_string_body)(acc, gap[gap_end + 1:])  #144 (line in Coconut source)

                        return []  #144 (line in Coconut source)

            if not _coconut_match_check_3:  #145 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #145 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #145 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #145 (line in Coconut source)
                if TYPE_CHECKING:  #145 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #145 (line in Coconut source)
                    acc = _coconut_sentinel  #145 (line in Coconut source)
                    rest = _coconut_sentinel  #145 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #145 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("acc")  #145 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #145 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_match_temp_14  #145 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_15  #145 (line in Coconut source)
                    if not _coconut_match_kwargs:  #145 (line in Coconut source)
                        _coconut_match_check_3 = True  #145 (line in Coconut source)
                if _coconut_match_check_3:  #145 (line in Coconut source)
                    if _coconut_match_set_name_acc is not _coconut_sentinel:  #145 (line in Coconut source)
                        acc = _coconut_match_set_name_acc  #145 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #145 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #145 (line in Coconut source)
                if _coconut_match_check_3 and not (readLitChar(rest)):  #145 (line in Coconut source)
                    _coconut_match_check_3 = False  #145 (line in Coconut source)

                if _coconut_match_check_3:  #145 (line in Coconut source)

                        if TYPE_CHECKING:  #145 (line in Coconut source)
                            assert readLitChar(rest)  #145 (line in Coconut source)
                        [(c, after)] = readLitChar(rest)  #146 (line in Coconut source)
                        try:  #147 (line in Coconut source)
                            _coconut_tre_check_0 = _read_string_body is _coconut_recursive_func_0  #147 (line in Coconut source)
                        except _coconut.NameError:  #147 (line in Coconut source)
                            _coconut_tre_check_0 = False  #147 (line in Coconut source)
                        if _coconut_tre_check_0:  #147 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(acc + (c,), after)  #147 (line in Coconut source)
                            continue  #147 (line in Coconut source)
                        else:  #147 (line in Coconut source)
                            return _coconut_tail_call_of(_read_string_body)(acc + (c,), after)  #147 (line in Coconut source)


            if not _coconut_match_check_3:  #148 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #148 (line in Coconut source)
                if TYPE_CHECKING:  #148 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #148 (line in Coconut source)
                if _coconut_match_args_len == 2:  #148 (line in Coconut source)
                    if not _coconut_match_kwargs:  #148 (line in Coconut source)
                        _coconut_match_check_3 = True  #148 (line in Coconut source)

                if _coconut_match_check_3:  #148 (line in Coconut source)

                        return []  #148 (line in Coconut source)


#: the digits of each base that a number literal can be written in

            if _coconut_match_check_3 is False:  #135 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _read_string_body:', _coconut_match_args)  #135 (line in Coconut source)
            return None  #135 (line in Coconut source)

    _coconut_recursive_func_0 = _read_string_body  #135 (line in Coconut source)



_base_digits: T.Dict[str, str] = {"x": "0123456789abcdefABCDEF", "o": "01234567", "b": "01"}  #152 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #152 (line in Coconut source)


if TYPE_CHECKING:  #155 (line in Coconut source)
    @_coconut_tco  #155 (line in Coconut source)
    def lex(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #155 (line in Coconut source)
        """
    lex :: ReadS String
    -- lex reads a single Haskell token from the beginning of a string,
    --  skipping leading whitespace, as in the Haskell Report
    """  #155 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #155 (line in Coconut source)
else:  #155 (line in Coconut source)
    @_coconut_tco  #155 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'})  #160 (line in Coconut source)
    def lex(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #155 (line in Coconut source)
        """
    lex :: ReadS String
    -- lex reads a single Haskell token from the beginning of a string,
    --  skipping leading whitespace, as in the Haskell Report
    """  #155 (line in Coconut source)
        def _coconut_mock_1(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #155 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #155 (line in Coconut source)
        while True:  #155 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #155 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #155 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #155 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #155 (line in Coconut source)
            if TYPE_CHECKING:  #155 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #155 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #155 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #155 (line in Coconut source)
            if not _coconut_match_check_4:  #162 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #162 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #162 (line in Coconut source)
                if TYPE_CHECKING:  #162 (line in Coconut source)
                    s = _coconut_sentinel  #162 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #162 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_16  #162 (line in Coconut source)
                    if not _coconut_match_kwargs:  #162 (line in Coconut source)
                        _coconut_match_check_4 = True  #162 (line in Coconut source)
                if _coconut_match_check_4:  #162 (line in Coconut source)
                    if _coconut_match_set_name_s is not _coconut_sentinel:  #162 (line in Coconut source)
                        s = _coconut_match_set_name_s  #162 (line in Coconut source)
                if _coconut_match_check_4 and not (s[:1].isspace()):  #162 (line in Coconut source)
                    _coconut_match_check_4 = False  #162 (line in Coconut source)

                if _coconut_match_check_4:  #162 (line in Coconut source)

                        if TYPE_CHECKING:  #162 (line in Coconut source)
                            assert s[:1].isspace()  #162 (line in Coconut source)
                        try:  #162 (line in Coconut source)
                            _coconut_tre_check_0 = lex is _coconut_recursive_func_1  #162 (line in Coconut source)
                        except _coconut.NameError:  #162 (line in Coconut source)
                            _coconut_tre_check_0 = False  #162 (line in Coconut source)
                        if _coconut_tre_check_0:  #162 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(s.lstrip())  #162 (line in Coconut source)
                            continue  #162 (line in Coconut source)
                        else:  #162 (line in Coconut source)
                            return _coconut_tail_call_of(lex)(s.lstrip())  #162 (line in Coconut source)


            if not _coconut_match_check_4:  #163 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #163 (line in Coconut source)
                if TYPE_CHECKING:  #163 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #163 (line in Coconut source)
                if _coconut_match_args_len == 1:  #163 (line in Coconut source)
                    if _coconut_match_args[0] == "":  #163 (line in Coconut source)
                        if not _coconut_match_kwargs:  #163 (line in Coconut source)
                            _coconut_match_check_4 = True  #163 (line in Coconut source)

                if _coconut_match_check_4:  #163 (line in Coconut source)

                        return [("", ""),]  #163 (line in Coconut source)

            if not _coconut_match_check_4:  #164 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #164 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #164 (line in Coconut source)
                if TYPE_CHECKING:  #164 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #164 (line in Coconut source)
                    rest = _coconut_sentinel  #164 (line in Coconut source)
                if _coconut_match_args_len == 1:  #164 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("'")):  #164 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_args[0][1:]  #164 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_17  #164 (line in Coconut source)
                        if not _coconut_match_kwargs:  #164 (line in Coconut source)
                            _coconut_match_check_4 = True  #164 (line in Coconut source)
                if _coconut_match_check_4:  #164 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #164 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #164 (line in Coconut source)

                if _coconut_match_check_4:  #164 (line in Coconut source)

                        return [("'" + ch + "'", t[1:]) for ch, t in lexLitChar(rest) if ch != "'" and t[:1] == "'"]  #164 (line in Coconut source)

            if not _coconut_match_check_4:  #169 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #169 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #169 (line in Coconut source)
                if TYPE_CHECKING:  #169 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #169 (line in Coconut source)
                    rest = _coconut_sentinel  #169 (line in Coconut source)
                if _coconut_match_args_len == 1:  #169 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith('"')):  #169 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_args[0][1:]  #169 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_18  #169 (line in Coconut source)
                        if not _coconut_match_kwargs:  #169 (line in Coconut source)
                            _coconut_match_check_4 = True  #169 (line in Coconut source)
                if _coconut_match_check_4:  #169 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #169 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #169 (line in Coconut source)

                if _coconut_match_check_4:  #169 (line in Coconut source)

                        return [('"' + rest[:len(rest) - len(t)], t) for _, t in _read_string_body((), rest)]  #169 (line in Coconut source)

            if not _coconut_match_check_4:  #170 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #170 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #170 (line in Coconut source)
                if TYPE_CHECKING:  #170 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #170 (line in Coconut source)
                    s = _coconut_sentinel  #170 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #170 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_19  #170 (line in Coconut source)
                    if not _coconut_match_kwargs:  #170 (line in Coconut source)
                        _coconut_match_check_4 = True  #170 (line in Coconut source)
                if _coconut_match_check_4:  #170 (line in Coconut source)
                    if _coconut_match_set_name_s is not _coconut_sentinel:  #170 (line in Coconut source)
                        s = _coconut_match_set_name_s  #170 (line in Coconut source)
                if _coconut_match_check_4 and not (s[0] in _single_chars):  #170 (line in Coconut source)
                    _coconut_match_check_4 = False  #170 (line in Coconut source)

                if _coconut_match_check_4:  #170 (line in Coconut source)

                        if TYPE_CHECKING:  #170 (line in Coconut source)
                            assert s[0] in _single_chars  #170 (line in Coconut source)
                        return [(s[0], s[1:]),]  #170 (line in Coconut source)

            if not _coconut_match_check_4:  #171 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #171 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #171 (line in Coconut source)
                if TYPE_CHECKING:  #171 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #171 (line in Coconut source)
                    s = _coconut_sentinel  #171 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #171 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #171 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_20  #171 (line in Coconut source)
                    if not _coconut_match_kwargs:  #171 (line in Coconut source)
                        _coconut_match_check_4 = True  #171 (line in Coconut source)
                if _coconut_match_check_4:  #171 (line in Coconut source)
                    if _coconut_match_set_name_s is not _coconut_sentinel:  #171 (line in Coconut source)
                        s = _coconut_match_set_name_s  #171 (line in Coconut source)
                if _coconut_match_check_4 and not (s[0] in _symbol_chars):  #171 (line in Coconut source)
                    _coconut_match_check_4 = False  #171 (line in Coconut source)

                if _coconut_match_check_4:  #171 (line in Coconut source)

                        if TYPE_CHECKING:  #171 (line in Coconut source)
                            assert s[0] in _symbol_chars  #171 (line in Coconut source)
                        return [_span(lambda x: x in _symbol_chars, s),]  #171 (line in Coconut source)

            if not _coconut_match_check_4:  #172 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #172 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #172 (line in Coconut source)
                if TYPE_CHECKING:  #172 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #172 (line in Coconut source)
                    s = _coconut_sentinel  #172 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #172 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_21  #172 (line in Coconut source)
                    if not _coconut_match_kwargs:  #172 (line in Coconut source)
                        _coconut_match_check_4 = True  #172 (line in Coconut source)
                if _coconut_match_check_4:  #172 (line in Coconut source)
                    if _coconut_match_set_name_s is not _coconut_sentinel:  #172 (line in Coconut source)
                        s = _coconut_match_set_name_s  #172 (line in Coconut source)
                if _coconut_match_check_4 and not (s[0].isalpha()):  #172 (line in Coconut source)
                    _coconut_match_check_4 = False  #172 (line in Coconut source)

                if _coconut_match_check_4:  #172 (line in Coconut source)

                        if TYPE_CHECKING:  #172 (line in Coconut source)
                            assert s[0].isalpha()  #172 (line in Coconut source)
                        return [_span(_is_id_char, s),]  #172 (line in Coconut source)

            if not _coconut_match_check_4:  #173 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #173 (line in Coconut source)
                _coconut_match_set_name_based = _coconut_sentinel  #173 (line in Coconut source)
                if TYPE_CHECKING:  #173 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #173 (line in Coconut source)
                    based = _coconut_sentinel  #173 (line in Coconut source)
                if _coconut_match_args_len == 1:  #173 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("0")):  #173 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_args[0][1:]  #173 (line in Coconut source)
                        _coconut_match_set_name_based = _coconut_match_temp_22  #173 (line in Coconut source)
                        if not _coconut_match_kwargs:  #173 (line in Coconut source)
                            _coconut_match_check_4 = True  #173 (line in Coconut source)
                if _coconut_match_check_4:  #173 (line in Coconut source)
                    if _coconut_match_set_name_based is not _coconut_sentinel:  #173 (line in Coconut source)
                        based = _coconut_match_set_name_based  #173 (line in Coconut source)
                if _coconut_match_check_4 and not (based[:1].lower() in _base_digits and based[1:2] and based[1] in _base_digits[based[0].lower()]):  #173 (line in Coconut source)
                    _coconut_match_check_4 = False  #173 (line in Coconut source)

                if _coconut_match_check_4:  #173 (line in Coconut source)

                        if TYPE_CHECKING:  #173 (line in Coconut source)
                            assert based[:1].lower() in _base_digits and based[1:2] and based[1] in _base_digits[based[0].lower()]  #173 (line in Coconut source)
                        _coconut_where_ds_2, _coconut_where_rest_2 = _span(lambda x: x in _base_digits[based[0].lower()], based[1:])  #177 (line in Coconut source)
                        return [("0" + based[0] + _coconut_where_ds_2, _coconut_where_rest_2),]  #176 (line in Coconut source)


            if not _coconut_match_check_4:  #178 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #178 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #178 (line in Coconut source)
                if TYPE_CHECKING:  #178 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #178 (line in Coconut source)
                    s = _coconut_sentinel  #178 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #178 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #178 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_23  #178 (line in Coconut source)
                    if not _coconut_match_kwargs:  #178 (line in Coconut source)
                        _coconut_match_check_4 = True  #178 (line in Coconut source)
                if _coconut_match_check_4:  #178 (line in Coconut source)
                    if _coconut_match_set_name_s is not _coconut_sentinel:  #178 (line in Coconut source)
                        s = _coconut_match_set_name_s  #178 (line in Coconut source)
                if _coconut_match_check_4 and not (s[0].isdigit()):  #178 (line in Coconut source)
                    _coconut_match_check_4 = False  #178 (line in Coconut source)

                if _coconut_match_check_4:  #178 (line in Coconut source)

                        if TYPE_CHECKING:  #178 (line in Coconut source)
                            assert s[0].isdigit()  #178 (line in Coconut source)
                        _coconut_where_ds_3, _coconut_where_t_0 = _span(((lambda _coconut_obj: _coconut_obj.isdigit()) if TYPE_CHECKING else _coconut.operator.methodcaller("isdigit")), s)  #180 (line in Coconut source)
                        return [(_coconut_where_ds_3 + fe, u) for fe, u in _lex_frac_exp(_coconut_where_t_0)]  #179 (line in Coconut source)


            if not _coconut_match_check_4:  #181 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #181 (line in Coconut source)
                if TYPE_CHECKING:  #181 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #181 (line in Coconut source)
                if _coconut_match_args_len == 1:  #181 (line in Coconut source)
                    if not _coconut_match_kwargs:  #181 (line in Coconut source)
                        _coconut_match_check_4 = True  #181 (line in Coconut source)

                if _coconut_match_check_4:  #181 (line in Coconut source)

                        return []  #181 (line in Coconut source)


# Parsing:



            if _coconut_match_check_4 is False:  #155 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def lex:', _coconut_match_args)  #155 (line in Coconut source)
            return None  #155 (line in Coconut source)

    _coconut_recursive_func_1 = lex  #155 (line in Coconut source)



def _expect(token: str, s: str) -> _coconut.typing.Optional[str]:  #187 (line in Coconut source)
    """The rest of s after token, if token comes next."""  #188 (line in Coconut source)
    _coconut_match_to_0 = lex(s)  #189 (line in Coconut source)
    _coconut_match_check_5 = False  #189 (line in Coconut source)
    _coconut_match_temp_24 = False  #189 (line in Coconut source)
    _coconut_match_temp_25 = False  #189 (line in Coconut source)
    _coconut_match_set_name_rest = _coconut_sentinel  #189 (line in Coconut source)
    if TYPE_CHECKING:  #189 (line in Coconut source)
        rest = _coconut_sentinel  #189 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_match_to_0, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_to_0) == 1):  #189 (line in Coconut source)
        _coconut_match_temp_24 = _coconut.isinstance(_coconut_match_to_0, _coconut.str_like_types)  #189 (line in Coconut source)
        _coconut_match_temp_26 = _coconut_match_to_0[0]  #189 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_26, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_26) == 2) and (_coconut_match_temp_26[0] == token):  #189 (line in Coconut source)
            _coconut_match_temp_25 = _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)  #189 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_26[1]  #189 (line in Coconut source)
            _coconut_match_check_5 = True  #189 (line in Coconut source)
    if _coconut_match_check_5:  #189 (line in Coconut source)
        if _coconut_match_set_name_rest is not _coconut_sentinel:  #189 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #189 (line in Coconut source)
    if _coconut_match_check_5 and (_coconut_match_temp_24 or _coconut_match_temp_25):  #189 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match [(==token, rest)] in lex(s):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #189 (line in Coconut source)
    if _coconut_match_check_5:  #189 (line in Coconut source)
        return rest  #190 (line in Coconut source)
    return None  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expect)  #187 (line in Coconut source)


def _after(tokens: _coconut.typing.Iterable[str], s: str) -> _coconut.typing.Sequence[str]:  #194 (line in Coconut source)
    """The rest of s after tokens, if they come next (as a list of zero or one strs)."""  #195 (line in Coconut source)
    return reduce(lambda rests, token: [u for t in rests for u in (_expect(token, t),) if u is not None], tokens, [s,])  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after)  #194 (line in Coconut source)


if TYPE_CHECKING:  #199 (line in Coconut source)
    def _read_number_token(token: str) -> T.Any:  #199 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #199 (line in Coconut source)
else:  #199 (line in Coconut source)
    @_coconut_match_params('0 token', {"token": 'str', "return": 'T.Any'})  #199 (line in Coconut source)
    def _read_number_token(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #199 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #199 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #199 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #199 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #199 (line in Coconut source)
        if TYPE_CHECKING:  #199 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #199 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #199 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #199 (line in Coconut source)
        if not _coconut_match_check_6:  #201 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #201 (line in Coconut source)
            _coconut_match_set_name_token = _coconut_sentinel  #201 (line in Coconut source)
            if TYPE_CHECKING:  #201 (line in Coconut source)
                token = _coconut_sentinel  #201 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #201 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #201 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_27  #201 (line in Coconut source)
                if not _coconut_match_kwargs:  #201 (line in Coconut source)
                    _coconut_match_check_6 = True  #201 (line in Coconut source)
            if _coconut_match_check_6:  #201 (line in Coconut source)
                if _coconut_match_set_name_token is not _coconut_sentinel:  #201 (line in Coconut source)
                    token = _coconut_match_set_name_token  #201 (line in Coconut source)
            if _coconut_match_check_6 and not (token[:2].lower() in ("0x", "0o", "0b")):  #201 (line in Coconut source)
                _coconut_match_check_6 = False  #201 (line in Coconut source)

            if _coconut_match_check_6:  #201 (line in Coconut source)

                    if TYPE_CHECKING:  #201 (line in Coconut source)
                        assert token[:2].lower() in ("0x", "0o", "0b")  #201 (line in Coconut source)
                    return int(token, 0)  #201 (line in Coconut source)

        if not _coconut_match_check_6:  #202 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #202 (line in Coconut source)
            _coconut_match_set_name_token = _coconut_sentinel  #202 (line in Coconut source)
            if TYPE_CHECKING:  #202 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #202 (line in Coconut source)
                token = _coconut_sentinel  #202 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #202 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #202 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_28  #202 (line in Coconut source)
                if not _coconut_match_kwargs:  #202 (line in Coconut source)
                    _coconut_match_check_6 = True  #202 (line in Coconut source)
            if _coconut_match_check_6:  #202 (line in Coconut source)
                if _coconut_match_set_name_token is not _coconut_sentinel:  #202 (line in Coconut source)
                    token = _coconut_match_set_name_token  #202 (line in Coconut source)
            if _coconut_match_check_6 and not (any((c in token for c in ".eE"))):  #202 (line in Coconut source)
                _coconut_match_check_6 = False  #202 (line in Coconut source)

            if _coconut_match_check_6:  #202 (line in Coconut source)

                    if TYPE_CHECKING:  #202 (line in Coconut source)
                        assert any((c in token for c in ".eE"))  #202 (line in Coconut source)
                    return float(token)  #202 (line in Coconut source)

        if not _coconut_match_check_6:  #203 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #203 (line in Coconut source)
            _coconut_match_set_name_token = _coconut_sentinel  #203 (line in Coconut source)
            if TYPE_CHECKING:  #203 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #203 (line in Coconut source)
                token = _coconut_sentinel  #203 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #203 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #203 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_29  #203 (line in Coconut source)
                if not _coconut_match_kwargs:  #203 (line in Coconut source)
                    _coconut_match_check_6 = True  #203 (line in Coconut source)
            if _coconut_match_check_6:  #203 (line in Coconut source)
                if _coconut_match_set_name_token is not _coconut_sentinel:  #203 (line in Coconut source)
                    token = _coconut_match_set_name_token  #203 (line in Coconut source)

            if _coconut_match_check_6:  #203 (line in Coconut source)

                    return int(token)  #203 (line in Coconut source)



        if _coconut_match_check_6 is False:  #199 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_number_token:', _coconut_match_args)  #199 (line in Coconut source)




if TYPE_CHECKING:  #206 (line in Coconut source)
    @_coconut_tco  #206 (line in Coconut source)
    def _read_items(close: str, states: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], str])], done: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]:  #206 (line in Coconut source)
        """
    Read the rest of comma-separated sequences up to close: states holds the
    partial parses (items so far, rest of the input), and done the complete
    ones. Tail-recursive, so long lists don't overflow the stack.
    """  #206 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #206 (line in Coconut source)
else:  #206 (line in Coconut source)
    @_coconut_tco  #206 (line in Coconut source)
    @_coconut_match_params('0 close, states, done', {"close": 'str', "states": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], str])]', "done": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]'})  #211 (line in Coconut source)
    def _read_items(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #206 (line in Coconut source)
        """
    Read the rest of comma-separated sequences up to close: states holds the
    partial parses (items so far, rest of the input), and done the complete
    ones. Tail-recursive, so long lists don't overflow the stack.
    """  #206 (line in Coconut source)
        def _coconut_mock_2(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #206 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #206 (line in Coconut source)
        while True:  #206 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #206 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #206 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #206 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #206 (line in Coconut source)
            if TYPE_CHECKING:  #206 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #206 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #206 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #206 (line in Coconut source)
            if not _coconut_match_check_7:  #213 (line in Coconut source)
                if TYPE_CHECKING or ((2 <= _coconut_match_args_len <= 3)) and ((_coconut.isinstance(_coconut_match_args[1], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[1]) == 0):  #213 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #213 (line in Coconut source)
                    _coconut_match_temp_30 = False  #213 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_sentinel  #213 (line in Coconut source)
                    if TYPE_CHECKING:  #213 (line in Coconut source)
                        done = _coconut_sentinel  #213 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #213 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_args[1]  #213 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #213 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_31, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_31) == 0):  #213 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)  #213 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_32  #213 (line in Coconut source)
                            if not _coconut_match_kwargs:  #213 (line in Coconut source)
                                _coconut_match_check_7 = True  #213 (line in Coconut source)
                    if _coconut_match_check_7:  #213 (line in Coconut source)
                        if _coconut_match_set_name_done is not _coconut_sentinel:  #213 (line in Coconut source)
                            done = _coconut_match_set_name_done  #213 (line in Coconut source)
                    if _coconut_match_check_7 and (_coconut_match_temp_30):  #213 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _read_items:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #213 (line in Coconut source)

                if _coconut_match_check_7:  #213 (line in Coconut source)

                        return done  #213 (line in Coconut source)

            if not _coconut_match_check_7:  #214 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #214 (line in Coconut source)
                _coconut_match_set_name_close = _coconut_sentinel  #214 (line in Coconut source)
                _coconut_match_set_name_states = _coconut_sentinel  #214 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_sentinel  #214 (line in Coconut source)
                if TYPE_CHECKING:  #214 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #214 (line in Coconut source)
                    close = _coconut_sentinel  #214 (line in Coconut source)
                    states = _coconut_sentinel  #214 (line in Coconut source)
                    done = _coconut_sentinel  #214 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("close" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("states" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #214 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("close")  #214 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("states")  #214 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #214 (line in Coconut source)
                    _coconut_match_set_name_close = _coconut_match_temp_33  #214 (line in Coconut source)
                    _coconut_match_set_name_states = _coconut_match_temp_34  #214 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_35  #214 (line in Coconut source)
                    if not _coconut_match_kwargs:  #214 (line in Coconut source)
                        _coconut_match_check_7 = True  #214 (line in Coconut source)
                if _coconut_match_check_7:  #214 (line in Coconut source)
                    if _coconut_match_set_name_close is not _coconut_sentinel:  #214 (line in Coconut source)
                        close = _coconut_match_set_name_close  #214 (line in Coconut source)
                    if _coconut_match_set_name_states is not _coconut_sentinel:  #214 (line in Coconut source)
                        states = _coconut_match_set_name_states  #214 (line in Coconut source)
                    if _coconut_match_set_name_done is not _coconut_sentinel:  #214 (line in Coconut source)
                        done = _coconut_match_set_name_done  #214 (line in Coconut source)

                if _coconut_match_check_7:  #214 (line in Coconut source)

                        try:  #214 (line in Coconut source)
                            _coconut_tre_check_0 = _read_items is _coconut_recursive_func_2  #214 (line in Coconut source)
                        except _coconut.NameError:  #214 (line in Coconut source)
                            _coconut_tre_check_0 = False  #214 (line in Coconut source)
                        if _coconut_tre_check_0:  #214 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2(close, [(acc + (x,), u) for acc, t in states for v in _after([",",], t) for x, u in readsPrec(0, v)], list(done) + [(list(acc), end) for acc, t in states for end in _after([close,], t)])  #214 (line in Coconut source)
                            continue  #214 (line in Coconut source)
                        else:  #214 (line in Coconut source)
                            return _coconut_tail_call_of(_read_items)(close, [(acc + (x,), u) for acc, t in states for v in _after([",",], t) for x, u in readsPrec(0, v)], list(done) + [(list(acc), end) for acc, t in states for end in _after([close,], t)])  #214 (line in Coconut source)




            if _coconut_match_check_7 is False:  #206 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _read_items:', _coconut_match_args)  #206 (line in Coconut source)
            return None  #206 (line in Coconut source)

    _coconut_recursive_func_2 = _read_items  #206 (line in Coconut source)



def _read_sequence(close: str, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]:  #221 (line in Coconut source)
    """Read a comma-separated sequence up to close (after the opening bracket)."""  #222 (line in Coconut source)
    return [([], end) for end in _after([close,], s)] or _read_items(close, [((x,), t) for x, t in readsPrec(0, s)], [])  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_sequence)  #221 (line in Coconut source)


if TYPE_CHECKING:  #226 (line in Coconut source)
    def _read_constructor_args(con: T.Any, acc: T.Tuple[T.Any, ...], s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #226 (line in Coconut source)
        """Read the rest of a constructor's arguments (after the ones in acc)."""  #226 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #226 (line in Coconut source)
else:  #226 (line in Coconut source)
    @_coconut_match_params('0 con, acc, s', {"con": 'T.Any', "acc": 'T.Tuple[T.Any, ...]', "s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #226 (line in Coconut source)
    def _read_constructor_args(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #226 (line in Coconut source)
        """Read the rest of a constructor's arguments (after the ones in acc)."""  #226 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #226 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #226 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #226 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #226 (line in Coconut source)
        if TYPE_CHECKING:  #226 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #226 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #226 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #226 (line in Coconut source)
        if not _coconut_match_check_8:  #229 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #229 (line in Coconut source)
            _coconut_match_set_name_con = _coconut_sentinel  #229 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_sentinel  #229 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #229 (line in Coconut source)
            if TYPE_CHECKING:  #229 (line in Coconut source)
                con = _coconut_sentinel  #229 (line in Coconut source)
                acc = _coconut_sentinel  #229 (line in Coconut source)
                s = _coconut_sentinel  #229 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #229 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #229 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #229 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #229 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_36  #229 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_37  #229 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_38  #229 (line in Coconut source)
                if not _coconut_match_kwargs:  #229 (line in Coconut source)
                    _coconut_match_check_8 = True  #229 (line in Coconut source)
            if _coconut_match_check_8:  #229 (line in Coconut source)
                if _coconut_match_set_name_con is not _coconut_sentinel:  #229 (line in Coconut source)
                    con = _coconut_match_set_name_con  #229 (line in Coconut source)
                if _coconut_match_set_name_acc is not _coconut_sentinel:  #229 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #229 (line in Coconut source)
                if _coconut_match_set_name_s is not _coconut_sentinel:  #229 (line in Coconut source)
                    s = _coconut_match_set_name_s  #229 (line in Coconut source)
            if _coconut_match_check_8 and not (len(acc) == len(con._fields)):  #229 (line in Coconut source)
                _coconut_match_check_8 = False  #229 (line in Coconut source)

            if _coconut_match_check_8:  #229 (line in Coconut source)

                    if TYPE_CHECKING:  #229 (line in Coconut source)
                        assert len(acc) == len(con._fields)  #229 (line in Coconut source)
                    return [(con(*acc), s),]  #229 (line in Coconut source)

        if not _coconut_match_check_8:  #230 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #230 (line in Coconut source)
            _coconut_match_set_name_con = _coconut_sentinel  #230 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_sentinel  #230 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #230 (line in Coconut source)
            if TYPE_CHECKING:  #230 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #230 (line in Coconut source)
                con = _coconut_sentinel  #230 (line in Coconut source)
                acc = _coconut_sentinel  #230 (line in Coconut source)
                s = _coconut_sentinel  #230 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #230 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #230 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #230 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #230 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_39  #230 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_40  #230 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_41  #230 (line in Coconut source)
                if not _coconut_match_kwargs:  #230 (line in Coconut source)
                    _coconut_match_check_8 = True  #230 (line in Coconut source)
            if _coconut_match_check_8:  #230 (line in Coconut source)
                if _coconut_match_set_name_con is not _coconut_sentinel:  #230 (line in Coconut source)
                    con = _coconut_match_set_name_con  #230 (line in Coconut source)
                if _coconut_match_set_name_acc is not _coconut_sentinel:  #230 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #230 (line in Coconut source)
                if _coconut_match_set_name_s is not _coconut_sentinel:  #230 (line in Coconut source)
                    s = _coconut_match_set_name_s  #230 (line in Coconut source)

            if _coconut_match_check_8:  #230 (line in Coconut source)

                    return [r for x, t in readsPrec(11, s) for r in _read_constructor_args(con, acc + (x,), t)]  #230 (line in Coconut source)



        if _coconut_match_check_8 is False:  #226 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_constructor_args:', _coconut_match_args)  #226 (line in Coconut source)




if TYPE_CHECKING:  #233 (line in Coconut source)
    def _read_record(con: T.Any, acc: T.Tuple[T.Any, ...], s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #233 (line in Coconut source)
        """Read the rest of the {field = value, ...} part of record syntax (after the fields in acc)."""  #233 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #233 (line in Coconut source)
else:  #233 (line in Coconut source)
    @_coconut_match_params('0 con, acc, s', {"con": 'T.Any', "acc": 'T.Tuple[T.Any, ...]', "s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #233 (line in Coconut source)
    def _read_record(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #233 (line in Coconut source)
        """Read the rest of the {field = value, ...} part of record syntax (after the fields in acc)."""  #233 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #233 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #233 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #233 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #233 (line in Coconut source)
        if TYPE_CHECKING:  #233 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #233 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #233 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #233 (line in Coconut source)
        if not _coconut_match_check_9:  #236 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #236 (line in Coconut source)
            _coconut_match_set_name_con = _coconut_sentinel  #236 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_sentinel  #236 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #236 (line in Coconut source)
            if TYPE_CHECKING:  #236 (line in Coconut source)
                con = _coconut_sentinel  #236 (line in Coconut source)
                acc = _coconut_sentinel  #236 (line in Coconut source)
                s = _coconut_sentinel  #236 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #236 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #236 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #236 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #236 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_42  #236 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_43  #236 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_44  #236 (line in Coconut source)
                if not _coconut_match_kwargs:  #236 (line in Coconut source)
                    _coconut_match_check_9 = True  #236 (line in Coconut source)
            if _coconut_match_check_9:  #236 (line in Coconut source)
                if _coconut_match_set_name_con is not _coconut_sentinel:  #236 (line in Coconut source)
                    con = _coconut_match_set_name_con  #236 (line in Coconut source)
                if _coconut_match_set_name_acc is not _coconut_sentinel:  #236 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #236 (line in Coconut source)
                if _coconut_match_set_name_s is not _coconut_sentinel:  #236 (line in Coconut source)
                    s = _coconut_match_set_name_s  #236 (line in Coconut source)
            if _coconut_match_check_9 and not (len(acc) == len(con._fields)):  #236 (line in Coconut source)
                _coconut_match_check_9 = False  #236 (line in Coconut source)

            if _coconut_match_check_9:  #236 (line in Coconut source)

                    if TYPE_CHECKING:  #236 (line in Coconut source)
                        assert len(acc) == len(con._fields)  #236 (line in Coconut source)
                    return [(con(*acc), t) for t in _after(["}",], s)]  #236 (line in Coconut source)

        if not _coconut_match_check_9:  #237 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #237 (line in Coconut source)
            _coconut_match_set_name_con = _coconut_sentinel  #237 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_sentinel  #237 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #237 (line in Coconut source)
            if TYPE_CHECKING:  #237 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #237 (line in Coconut source)
                con = _coconut_sentinel  #237 (line in Coconut source)
                acc = _coconut_sentinel  #237 (line in Coconut source)
                s = _coconut_sentinel  #237 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #237 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #237 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #237 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #237 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_45  #237 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_46  #237 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_47  #237 (line in Coconut source)
                if not _coconut_match_kwargs:  #237 (line in Coconut source)
                    _coconut_match_check_9 = True  #237 (line in Coconut source)
            if _coconut_match_check_9:  #237 (line in Coconut source)
                if _coconut_match_set_name_con is not _coconut_sentinel:  #237 (line in Coconut source)
                    con = _coconut_match_set_name_con  #237 (line in Coconut source)
                if _coconut_match_set_name_acc is not _coconut_sentinel:  #237 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #237 (line in Coconut source)
                if _coconut_match_set_name_s is not _coconut_sentinel:  #237 (line in Coconut source)
                    s = _coconut_match_set_name_s  #237 (line in Coconut source)

            if _coconut_match_check_9:  #237 (line in Coconut source)

                    return [r for t in _after(["," if acc else "{", con._fields[len(acc)], "="], s) for x, u in readsPrec(0, t) for r in _read_record(con, acc + (x,), u)]  #237 (line in Coconut source)



        if _coconut_match_check_9 is False:  #233 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_record:', _coconut_match_args)  #233 (line in Coconut source)




if TYPE_CHECKING:  #245 (line in Coconut source)
    @_coconut_tco  #245 (line in Coconut source)
    def _read_constructor(d: int, con: T.Any, rest: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #245 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #245 (line in Coconut source)
else:  #245 (line in Coconut source)
    @_coconut_tco  #245 (line in Coconut source)
    @_coconut_match_params('0 d, con, rest', {"d": 'int', "con": 'T.Any', "rest": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #246 (line in Coconut source)
    def _read_constructor(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #245 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #245 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #245 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #245 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #245 (line in Coconut source)
        if TYPE_CHECKING:  #245 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #245 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #245 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #245 (line in Coconut source)
        if not _coconut_match_check_10:  #247 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #247 (line in Coconut source)
            _coconut_match_set_name_con = _coconut_sentinel  #247 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #247 (line in Coconut source)
            if TYPE_CHECKING:  #247 (line in Coconut source)
                con = _coconut_sentinel  #247 (line in Coconut source)
                rest = _coconut_sentinel  #247 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #247 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("con")  #247 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #247 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_48  #247 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_49  #247 (line in Coconut source)
                if not _coconut_match_kwargs:  #247 (line in Coconut source)
                    _coconut_match_check_10 = True  #247 (line in Coconut source)
            if _coconut_match_check_10:  #247 (line in Coconut source)
                if _coconut_match_set_name_con is not _coconut_sentinel:  #247 (line in Coconut source)
                    con = _coconut_match_set_name_con  #247 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #247 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #247 (line in Coconut source)
            if _coconut_match_check_10 and not (not con._fields):  #247 (line in Coconut source)
                _coconut_match_check_10 = False  #247 (line in Coconut source)

            if _coconut_match_check_10:  #247 (line in Coconut source)

                    if TYPE_CHECKING:  #247 (line in Coconut source)
                        assert not con._fields  #247 (line in Coconut source)
                    return [(con(), rest),]  #247 (line in Coconut source)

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
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #248 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("con")  #248 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #248 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_50  #248 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_51  #248 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_52  #248 (line in Coconut source)
                if not _coconut_match_kwargs:  #248 (line in Coconut source)
                    _coconut_match_check_10 = True  #248 (line in Coconut source)
            if _coconut_match_check_10:  #248 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #248 (line in Coconut source)
                    d = _coconut_match_set_name_d  #248 (line in Coconut source)
                if _coconut_match_set_name_con is not _coconut_sentinel:  #248 (line in Coconut source)
                    con = _coconut_match_set_name_con  #248 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #248 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #248 (line in Coconut source)
            if _coconut_match_check_10 and not (getattr(con, "__record_syntax__", False) and d <= 11):  #248 (line in Coconut source)
                _coconut_match_check_10 = False  #248 (line in Coconut source)

            if _coconut_match_check_10:  #248 (line in Coconut source)

                    if TYPE_CHECKING:  #248 (line in Coconut source)
                        assert getattr(con, "__record_syntax__", False) and d <= 11  #248 (line in Coconut source)
                    return _coconut_tail_call_of(_read_record)(con, (), rest)  #248 (line in Coconut source)

        if not _coconut_match_check_10:  #249 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #249 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #249 (line in Coconut source)
            _coconut_match_set_name_con = _coconut_sentinel  #249 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #249 (line in Coconut source)
            if TYPE_CHECKING:  #249 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #249 (line in Coconut source)
                d = _coconut_sentinel  #249 (line in Coconut source)
                con = _coconut_sentinel  #249 (line in Coconut source)
                rest = _coconut_sentinel  #249 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #249 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #249 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("con")  #249 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #249 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_53  #249 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_54  #249 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_55  #249 (line in Coconut source)
                if not _coconut_match_kwargs:  #249 (line in Coconut source)
                    _coconut_match_check_10 = True  #249 (line in Coconut source)
            if _coconut_match_check_10:  #249 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #249 (line in Coconut source)
                    d = _coconut_match_set_name_d  #249 (line in Coconut source)
                if _coconut_match_set_name_con is not _coconut_sentinel:  #249 (line in Coconut source)
                    con = _coconut_match_set_name_con  #249 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #249 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #249 (line in Coconut source)
            if _coconut_match_check_10 and not (d <= 10):  #249 (line in Coconut source)
                _coconut_match_check_10 = False  #249 (line in Coconut source)

            if _coconut_match_check_10:  #249 (line in Coconut source)

                    if TYPE_CHECKING:  #249 (line in Coconut source)
                        assert d <= 10  #249 (line in Coconut source)
                    return _coconut_tail_call_of(_read_constructor_args)(con, (), rest)  #249 (line in Coconut source)

        if not _coconut_match_check_10:  #250 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #250 (line in Coconut source)
            if TYPE_CHECKING:  #250 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #250 (line in Coconut source)
            if _coconut_match_args_len == 3:  #250 (line in Coconut source)
                if not _coconut_match_kwargs:  #250 (line in Coconut source)
                    _coconut_match_check_10 = True  #250 (line in Coconut source)

            if _coconut_match_check_10:  #250 (line in Coconut source)

                    return []  #250 (line in Coconut source)



        if _coconut_match_check_10 is False:  #245 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_constructor:', _coconut_match_args)  #245 (line in Coconut source)




if TYPE_CHECKING:  #253 (line in Coconut source)
    @_coconut_tco  #253 (line in Coconut source)
    def _read_token(d: int, token: str, rest: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #253 (line in Coconut source)
        """Read the value that starts with token (with rest after it) at precedence d."""  #253 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #253 (line in Coconut source)
else:  #253 (line in Coconut source)
    @_coconut_tco  #253 (line in Coconut source)
    @_coconut_match_params('0 d, token, rest', {"d": 'int', "token": 'str', "rest": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #254 (line in Coconut source)
    def _read_token(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #253 (line in Coconut source)
        """Read the value that starts with token (with rest after it) at precedence d."""  #253 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #253 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #253 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #253 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #253 (line in Coconut source)
        if TYPE_CHECKING:  #253 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #253 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #253 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #253 (line in Coconut source)
        if not _coconut_match_check_11:  #256 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #256 (line in Coconut source)
            if _coconut_match_args_len == 3:  #256 (line in Coconut source)
                if _coconut_match_args[1] == "":  #256 (line in Coconut source)
                    if not _coconut_match_kwargs:  #256 (line in Coconut source)
                        _coconut_match_check_11 = True  #256 (line in Coconut source)

            if _coconut_match_check_11:  #256 (line in Coconut source)

                    return []  #256 (line in Coconut source)

        if not _coconut_match_check_11:  #257 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #257 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #257 (line in Coconut source)
            if TYPE_CHECKING:  #257 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #257 (line in Coconut source)
                rest = _coconut_sentinel  #257 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #257 (line in Coconut source)
                if _coconut_match_args[1] == "(":  #257 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #257 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_56  #257 (line in Coconut source)
                    if not _coconut_match_kwargs:  #257 (line in Coconut source)
                        _coconut_match_check_11 = True  #257 (line in Coconut source)
            if _coconut_match_check_11:  #257 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #257 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #257 (line in Coconut source)

            if _coconut_match_check_11:  #257 (line in Coconut source)

                    return [(items[0] if len(items) == 1 else tuple(items), t) for items, t in _read_sequence(")", rest)]  #257 (line in Coconut source)

        if not _coconut_match_check_11:  #260 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #260 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #260 (line in Coconut source)
            if TYPE_CHECKING:  #260 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #260 (line in Coconut source)
                rest = _coconut_sentinel  #260 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #260 (line in Coconut source)
                if _coconut_match_args[1] == "[":  #260 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #260 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_57  #260 (line in Coconut source)
                    if not _coconut_match_kwargs:  #260 (line in Coconut source)
                        _coconut_match_check_11 = True  #260 (line in Coconut source)
            if _coconut_match_check_11:  #260 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #260 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #260 (line in Coconut source)

            if _coconut_match_check_11:  #260 (line in Coconut source)

                    return _coconut_tail_call_of(_read_sequence)("]", rest)  #260 (line in Coconut source)

        if not _coconut_match_check_11:  #261 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #261 (line in Coconut source)
            _coconut_match_set_name_token = _coconut_sentinel  #261 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #261 (line in Coconut source)
            if TYPE_CHECKING:  #261 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #261 (line in Coconut source)
                token = _coconut_sentinel  #261 (line in Coconut source)
                rest = _coconut_sentinel  #261 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #261 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #261 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #261 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_58  #261 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_59  #261 (line in Coconut source)
                if not _coconut_match_kwargs:  #261 (line in Coconut source)
                    _coconut_match_check_11 = True  #261 (line in Coconut source)
            if _coconut_match_check_11:  #261 (line in Coconut source)
                if _coconut_match_set_name_token is not _coconut_sentinel:  #261 (line in Coconut source)
                    token = _coconut_match_set_name_token  #261 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #261 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #261 (line in Coconut source)
            if _coconut_match_check_11 and not (token[0].isdigit()):  #261 (line in Coconut source)
                _coconut_match_check_11 = False  #261 (line in Coconut source)

            if _coconut_match_check_11:  #261 (line in Coconut source)

                    if TYPE_CHECKING:  #261 (line in Coconut source)
                        assert token[0].isdigit()  #261 (line in Coconut source)
                    return [(_read_number_token(token), rest),]  #261 (line in Coconut source)

        if not _coconut_match_check_11:  #262 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #262 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #262 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #262 (line in Coconut source)
            if TYPE_CHECKING:  #262 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #262 (line in Coconut source)
                d = _coconut_sentinel  #262 (line in Coconut source)
                rest = _coconut_sentinel  #262 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("d" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #262 (line in Coconut source)
                if _coconut_match_args[1] == "-":  #262 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #262 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #262 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_60  #262 (line in Coconut source)
                    if not _coconut_match_kwargs:  #262 (line in Coconut source)
                        _coconut_match_check_11 = True  #262 (line in Coconut source)
            if _coconut_match_check_11:  #262 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #262 (line in Coconut source)
                    d = _coconut_match_set_name_d  #262 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #262 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #262 (line in Coconut source)
            if _coconut_match_check_11 and not (d <= 6):  #262 (line in Coconut source)
                _coconut_match_check_11 = False  #262 (line in Coconut source)

            if _coconut_match_check_11:  #262 (line in Coconut source)

                    if TYPE_CHECKING:  #262 (line in Coconut source)
                        assert d <= 6  #262 (line in Coconut source)
                    return [(-x, t) for x, t in _read_atom(7, rest) if (isinstance)(x, (int, float, _Fraction))]  #262 (line in Coconut source)

        if not _coconut_match_check_11:  #263 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #263 (line in Coconut source)
            _coconut_match_set_name_body = _coconut_sentinel  #263 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #263 (line in Coconut source)
            if TYPE_CHECKING:  #263 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #263 (line in Coconut source)
                body = _coconut_sentinel  #263 (line in Coconut source)
                rest = _coconut_sentinel  #263 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #263 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith('"')):  #263 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #263 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[1][1:]  #263 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_61  #263 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_62  #263 (line in Coconut source)
                    if not _coconut_match_kwargs:  #263 (line in Coconut source)
                        _coconut_match_check_11 = True  #263 (line in Coconut source)
            if _coconut_match_check_11:  #263 (line in Coconut source)
                if _coconut_match_set_name_body is not _coconut_sentinel:  #263 (line in Coconut source)
                    body = _coconut_match_set_name_body  #263 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #263 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #263 (line in Coconut source)

            if _coconut_match_check_11:  #263 (line in Coconut source)

                    return [(val, rest) for val, _ in _read_string_body((), body)]  #263 (line in Coconut source)

        if not _coconut_match_check_11:  #264 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #264 (line in Coconut source)
            _coconut_match_set_name_body = _coconut_sentinel  #264 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #264 (line in Coconut source)
            if TYPE_CHECKING:  #264 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #264 (line in Coconut source)
                body = _coconut_sentinel  #264 (line in Coconut source)
                rest = _coconut_sentinel  #264 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #264 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith("'")):  #264 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #264 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[1][1:]  #264 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_63  #264 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_64  #264 (line in Coconut source)
                    if not _coconut_match_kwargs:  #264 (line in Coconut source)
                        _coconut_match_check_11 = True  #264 (line in Coconut source)
            if _coconut_match_check_11:  #264 (line in Coconut source)
                if _coconut_match_set_name_body is not _coconut_sentinel:  #264 (line in Coconut source)
                    body = _coconut_match_set_name_body  #264 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #264 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #264 (line in Coconut source)

            if _coconut_match_check_11:  #264 (line in Coconut source)

                    return [(c, rest) for c, _ in readLitChar(body[:-1])]  #264 (line in Coconut source)

        if not _coconut_match_check_11:  #265 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #265 (line in Coconut source)
            _coconut_match_set_name_token = _coconut_sentinel  #265 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #265 (line in Coconut source)
            if TYPE_CHECKING:  #265 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #265 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_sentinel  #265 (line in Coconut source)
                token = _coconut_sentinel  #265 (line in Coconut source)
                rest = _coconut_sentinel  #265 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #265 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #265 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #265 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_65  #265 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_66  #265 (line in Coconut source)
                if not _coconut_match_kwargs:  #265 (line in Coconut source)
                    _coconut_match_check_11 = True  #265 (line in Coconut source)
            if _coconut_match_check_11:  #265 (line in Coconut source)
                _coconut_match_check_11 = False  #265 (line in Coconut source)
                if not _coconut_match_check_11:  #265 (line in Coconut source)
                    if _coconut_match_temp_65 == "True":  #265 (line in Coconut source)
                        _coconut_match_check_11 = True  #265 (line in Coconut source)

                if not _coconut_match_check_11:  #265 (line in Coconut source)
                    if _coconut_match_temp_65 == "False":  #265 (line in Coconut source)
                        _coconut_match_check_11 = True  #265 (line in Coconut source)


            if _coconut_match_check_11:  #265 (line in Coconut source)
                if _coconut_match_set_name_token is not _coconut_sentinel:  #265 (line in Coconut source)
                    token = _coconut_match_set_name_token  #265 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #265 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #265 (line in Coconut source)

            if _coconut_match_check_11:  #265 (line in Coconut source)

                    return [(token == "True", rest),]  #265 (line in Coconut source)

        if not _coconut_match_check_11:  #266 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #266 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #266 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #266 (line in Coconut source)
            if TYPE_CHECKING:  #266 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #266 (line in Coconut source)
                d = _coconut_sentinel  #266 (line in Coconut source)
                rest = _coconut_sentinel  #266 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("d" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #266 (line in Coconut source)
                if _coconut_match_args[1] == "fromList":  #266 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #266 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #266 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_67  #266 (line in Coconut source)
                    if not _coconut_match_kwargs:  #266 (line in Coconut source)
                        _coconut_match_check_11 = True  #266 (line in Coconut source)
            if _coconut_match_check_11:  #266 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #266 (line in Coconut source)
                    d = _coconut_match_set_name_d  #266 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #266 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #266 (line in Coconut source)
            if _coconut_match_check_11 and not (d <= 10):  #266 (line in Coconut source)
                _coconut_match_check_11 = False  #266 (line in Coconut source)

            if _coconut_match_check_11:  #266 (line in Coconut source)

                    if TYPE_CHECKING:  #266 (line in Coconut source)
                        assert d <= 10  #266 (line in Coconut source)
                    return [(dict(items) if all(((isinstance)(i, tuple) and len(i) == 2 for i in items)) else set(items), t) for items, t in readsPrec(11, rest) if (isinstance)(items, list)]  #266 (line in Coconut source)

        if not _coconut_match_check_11:  #271 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #271 (line in Coconut source)
            _coconut_match_set_name_token = _coconut_sentinel  #271 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #271 (line in Coconut source)
            if TYPE_CHECKING:  #271 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #271 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_sentinel  #271 (line in Coconut source)
                token = _coconut_sentinel  #271 (line in Coconut source)
                rest = _coconut_sentinel  #271 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #271 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #271 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #271 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_68  #271 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_69  #271 (line in Coconut source)
                if not _coconut_match_kwargs:  #271 (line in Coconut source)
                    _coconut_match_check_11 = True  #271 (line in Coconut source)
            if _coconut_match_check_11:  #271 (line in Coconut source)
                _coconut_match_check_11 = False  #271 (line in Coconut source)
                if not _coconut_match_check_11:  #271 (line in Coconut source)
                    if _coconut_match_temp_68 == "NaN":  #271 (line in Coconut source)
                        _coconut_match_check_11 = True  #271 (line in Coconut source)

                if not _coconut_match_check_11:  #271 (line in Coconut source)
                    if _coconut_match_temp_68 == "Infinity":  #271 (line in Coconut source)
                        _coconut_match_check_11 = True  #271 (line in Coconut source)


            if _coconut_match_check_11:  #271 (line in Coconut source)
                if _coconut_match_set_name_token is not _coconut_sentinel:  #271 (line in Coconut source)
                    token = _coconut_match_set_name_token  #271 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #271 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #271 (line in Coconut source)

            if _coconut_match_check_11:  #271 (line in Coconut source)

                    return [(float(token.lower().replace("infinity", "inf")), rest),]  #271 (line in Coconut source)

        if not _coconut_match_check_11:  #272 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #272 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #272 (line in Coconut source)
            _coconut_match_set_name_token = _coconut_sentinel  #272 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #272 (line in Coconut source)
            if TYPE_CHECKING:  #272 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #272 (line in Coconut source)
                d = _coconut_sentinel  #272 (line in Coconut source)
                token = _coconut_sentinel  #272 (line in Coconut source)
                rest = _coconut_sentinel  #272 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #272 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #272 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #272 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #272 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_70  #272 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_71  #272 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_72  #272 (line in Coconut source)
                if not _coconut_match_kwargs:  #272 (line in Coconut source)
                    _coconut_match_check_11 = True  #272 (line in Coconut source)
            if _coconut_match_check_11:  #272 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #272 (line in Coconut source)
                    d = _coconut_match_set_name_d  #272 (line in Coconut source)
                if _coconut_match_set_name_token is not _coconut_sentinel:  #272 (line in Coconut source)
                    token = _coconut_match_set_name_token  #272 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #272 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #272 (line in Coconut source)
            if _coconut_match_check_11 and not (token in readable_constructors):  #272 (line in Coconut source)
                _coconut_match_check_11 = False  #272 (line in Coconut source)

            if _coconut_match_check_11:  #272 (line in Coconut source)

                    if TYPE_CHECKING:  #272 (line in Coconut source)
                        assert token in readable_constructors  #272 (line in Coconut source)
                    return [r for con in readable_constructors[token] for r in _read_constructor(d, con, rest)]  #272 (line in Coconut source)

        if not _coconut_match_check_11:  #275 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #275 (line in Coconut source)
            if TYPE_CHECKING:  #275 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #275 (line in Coconut source)
            if _coconut_match_args_len == 3:  #275 (line in Coconut source)
                if not _coconut_match_kwargs:  #275 (line in Coconut source)
                    _coconut_match_check_11 = True  #275 (line in Coconut source)

            if _coconut_match_check_11:  #275 (line in Coconut source)

                    return []  #275 (line in Coconut source)



        if _coconut_match_check_11 is False:  #253 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_token:', _coconut_match_args)  #253 (line in Coconut source)




def _read_atom(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #278 (line in Coconut source)
    return [r for token, rest in lex(s) for r in _read_token(d, token, rest)]  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_atom)  #278 (line in Coconut source)


if TYPE_CHECKING:  #282 (line in Coconut source)
    @_coconut_tco  #282 (line in Coconut source)
    def _read_operators(d: int, x: T.Any, t: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #282 (line in Coconut source)
        """Read any operators (%, :+, and infix constructors) that follow x."""  #282 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #282 (line in Coconut source)
else:  #282 (line in Coconut source)
    @_coconut_tco  #282 (line in Coconut source)
    @_coconut_match_params('0 d, x, t', {"d": 'int', "x": 'T.Any', "t": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #283 (line in Coconut source)
    def _read_operators(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #282 (line in Coconut source)
        """Read any operators (%, :+, and infix constructors) that follow x."""  #282 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #282 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #282 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #282 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #282 (line in Coconut source)
        if TYPE_CHECKING:  #282 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #282 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #282 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #282 (line in Coconut source)
        if not _coconut_match_check_12:  #285 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #285 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #285 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #285 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #285 (line in Coconut source)
            if TYPE_CHECKING:  #285 (line in Coconut source)
                d = _coconut_sentinel  #285 (line in Coconut source)
                x = _coconut_sentinel  #285 (line in Coconut source)
                t = _coconut_sentinel  #285 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #285 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #285 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #285 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #285 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_74, int):  #285 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_73  #285 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_74  #285 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_75  #285 (line in Coconut source)
                    if not _coconut_match_kwargs:  #285 (line in Coconut source)
                        _coconut_match_check_12 = True  #285 (line in Coconut source)
            if _coconut_match_check_12:  #285 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #285 (line in Coconut source)
                    d = _coconut_match_set_name_d  #285 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #285 (line in Coconut source)
                    x = _coconut_match_set_name_x  #285 (line in Coconut source)
                if _coconut_match_set_name_t is not _coconut_sentinel:  #285 (line in Coconut source)
                    t = _coconut_match_set_name_t  #285 (line in Coconut source)
            if _coconut_match_check_12 and not (d <= 7 and _after(["%",], t)):  #285 (line in Coconut source)
                _coconut_match_check_12 = False  #285 (line in Coconut source)

            if _coconut_match_check_12:  #285 (line in Coconut source)

                    if TYPE_CHECKING:  #285 (line in Coconut source)
                        assert d <= 7 and _after(["%",], t)  #285 (line in Coconut source)
                    return [(_Fraction(x, y), v) for u in _after(["%",], t) for y, v in _read_atom(8, u) if (isinstance)(y, int)]  #285 (line in Coconut source)

        if not _coconut_match_check_12:  #288 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #288 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #288 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #288 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #288 (line in Coconut source)
            if TYPE_CHECKING:  #288 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #288 (line in Coconut source)
                d = _coconut_sentinel  #288 (line in Coconut source)
                x = _coconut_sentinel  #288 (line in Coconut source)
                t = _coconut_sentinel  #288 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #288 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #288 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #288 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #288 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_77, (int, float)):  #288 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_76  #288 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_77  #288 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_78  #288 (line in Coconut source)
                    if not _coconut_match_kwargs:  #288 (line in Coconut source)
                        _coconut_match_check_12 = True  #288 (line in Coconut source)
            if _coconut_match_check_12:  #288 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #288 (line in Coconut source)
                    d = _coconut_match_set_name_d  #288 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #288 (line in Coconut source)
                    x = _coconut_match_set_name_x  #288 (line in Coconut source)
                if _coconut_match_set_name_t is not _coconut_sentinel:  #288 (line in Coconut source)
                    t = _coconut_match_set_name_t  #288 (line in Coconut source)
            if _coconut_match_check_12 and not (d <= 6 and _after([":+",], t)):  #288 (line in Coconut source)
                _coconut_match_check_12 = False  #288 (line in Coconut source)

            if _coconut_match_check_12:  #288 (line in Coconut source)

                    if TYPE_CHECKING:  #288 (line in Coconut source)
                        assert d <= 6 and _after([":+",], t)  #288 (line in Coconut source)
                    return [(complex(x, y), v) for u in _after([":+",], t) for y, v in readsPrec(7, u) if (isinstance)(y, (int, float))]  #288 (line in Coconut source)

        if not _coconut_match_check_12:  #291 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #291 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #291 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #291 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #291 (line in Coconut source)
            if TYPE_CHECKING:  #291 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #291 (line in Coconut source)
                d = _coconut_sentinel  #291 (line in Coconut source)
                x = _coconut_sentinel  #291 (line in Coconut source)
                t = _coconut_sentinel  #291 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #291 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #291 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #291 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #291 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_79  #291 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_80  #291 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_81  #291 (line in Coconut source)
                if not _coconut_match_kwargs:  #291 (line in Coconut source)
                    _coconut_match_check_12 = True  #291 (line in Coconut source)
            if _coconut_match_check_12:  #291 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #291 (line in Coconut source)
                    d = _coconut_match_set_name_d  #291 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #291 (line in Coconut source)
                    x = _coconut_match_set_name_x  #291 (line in Coconut source)
                if _coconut_match_set_name_t is not _coconut_sentinel:  #291 (line in Coconut source)
                    t = _coconut_match_set_name_t  #291 (line in Coconut source)

            if _coconut_match_check_12:  #291 (line in Coconut source)

                    return _coconut_tail_call_of((_coconut_complex_partial(next, {1: [(x, t),]}, 2, ())))(([(con(x, y), v) for u in after_op for y, v in readsPrec(prec + 1, u)] for op, (prec, con) in readable_infix_constructors.items() if d <= prec for after_op in (_after([op,], t),) if after_op))  #291 (line in Coconut source)



        if _coconut_match_check_12 is False:  #282 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_operators:', _coconut_match_args)  #282 (line in Coconut source)




def readsPrec(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #300 (line in Coconut source)
    """
    readsPrec :: Read a => Int -> ReadS a
    -- d is the operator precedence of the enclosing context (0-11)
    """  #304 (line in Coconut source)
    return ([r for x, t in _read_atom(d, s) for r in _read_operators(d, x, t)] or [(x, v) for t in _after(["(",], s) for x, u in readsPrec(0, t) for v in _after([")",], u)])  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readsPrec)  #300 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def reads(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #311 (line in Coconut source)
    """
    reads :: Read a => ReadS a
    """  #314 (line in Coconut source)
    return _coconut_tail_call_of(readsPrec)(0, s)  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reads)  #311 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #318 (line in Coconut source)

def readParen(mandatory: bool, g: ReadS[_coconut_typevar_A_1]) -> ReadS[_coconut_typevar_A_1]:  #318 (line in Coconut source)
    """
    readParen :: Bool -> ReadS a -> ReadS a
    -- readParen(True, g) reads what g reads inside of mandatory parentheses,
    --  and readParen(False, g) inside of optional ones
    """  #323 (line in Coconut source)

    def optional(r: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_1, str])]:  #325 (line in Coconut source)
        return list(g(r)) + list(mandatory_(r))  #326 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional, None, {"str": lambda: str, "_coconut": lambda: _coconut, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #325 (line in Coconut source)


    def mandatory_(r: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_1, str])]:  #328 (line in Coconut source)
        return [(x, v) for s in _after(["(",], r) for x, t in optional(s) for v in _after([")",], t)]  #329 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(mandatory_, None, {"str": lambda: str, "_coconut": lambda: _coconut, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #328 (line in Coconut source)


    return mandatory_ if mandatory else optional  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readParen)  #318 (line in Coconut source)


def readList(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]:  #334 (line in Coconut source)
    """
    readList :: Read a => ReadS [a]
    """  #337 (line in Coconut source)
    return [r for r in reads(s) if (isinstance)(r[0], list)]  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readList)  #334 (line in Coconut source)


if TYPE_CHECKING:  #341 (line in Coconut source)
    @_coconut_tco  #341 (line in Coconut source)
    def _convert(x: T.Any, typ: T.Any) -> T.Any:  #341 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #341 (line in Coconut source)
else:  #341 (line in Coconut source)
    @_coconut_tco  #341 (line in Coconut source)
    @_coconut_match_params('0 x, typ', {"x": 'T.Any', "typ": 'T.Any', "return": 'T.Any'})  #342 (line in Coconut source)
    def _convert(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #341 (line in Coconut source)

        def _coconut_mock_3(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #341 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #341 (line in Coconut source)
        while True:  #341 (line in Coconut source)
            _coconut_match_check_13 = False  # type: _coconut.bool  #341 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #341 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #341 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #341 (line in Coconut source)
            if TYPE_CHECKING:  #341 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #341 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #341 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #341 (line in Coconut source)
            if not _coconut_match_check_13:  #343 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #343 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #343 (line in Coconut source)
                if TYPE_CHECKING:  #343 (line in Coconut source)
                    x = _coconut_sentinel  #343 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #343 (line in Coconut source)
                    if _coconut_match_args[1] is None:  #343 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #343 (line in Coconut source)
                        if not _coconut_match_kwargs:  #343 (line in Coconut source)
                            _coconut_match_check_13 = True  #343 (line in Coconut source)
                if _coconut_match_check_13:  #343 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #343 (line in Coconut source)
                        x = _coconut_match_set_name_x  #343 (line in Coconut source)

                if _coconut_match_check_13:  #343 (line in Coconut source)

                        return x  #343 (line in Coconut source)

            if not _coconut_match_check_13:  #344 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #344 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #344 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_sentinel  #344 (line in Coconut source)
                if TYPE_CHECKING:  #344 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #344 (line in Coconut source)
                    x = _coconut_sentinel  #344 (line in Coconut source)
                    typ = _coconut_sentinel  #344 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("typ" in _coconut_match_kwargs)):  #344 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #344 (line in Coconut source)
                    _coconut_match_temp_83 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ")  #344 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_82  #344 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_83  #344 (line in Coconut source)
                    if not _coconut_match_kwargs:  #344 (line in Coconut source)
                        _coconut_match_check_13 = True  #344 (line in Coconut source)
                if _coconut_match_check_13:  #344 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #344 (line in Coconut source)
                        x = _coconut_match_set_name_x  #344 (line in Coconut source)
                    if _coconut_match_set_name_typ is not _coconut_sentinel:  #344 (line in Coconut source)
                        typ = _coconut_match_set_name_typ  #344 (line in Coconut source)
                if _coconut_match_check_13 and not (unalias(typ) is not typ):  #344 (line in Coconut source)
                    _coconut_match_check_13 = False  #344 (line in Coconut source)
# (going through repr takes a float as the number that was written)
                if _coconut_match_check_13:  #344 (line in Coconut source)

                        if TYPE_CHECKING:  #344 (line in Coconut source)
                            assert unalias(typ) is not typ  #344 (line in Coconut source)
                        try:  #344 (line in Coconut source)
                            _coconut_tre_check_0 = _convert is _coconut_recursive_func_3  #344 (line in Coconut source)
                        except _coconut.NameError:  #344 (line in Coconut source)
                            _coconut_tre_check_0 = False  #344 (line in Coconut source)
                        if _coconut_tre_check_0:  #344 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_3(x, unalias(typ))  #344 (line in Coconut source)
                            continue  #344 (line in Coconut source)
                        else:  #344 (line in Coconut source)
                            return _coconut_tail_call_of(_convert)(x, unalias(typ))  #344 (line in Coconut source)



            if not _coconut_match_check_13:  #346 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #346 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #346 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_sentinel  #346 (line in Coconut source)
                if TYPE_CHECKING:  #346 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #346 (line in Coconut source)
                    x = _coconut_sentinel  #346 (line in Coconut source)
                    typ = _coconut_sentinel  #346 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("typ" in _coconut_match_kwargs)):  #346 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #346 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ")  #346 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_84, (int, float)):  #346 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_84  #346 (line in Coconut source)
                        _coconut_match_set_name_typ = _coconut_match_temp_85  #346 (line in Coconut source)
                        if not _coconut_match_kwargs:  #346 (line in Coconut source)
                            _coconut_match_check_13 = True  #346 (line in Coconut source)
                if _coconut_match_check_13:  #346 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #346 (line in Coconut source)
                        x = _coconut_match_set_name_x  #346 (line in Coconut source)
                    if _coconut_match_set_name_typ is not _coconut_sentinel:  #346 (line in Coconut source)
                        typ = _coconut_match_set_name_typ  #346 (line in Coconut source)
                if _coconut_match_check_13 and not ((defines)(typ, "__fromRational__")):  #346 (line in Coconut source)
                    _coconut_match_check_13 = False  #346 (line in Coconut source)

                if _coconut_match_check_13:  #346 (line in Coconut source)

                        if TYPE_CHECKING:  #346 (line in Coconut source)
                            assert (defines)(typ, "__fromRational__")  #346 (line in Coconut source)
                        return _coconut_tail_call_of(method(typ, "__fromRational__"))(_Fraction(repr(x)))  #347 (line in Coconut source)

            if not _coconut_match_check_13:  #348 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #348 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #348 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_sentinel  #348 (line in Coconut source)
                if TYPE_CHECKING:  #348 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #348 (line in Coconut source)
                    x = _coconut_sentinel  #348 (line in Coconut source)
                    typ = _coconut_sentinel  #348 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("typ" in _coconut_match_kwargs)):  #348 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #348 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ")  #348 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_86, int):  #348 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_86  #348 (line in Coconut source)
                        _coconut_match_set_name_typ = _coconut_match_temp_87  #348 (line in Coconut source)
                        if not _coconut_match_kwargs:  #348 (line in Coconut source)
                            _coconut_match_check_13 = True  #348 (line in Coconut source)
                if _coconut_match_check_13:  #348 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #348 (line in Coconut source)
                        x = _coconut_match_set_name_x  #348 (line in Coconut source)
                    if _coconut_match_set_name_typ is not _coconut_sentinel:  #348 (line in Coconut source)
                        typ = _coconut_match_set_name_typ  #348 (line in Coconut source)
                if _coconut_match_check_13 and not (not (isinstance)(x, bool) and (issubclass)(typ, float)):  #348 (line in Coconut source)
                    _coconut_match_check_13 = False  #348 (line in Coconut source)

                if _coconut_match_check_13:  #348 (line in Coconut source)

                        if TYPE_CHECKING:  #348 (line in Coconut source)
                            assert not (isinstance)(x, bool) and (issubclass)(typ, float)  #348 (line in Coconut source)
                        return float(x)  #348 (line in Coconut source)

            if not _coconut_match_check_13:  #349 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #349 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #349 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_sentinel  #349 (line in Coconut source)
                if TYPE_CHECKING:  #349 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #349 (line in Coconut source)
                    x = _coconut_sentinel  #349 (line in Coconut source)
                    typ = _coconut_sentinel  #349 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("typ" in _coconut_match_kwargs)):  #349 (line in Coconut source)
                    _coconut_match_temp_88 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #349 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ")  #349 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_88, (int, float)):  #349 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_88  #349 (line in Coconut source)
                        _coconut_match_set_name_typ = _coconut_match_temp_89  #349 (line in Coconut source)
                        if not _coconut_match_kwargs:  #349 (line in Coconut source)
                            _coconut_match_check_13 = True  #349 (line in Coconut source)
                if _coconut_match_check_13:  #349 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #349 (line in Coconut source)
                        x = _coconut_match_set_name_x  #349 (line in Coconut source)
                    if _coconut_match_set_name_typ is not _coconut_sentinel:  #349 (line in Coconut source)
                        typ = _coconut_match_set_name_typ  #349 (line in Coconut source)
                if _coconut_match_check_13 and not (not (isinstance)(x, bool) and (issubclass)(typ, complex)):  #349 (line in Coconut source)
                    _coconut_match_check_13 = False  #349 (line in Coconut source)

                if _coconut_match_check_13:  #349 (line in Coconut source)

                        if TYPE_CHECKING:  #349 (line in Coconut source)
                            assert not (isinstance)(x, bool) and (issubclass)(typ, complex)  #349 (line in Coconut source)
                        return _coconut_tail_call_of(complex)(x)  #349 (line in Coconut source)

            if not _coconut_match_check_13:  #350 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #350 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #350 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_sentinel  #350 (line in Coconut source)
                if TYPE_CHECKING:  #350 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #350 (line in Coconut source)
                    x = _coconut_sentinel  #350 (line in Coconut source)
                    typ = _coconut_sentinel  #350 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("typ" in _coconut_match_kwargs)):  #350 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #350 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ")  #350 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_90, int):  #350 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_90  #350 (line in Coconut source)
                        _coconut_match_set_name_typ = _coconut_match_temp_91  #350 (line in Coconut source)
                        if not _coconut_match_kwargs:  #350 (line in Coconut source)
                            _coconut_match_check_13 = True  #350 (line in Coconut source)
                if _coconut_match_check_13:  #350 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #350 (line in Coconut source)
                        x = _coconut_match_set_name_x  #350 (line in Coconut source)
                    if _coconut_match_set_name_typ is not _coconut_sentinel:  #350 (line in Coconut source)
                        typ = _coconut_match_set_name_typ  #350 (line in Coconut source)
                if _coconut_match_check_13 and not (not (isinstance)(x, bool) and (issubclass)(typ, _Fraction)):  #350 (line in Coconut source)
                    _coconut_match_check_13 = False  #350 (line in Coconut source)

                if _coconut_match_check_13:  #350 (line in Coconut source)

                        if TYPE_CHECKING:  #350 (line in Coconut source)
                            assert not (isinstance)(x, bool) and (issubclass)(typ, _Fraction)  #350 (line in Coconut source)
                        return _coconut_tail_call_of(_Fraction)(x)  #350 (line in Coconut source)

            if not _coconut_match_check_13:  #351 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #351 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #351 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_sentinel  #351 (line in Coconut source)
                if TYPE_CHECKING:  #351 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #351 (line in Coconut source)
                    x = _coconut_sentinel  #351 (line in Coconut source)
                    typ = _coconut_sentinel  #351 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("typ" in _coconut_match_kwargs)):  #351 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #351 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ")  #351 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_92, str):  #351 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_92  #351 (line in Coconut source)
                        _coconut_match_set_name_typ = _coconut_match_temp_93  #351 (line in Coconut source)
                        if not _coconut_match_kwargs:  #351 (line in Coconut source)
                            _coconut_match_check_13 = True  #351 (line in Coconut source)
                if _coconut_match_check_13:  #351 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #351 (line in Coconut source)
                        x = _coconut_match_set_name_x  #351 (line in Coconut source)
                    if _coconut_match_set_name_typ is not _coconut_sentinel:  #351 (line in Coconut source)
                        typ = _coconut_match_set_name_typ  #351 (line in Coconut source)
                if _coconut_match_check_13 and not ((issubclass)(typ, str)):  #351 (line in Coconut source)
                    _coconut_match_check_13 = False  #351 (line in Coconut source)

                if _coconut_match_check_13:  #351 (line in Coconut source)

                        if TYPE_CHECKING:  #351 (line in Coconut source)
                            assert (issubclass)(typ, str)  #351 (line in Coconut source)
                        return x  #351 (line in Coconut source)

            if not _coconut_match_check_13:  #352 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #352 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #352 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_sentinel  #352 (line in Coconut source)
                if TYPE_CHECKING:  #352 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #352 (line in Coconut source)
                    x = _coconut_sentinel  #352 (line in Coconut source)
                    typ = _coconut_sentinel  #352 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("typ" in _coconut_match_kwargs)):  #352 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #352 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ")  #352 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_94  #352 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_95  #352 (line in Coconut source)
                    if not _coconut_match_kwargs:  #352 (line in Coconut source)
                        _coconut_match_check_13 = True  #352 (line in Coconut source)
                if _coconut_match_check_13:  #352 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #352 (line in Coconut source)
                        x = _coconut_match_set_name_x  #352 (line in Coconut source)
                    if _coconut_match_set_name_typ is not _coconut_sentinel:  #352 (line in Coconut source)
                        typ = _coconut_match_set_name_typ  #352 (line in Coconut source)
                if _coconut_match_check_13 and not ((isinstance)(x, typ)):  #352 (line in Coconut source)
                    _coconut_match_check_13 = False  #352 (line in Coconut source)

                if _coconut_match_check_13:  #352 (line in Coconut source)

                        if TYPE_CHECKING:  #352 (line in Coconut source)
                            assert (isinstance)(x, typ)  #352 (line in Coconut source)
                        return x  #352 (line in Coconut source)

            if not _coconut_match_check_13:  #353 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #353 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #353 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_sentinel  #353 (line in Coconut source)
                if TYPE_CHECKING:  #353 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #353 (line in Coconut source)
                    x = _coconut_sentinel  #353 (line in Coconut source)
                    typ = _coconut_sentinel  #353 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("typ" in _coconut_match_kwargs)):  #353 (line in Coconut source)
                    _coconut_match_temp_96 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #353 (line in Coconut source)
                    _coconut_match_temp_97 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ")  #353 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_96  #353 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_97  #353 (line in Coconut source)
                    if not _coconut_match_kwargs:  #353 (line in Coconut source)
                        _coconut_match_check_13 = True  #353 (line in Coconut source)
                if _coconut_match_check_13:  #353 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #353 (line in Coconut source)
                        x = _coconut_match_set_name_x  #353 (line in Coconut source)
                    if _coconut_match_set_name_typ is not _coconut_sentinel:  #353 (line in Coconut source)
                        typ = _coconut_match_set_name_typ  #353 (line in Coconut source)

                if _coconut_match_check_13:  #353 (line in Coconut source)

                        raise ValueError("Prelude.read: no parse (expected " + typ.__name__ + " but got " + repr(x) + ")")  #354 (line in Coconut source)



            if _coconut_match_check_13 is False:  #341 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _convert:', _coconut_match_args)  #341 (line in Coconut source)
            return None  #341 (line in Coconut source)

    _coconut_recursive_func_3 = _convert  #341 (line in Coconut source)



@_coconut_tco  #357 (line in Coconut source)
def read(s: str, typ: T.Any=None) -> T.Any:  #357 (line in Coconut source)
    """
    read :: Read a => String -> a
    -- read(s) parses s as Haskell syntax (see Read); read(s, T) also
    --  checks that the result is a T, converting numbers if necessary
    --  (e.g. read("1", float) == 1.0)
    """  #363 (line in Coconut source)
    _coconut_case_match_to_0 = [x for x, t in reads(s) if lex(t) == [("", ""),]]  #364 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #365 (line in Coconut source)
    _coconut_match_temp_98 = False  #365 (line in Coconut source)
    _coconut_match_set_name_x = _coconut_sentinel  #365 (line in Coconut source)
    if TYPE_CHECKING:  #365 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #365 (line in Coconut source)
        x = _coconut_sentinel  #365 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #365 (line in Coconut source)
        _coconut_match_temp_98 = _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)  #365 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_case_match_to_0[0]  #365 (line in Coconut source)
        _coconut_case_match_check_0 = True  #365 (line in Coconut source)
    if _coconut_case_match_check_0:  #365 (line in Coconut source)
        if _coconut_match_set_name_x is not _coconut_sentinel:  #365 (line in Coconut source)
            x = _coconut_match_set_name_x  #365 (line in Coconut source)
    if _coconut_case_match_check_0 and (_coconut_match_temp_98):  #365 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [x]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #365 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #365 (line in Coconut source)
        return _coconut_tail_call_of(_convert)(x, typ)  #366 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #367 (line in Coconut source)
        _coconut_match_temp_99 = False  #367 (line in Coconut source)
        if TYPE_CHECKING:  #367 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #367 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #367 (line in Coconut source)
            _coconut_match_temp_99 = _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)  #367 (line in Coconut source)
            _coconut_case_match_check_0 = True  #367 (line in Coconut source)
        if _coconut_case_match_check_0 and (_coconut_match_temp_99):  #367 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #367 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #367 (line in Coconut source)
            raise ValueError("Prelude.read: no parse")  #368 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #369 (line in Coconut source)
        raise ValueError("Prelude.read: ambiguous parse")  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(read)  #357 (line in Coconut source)


__all__ = ["Read", "ReadS", "lexDigits", "readLitChar", "lexLitChar", "lex", "readsPrec", "reads", "readParen", "readList", "read"]  #373 (line in Coconut source)
