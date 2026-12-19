#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa45f6af1

# Compiled with Coconut version 3.3.1-post_dev10
# This file was compiled from ../../prelude-source/base/read.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The Read type class: parsing values from Haskell syntax.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev10', '39', True)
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        _coconut_match_kwargs_store = _coconut_match_kwargs  #59 (line in Coconut source)
        if not _coconut_match_check_0:  #61 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #61 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #61 (line in Coconut source)
            if TYPE_CHECKING:  #61 (line in Coconut source)
                s = _coconut_sentinel  #61 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 1) and ((_coconut.len(_coconut_match_args) > 0) != ("s" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("s")  #61 (line in Coconut source)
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
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #65 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #65 (line in Coconut source)
            if TYPE_CHECKING:  #65 (line in Coconut source)
                s = _coconut_sentinel  #65 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 1) and ((_coconut.len(_coconut_match_args) > 0) != ("s" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("s")  #65 (line in Coconut source)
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
        _coconut_match_kwargs_store = _coconut_match_kwargs  #68 (line in Coconut source)
        if not _coconut_match_check_1:  #70 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #70 (line in Coconut source)
            _coconut_match_set_name_frac = _coconut_sentinel  #70 (line in Coconut source)
            if TYPE_CHECKING:  #70 (line in Coconut source)
                frac = _coconut_sentinel  #70 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 1:  #70 (line in Coconut source)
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
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #71 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #71 (line in Coconut source)
            if TYPE_CHECKING:  #71 (line in Coconut source)
                s = _coconut_sentinel  #71 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 1) and ((_coconut.len(_coconut_match_args) > 0) != ("s" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("s")  #71 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_3  #71 (line in Coconut source)
                if not _coconut_match_kwargs:  #71 (line in Coconut source)
                    _coconut_match_check_1 = True  #71 (line in Coconut source)
            if _coconut_match_check_1:  #71 (line in Coconut source)
                if _coconut_match_set_name_s is not _coconut_sentinel:  #71 (line in Coconut source)
                    s = _coconut_match_set_name_s  #71 (line in Coconut source)

            if _coconut_match_check_1:  #71 (line in Coconut source)

                    return _coconut_tail_call(_lex_exp, s)  #71 (line in Coconut source)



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
        _coconut_match_kwargs_store = _coconut_match_kwargs  #105 (line in Coconut source)
        if not _coconut_match_check_2:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #113 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 1:  #113 (line in Coconut source)
                if _coconut_match_args[0] == "":  #113 (line in Coconut source)
                    if not _coconut_match_kwargs:  #113 (line in Coconut source)
                        _coconut_match_check_2 = True  #113 (line in Coconut source)

            if _coconut_match_check_2:  #113 (line in Coconut source)

                    return []  #113 (line in Coconut source)

        if not _coconut_match_check_2:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #114 (line in Coconut source)
            _coconut_match_set_name_esc = _coconut_sentinel  #114 (line in Coconut source)
            if TYPE_CHECKING:  #114 (line in Coconut source)
                esc = _coconut_sentinel  #114 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 1:  #114 (line in Coconut source)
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
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #115 (line in Coconut source)
            _coconut_match_set_name_esc = _coconut_sentinel  #115 (line in Coconut source)
            if TYPE_CHECKING:  #115 (line in Coconut source)
                esc = _coconut_sentinel  #115 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 1:  #115 (line in Coconut source)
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
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #116 (line in Coconut source)
            _coconut_match_set_name_esc = _coconut_sentinel  #116 (line in Coconut source)
            if TYPE_CHECKING:  #116 (line in Coconut source)
                esc = _coconut_sentinel  #116 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 1:  #116 (line in Coconut source)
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
                    return _coconut_tail_call(_char_in_base, 10, "0123456789", esc)  #116 (line in Coconut source)

        if not _coconut_match_check_2:  #117 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #117 (line in Coconut source)
            _coconut_match_set_name_esc = _coconut_sentinel  #117 (line in Coconut source)
            if TYPE_CHECKING:  #117 (line in Coconut source)
                esc = _coconut_sentinel  #117 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 1:  #117 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 2) and (_coconut_match_args[0].startswith("\\x")):  #117 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0][2:]  #117 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_7  #117 (line in Coconut source)
                    if not _coconut_match_kwargs:  #117 (line in Coconut source)
                        _coconut_match_check_2 = True  #117 (line in Coconut source)
            if _coconut_match_check_2:  #117 (line in Coconut source)
                if _coconut_match_set_name_esc is not _coconut_sentinel:  #117 (line in Coconut source)
                    esc = _coconut_match_set_name_esc  #117 (line in Coconut source)

            if _coconut_match_check_2:  #117 (line in Coconut source)

                    return _coconut_tail_call(_char_in_base, 16, "0123456789abcdefABCDEF", esc)  #117 (line in Coconut source)

        if not _coconut_match_check_2:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #118 (line in Coconut source)
            _coconut_match_set_name_esc = _coconut_sentinel  #118 (line in Coconut source)
            if TYPE_CHECKING:  #118 (line in Coconut source)
                esc = _coconut_sentinel  #118 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 1:  #118 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 2) and (_coconut_match_args[0].startswith("\\o")):  #118 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0][2:]  #118 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_8  #118 (line in Coconut source)
                    if not _coconut_match_kwargs:  #118 (line in Coconut source)
                        _coconut_match_check_2 = True  #118 (line in Coconut source)
            if _coconut_match_check_2:  #118 (line in Coconut source)
                if _coconut_match_set_name_esc is not _coconut_sentinel:  #118 (line in Coconut source)
                    esc = _coconut_match_set_name_esc  #118 (line in Coconut source)

            if _coconut_match_check_2:  #118 (line in Coconut source)

                    return _coconut_tail_call(_char_in_base, 8, "01234567", esc)  #118 (line in Coconut source)

        if not _coconut_match_check_2:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #119 (line in Coconut source)
            _coconut_match_set_name_esc = _coconut_sentinel  #119 (line in Coconut source)
            if TYPE_CHECKING:  #119 (line in Coconut source)
                esc = _coconut_sentinel  #119 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 1:  #119 (line in Coconut source)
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
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #122 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #122 (line in Coconut source)
            if TYPE_CHECKING:  #122 (line in Coconut source)
                s = _coconut_sentinel  #122 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 1) and ((_coconut.len(_coconut_match_args) > 0) != ("s" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("s")  #122 (line in Coconut source)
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
            if _coconut_match_first_arg is _coconut_sentinel: _coconut_match_first_arg = _coconut_recursive_func_0._coconut_tco_func.__defaults__[0]  # type: ignore  #134 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #134 (line in Coconut source)
        while True:  #134 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #134 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #134 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #134 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #134 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #134 (line in Coconut source)
            if not _coconut_match_check_3:  #137 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #137 (line in Coconut source)
                if _coconut.len(_coconut_match_args) == 2:  #137 (line in Coconut source)
                    if _coconut_match_args[1] == "":  #137 (line in Coconut source)
                        if not _coconut_match_kwargs:  #137 (line in Coconut source)
                            _coconut_match_check_3 = True  #137 (line in Coconut source)

                if _coconut_match_check_3:  #137 (line in Coconut source)

                        return []  #137 (line in Coconut source)

            if not _coconut_match_check_3:  #138 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #138 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #138 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #138 (line in Coconut source)
                if TYPE_CHECKING:  #138 (line in Coconut source)
                    acc = _coconut_sentinel  #138 (line in Coconut source)
                    rest = _coconut_sentinel  #138 (line in Coconut source)
                if (_coconut.len(_coconut_match_args) == 2) and ("acc" not in _coconut_match_kwargs):  #138 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith('"')):  #138 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("acc")  #138 (line in Coconut source)
                        _coconut_match_set_name_acc = _coconut_match_temp_11  #138 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_args[1][1:]  #138 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_12  #138 (line in Coconut source)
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
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #139 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #139 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #139 (line in Coconut source)
                if TYPE_CHECKING:  #139 (line in Coconut source)
                    acc = _coconut_sentinel  #139 (line in Coconut source)
                    rest = _coconut_sentinel  #139 (line in Coconut source)
                if (_coconut.len(_coconut_match_args) == 2) and ("acc" not in _coconut_match_kwargs):  #139 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 2) and (_coconut_match_args[1].startswith("\\&")):  #139 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("acc")  #139 (line in Coconut source)
                        _coconut_match_set_name_acc = _coconut_match_temp_13  #139 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_args[1][2:]  #139 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_14  #139 (line in Coconut source)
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
                            return _coconut_tail_call(_read_string_body, acc, rest)  #139 (line in Coconut source)



            if not _coconut_match_check_3:  #141 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #141 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #141 (line in Coconut source)
                _coconut_match_set_name_gap = _coconut_sentinel  #141 (line in Coconut source)
                if TYPE_CHECKING:  #141 (line in Coconut source)
                    acc = _coconut_sentinel  #141 (line in Coconut source)
                    gap = _coconut_sentinel  #141 (line in Coconut source)
                if (_coconut.len(_coconut_match_args) == 2) and ("acc" not in _coconut_match_kwargs):  #141 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith("\\")):  #141 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("acc")  #141 (line in Coconut source)
                        _coconut_match_set_name_acc = _coconut_match_temp_15  #141 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_args[1][1:]  #141 (line in Coconut source)
                        _coconut_match_set_name_gap = _coconut_match_temp_16  #141 (line in Coconut source)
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
                                return _coconut_tail_call(_read_string_body, acc, gap[gap_end + 1:])  #143 (line in Coconut source)

                        return []  #143 (line in Coconut source)

            if not _coconut_match_check_3:  #144 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #144 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #144 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #144 (line in Coconut source)
                if TYPE_CHECKING:  #144 (line in Coconut source)
                    acc = _coconut_sentinel  #144 (line in Coconut source)
                    rest = _coconut_sentinel  #144 (line in Coconut source)
                if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("acc" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("rest" in _coconut_match_kwargs)):  #144 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("acc")  #144 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("rest")  #144 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_match_temp_17  #144 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_18  #144 (line in Coconut source)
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
                            return _coconut_tail_call(_read_string_body, acc + (c,), after)  #146 (line in Coconut source)


            if not _coconut_match_check_3:  #147 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #147 (line in Coconut source)
                if _coconut.len(_coconut_match_args) == 2:  #147 (line in Coconut source)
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
            if _coconut_match_first_arg is _coconut_sentinel: _coconut_match_first_arg = _coconut_recursive_func_1._coconut_tco_func.__defaults__[0]  # type: ignore  #154 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #154 (line in Coconut source)
        while True:  #154 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #154 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #154 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #154 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #154 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #154 (line in Coconut source)
            if not _coconut_match_check_4:  #161 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #161 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #161 (line in Coconut source)
                if TYPE_CHECKING:  #161 (line in Coconut source)
                    s = _coconut_sentinel  #161 (line in Coconut source)
                if (_coconut.len(_coconut_match_args) <= 1) and ((_coconut.len(_coconut_match_args) > 0) != ("s" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("s")  #161 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_19  #161 (line in Coconut source)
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
                            return _coconut_tail_call(lex, s.lstrip())  #161 (line in Coconut source)


            if not _coconut_match_check_4:  #162 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #162 (line in Coconut source)
                if _coconut.len(_coconut_match_args) == 1:  #162 (line in Coconut source)
                    if _coconut_match_args[0] == "":  #162 (line in Coconut source)
                        if not _coconut_match_kwargs:  #162 (line in Coconut source)
                            _coconut_match_check_4 = True  #162 (line in Coconut source)

                if _coconut_match_check_4:  #162 (line in Coconut source)

                        return [("", ""),]  #162 (line in Coconut source)

            if not _coconut_match_check_4:  #163 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #163 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #163 (line in Coconut source)
                if TYPE_CHECKING:  #163 (line in Coconut source)
                    rest = _coconut_sentinel  #163 (line in Coconut source)
                if _coconut.len(_coconut_match_args) == 1:  #163 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("'")):  #163 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_args[0][1:]  #163 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_20  #163 (line in Coconut source)
                        if not _coconut_match_kwargs:  #163 (line in Coconut source)
                            _coconut_match_check_4 = True  #163 (line in Coconut source)
                if _coconut_match_check_4:  #163 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #163 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #163 (line in Coconut source)

                if _coconut_match_check_4:  #163 (line in Coconut source)

                        return [("'" + ch + "'", t[1:]) for ch, t in lexLitChar(rest) if ch != "'" and t[:1] == "'"]  #163 (line in Coconut source)

            if not _coconut_match_check_4:  #168 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #168 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #168 (line in Coconut source)
                if TYPE_CHECKING:  #168 (line in Coconut source)
                    rest = _coconut_sentinel  #168 (line in Coconut source)
                if _coconut.len(_coconut_match_args) == 1:  #168 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith('"')):  #168 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_args[0][1:]  #168 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_21  #168 (line in Coconut source)
                        if not _coconut_match_kwargs:  #168 (line in Coconut source)
                            _coconut_match_check_4 = True  #168 (line in Coconut source)
                if _coconut_match_check_4:  #168 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #168 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #168 (line in Coconut source)

                if _coconut_match_check_4:  #168 (line in Coconut source)

                        return [('"' + rest[:len(rest) - len(t)], t) for _, t in _read_string_body((), rest)]  #168 (line in Coconut source)

            if not _coconut_match_check_4:  #169 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #169 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #169 (line in Coconut source)
                if TYPE_CHECKING:  #169 (line in Coconut source)
                    s = _coconut_sentinel  #169 (line in Coconut source)
                if (_coconut.len(_coconut_match_args) <= 1) and ((_coconut.len(_coconut_match_args) > 0) != ("s" in _coconut_match_kwargs)):  #169 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("s")  #169 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_22  #169 (line in Coconut source)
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
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #170 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #170 (line in Coconut source)
                if TYPE_CHECKING:  #170 (line in Coconut source)
                    s = _coconut_sentinel  #170 (line in Coconut source)
                if (_coconut.len(_coconut_match_args) <= 1) and ((_coconut.len(_coconut_match_args) > 0) != ("s" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("s")  #170 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_23  #170 (line in Coconut source)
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
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #171 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #171 (line in Coconut source)
                if TYPE_CHECKING:  #171 (line in Coconut source)
                    s = _coconut_sentinel  #171 (line in Coconut source)
                if (_coconut.len(_coconut_match_args) <= 1) and ((_coconut.len(_coconut_match_args) > 0) != ("s" in _coconut_match_kwargs)):  #171 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("s")  #171 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_24  #171 (line in Coconut source)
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
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #172 (line in Coconut source)
                _coconut_match_set_name_based = _coconut_sentinel  #172 (line in Coconut source)
                if TYPE_CHECKING:  #172 (line in Coconut source)
                    based = _coconut_sentinel  #172 (line in Coconut source)
                if _coconut.len(_coconut_match_args) == 1:  #172 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("0")):  #172 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_args[0][1:]  #172 (line in Coconut source)
                        _coconut_match_set_name_based = _coconut_match_temp_25  #172 (line in Coconut source)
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
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #177 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #177 (line in Coconut source)
                if TYPE_CHECKING:  #177 (line in Coconut source)
                    s = _coconut_sentinel  #177 (line in Coconut source)
                if (_coconut.len(_coconut_match_args) <= 1) and ((_coconut.len(_coconut_match_args) > 0) != ("s" in _coconut_match_kwargs)):  #177 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("s")  #177 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_26  #177 (line in Coconut source)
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
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #180 (line in Coconut source)
                if _coconut.len(_coconut_match_args) == 1:  #180 (line in Coconut source)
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
    _coconut_match_temp_27 = False  #188 (line in Coconut source)
    _coconut_match_temp_28 = False  #188 (line in Coconut source)
    _coconut_match_set_name_rest = _coconut_sentinel  #188 (line in Coconut source)
    if TYPE_CHECKING:  #188 (line in Coconut source)
        rest = _coconut_sentinel  #188 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_match_to_0, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_to_0) == 1):  #188 (line in Coconut source)
        _coconut_match_temp_27 = _coconut.isinstance(_coconut_match_to_0, _coconut.str_like_types)  #188 (line in Coconut source)
        _coconut_match_temp_29 = _coconut_match_to_0[0]  #188 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_29, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_29) == 2) and (_coconut_match_temp_29[0] == token):  #188 (line in Coconut source)
            _coconut_match_temp_28 = _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)  #188 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_29[1]  #188 (line in Coconut source)
            _coconut_match_check_5 = True  #188 (line in Coconut source)
    if _coconut_match_check_5:  #188 (line in Coconut source)
        if _coconut_match_set_name_rest is not _coconut_sentinel:  #188 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #188 (line in Coconut source)
    if _coconut_match_check_5 and (_coconut_match_temp_27 or _coconut_match_temp_28):  #188 (line in Coconut source)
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
        _coconut_match_kwargs_store = _coconut_match_kwargs  #198 (line in Coconut source)
        if not _coconut_match_check_6:  #200 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #200 (line in Coconut source)
            _coconut_match_set_name_token = _coconut_sentinel  #200 (line in Coconut source)
            if TYPE_CHECKING:  #200 (line in Coconut source)
                token = _coconut_sentinel  #200 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 1) and ((_coconut.len(_coconut_match_args) > 0) != ("token" in _coconut_match_kwargs)):  #200 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("token")  #200 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_30  #200 (line in Coconut source)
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
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #201 (line in Coconut source)
            _coconut_match_set_name_token = _coconut_sentinel  #201 (line in Coconut source)
            if TYPE_CHECKING:  #201 (line in Coconut source)
                token = _coconut_sentinel  #201 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 1) and ((_coconut.len(_coconut_match_args) > 0) != ("token" in _coconut_match_kwargs)):  #201 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("token")  #201 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_31  #201 (line in Coconut source)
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
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #202 (line in Coconut source)
            _coconut_match_set_name_token = _coconut_sentinel  #202 (line in Coconut source)
            if TYPE_CHECKING:  #202 (line in Coconut source)
                token = _coconut_sentinel  #202 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 1) and ((_coconut.len(_coconut_match_args) > 0) != ("token" in _coconut_match_kwargs)):  #202 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("token")  #202 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_32  #202 (line in Coconut source)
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
    def _read_items(close: str, acc: T.Tuple[T.Any, ...], s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]:  #205 (line in Coconut source)
        """Read the rest of a comma-separated sequence (after the items in acc) up to close."""  #205 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #205 (line in Coconut source)
else:  #205 (line in Coconut source)
    @_coconut_mark_as_match  #205 (line in Coconut source)
    def _read_items(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #205 (line in Coconut source)
        """Read the rest of a comma-separated sequence (after the items in acc) up to close."""  #205 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #205 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #205 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #205 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #205 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #205 (line in Coconut source)
        if not _coconut_match_check_7:  #208 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #208 (line in Coconut source)
            _coconut_match_set_name_close = _coconut_sentinel  #208 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_sentinel  #208 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #208 (line in Coconut source)
            if TYPE_CHECKING:  #208 (line in Coconut source)
                close = _coconut_sentinel  #208 (line in Coconut source)
                acc = _coconut_sentinel  #208 (line in Coconut source)
                s = _coconut_sentinel  #208 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 3) and ((_coconut.len(_coconut_match_args) > 0) != ("close" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 2) != ("s" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("close")  #208 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("acc")  #208 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2] if _coconut.len(_coconut_match_args) > 2 else _coconut_match_kwargs.pop("s")  #208 (line in Coconut source)
                _coconut_match_set_name_close = _coconut_match_temp_33  #208 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_34  #208 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_35  #208 (line in Coconut source)
                if not _coconut_match_kwargs:  #208 (line in Coconut source)
                    _coconut_match_check_7 = True  #208 (line in Coconut source)
            if _coconut_match_check_7:  #208 (line in Coconut source)
                if _coconut_match_set_name_close is not _coconut_sentinel:  #208 (line in Coconut source)
                    close = _coconut_match_set_name_close  #208 (line in Coconut source)
                if _coconut_match_set_name_acc is not _coconut_sentinel:  #208 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #208 (line in Coconut source)
                if _coconut_match_set_name_s is not _coconut_sentinel:  #208 (line in Coconut source)
                    s = _coconut_match_set_name_s  #208 (line in Coconut source)
            if _coconut_match_check_7 and not (_after([close,], s)):  #208 (line in Coconut source)
                _coconut_match_check_7 = False  #208 (line in Coconut source)

            if _coconut_match_check_7:  #208 (line in Coconut source)

                    if TYPE_CHECKING:  #208 (line in Coconut source)
                        assert _after([close,], s)  #208 (line in Coconut source)
                    return [(list(acc), end) for end in _after([close,], s)]  #208 (line in Coconut source)

        if not _coconut_match_check_7:  #209 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #209 (line in Coconut source)
            _coconut_match_temp_36 = False  #209 (line in Coconut source)
            _coconut_match_set_name_close = _coconut_sentinel  #209 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #209 (line in Coconut source)
            if TYPE_CHECKING:  #209 (line in Coconut source)
                close = _coconut_sentinel  #209 (line in Coconut source)
                s = _coconut_sentinel  #209 (line in Coconut source)
            if (2 <= _coconut.len(_coconut_match_args) <= 3) and ("close" not in _coconut_match_kwargs) and ((_coconut.len(_coconut_match_args) > 2) != ("s" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("close")  #209 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1]  #209 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[2] if _coconut.len(_coconut_match_args) > 2 else _coconut_match_kwargs.pop("s")  #209 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_38, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_38) == 0):  #209 (line in Coconut source)
                    _coconut_match_set_name_close = _coconut_match_temp_37  #209 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)  #209 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_39  #209 (line in Coconut source)
                    if not _coconut_match_kwargs:  #209 (line in Coconut source)
                        _coconut_match_check_7 = True  #209 (line in Coconut source)
            if _coconut_match_check_7:  #209 (line in Coconut source)
                if _coconut_match_set_name_close is not _coconut_sentinel:  #209 (line in Coconut source)
                    close = _coconut_match_set_name_close  #209 (line in Coconut source)
                if _coconut_match_set_name_s is not _coconut_sentinel:  #209 (line in Coconut source)
                    s = _coconut_match_set_name_s  #209 (line in Coconut source)
            if _coconut_match_check_7 and (_coconut_match_temp_36):  #209 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _read_items:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #209 (line in Coconut source)

            if _coconut_match_check_7:  #209 (line in Coconut source)

                    return [r for x, t in readsPrec(0, s) for r in _read_items(close, (x,), t)]  #209 (line in Coconut source)

        if not _coconut_match_check_7:  #210 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #210 (line in Coconut source)
            _coconut_match_set_name_close = _coconut_sentinel  #210 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_sentinel  #210 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #210 (line in Coconut source)
            if TYPE_CHECKING:  #210 (line in Coconut source)
                close = _coconut_sentinel  #210 (line in Coconut source)
                acc = _coconut_sentinel  #210 (line in Coconut source)
                s = _coconut_sentinel  #210 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 3) and ((_coconut.len(_coconut_match_args) > 0) != ("close" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 2) != ("s" in _coconut_match_kwargs)):  #210 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("close")  #210 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("acc")  #210 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[2] if _coconut.len(_coconut_match_args) > 2 else _coconut_match_kwargs.pop("s")  #210 (line in Coconut source)
                _coconut_match_set_name_close = _coconut_match_temp_40  #210 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_41  #210 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_42  #210 (line in Coconut source)
                if not _coconut_match_kwargs:  #210 (line in Coconut source)
                    _coconut_match_check_7 = True  #210 (line in Coconut source)
            if _coconut_match_check_7:  #210 (line in Coconut source)
                if _coconut_match_set_name_close is not _coconut_sentinel:  #210 (line in Coconut source)
                    close = _coconut_match_set_name_close  #210 (line in Coconut source)
                if _coconut_match_set_name_acc is not _coconut_sentinel:  #210 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #210 (line in Coconut source)
                if _coconut_match_set_name_s is not _coconut_sentinel:  #210 (line in Coconut source)
                    s = _coconut_match_set_name_s  #210 (line in Coconut source)

            if _coconut_match_check_7:  #210 (line in Coconut source)

                    return [r for t in _after([",",], s) for x, u in readsPrec(0, t) for r in _read_items(close, acc + (x,), u)]  #210 (line in Coconut source)



        if _coconut_match_check_7 is False:  #205 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_items:', _coconut_match_args)  #205 (line in Coconut source)




if TYPE_CHECKING:  #215 (line in Coconut source)
    def _read_constructor_args(con: T.Any, acc: T.Tuple[T.Any, ...], s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #215 (line in Coconut source)
        """Read the rest of a constructor's arguments (after the ones in acc)."""  #215 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #215 (line in Coconut source)
else:  #215 (line in Coconut source)
    @_coconut_mark_as_match  #215 (line in Coconut source)
    def _read_constructor_args(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #215 (line in Coconut source)
        """Read the rest of a constructor's arguments (after the ones in acc)."""  #215 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #215 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #215 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #215 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #215 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #215 (line in Coconut source)
        if not _coconut_match_check_8:  #218 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #218 (line in Coconut source)
            _coconut_match_set_name_con = _coconut_sentinel  #218 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_sentinel  #218 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #218 (line in Coconut source)
            if TYPE_CHECKING:  #218 (line in Coconut source)
                con = _coconut_sentinel  #218 (line in Coconut source)
                acc = _coconut_sentinel  #218 (line in Coconut source)
                s = _coconut_sentinel  #218 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 3) and ((_coconut.len(_coconut_match_args) > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 2) != ("s" in _coconut_match_kwargs)):  #218 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("con")  #218 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("acc")  #218 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[2] if _coconut.len(_coconut_match_args) > 2 else _coconut_match_kwargs.pop("s")  #218 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_43  #218 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_44  #218 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_45  #218 (line in Coconut source)
                if not _coconut_match_kwargs:  #218 (line in Coconut source)
                    _coconut_match_check_8 = True  #218 (line in Coconut source)
            if _coconut_match_check_8:  #218 (line in Coconut source)
                if _coconut_match_set_name_con is not _coconut_sentinel:  #218 (line in Coconut source)
                    con = _coconut_match_set_name_con  #218 (line in Coconut source)
                if _coconut_match_set_name_acc is not _coconut_sentinel:  #218 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #218 (line in Coconut source)
                if _coconut_match_set_name_s is not _coconut_sentinel:  #218 (line in Coconut source)
                    s = _coconut_match_set_name_s  #218 (line in Coconut source)
            if _coconut_match_check_8 and not (len(acc) == len(con._fields)):  #218 (line in Coconut source)
                _coconut_match_check_8 = False  #218 (line in Coconut source)

            if _coconut_match_check_8:  #218 (line in Coconut source)

                    if TYPE_CHECKING:  #218 (line in Coconut source)
                        assert len(acc) == len(con._fields)  #218 (line in Coconut source)
                    return [(con(*acc), s),]  #218 (line in Coconut source)

        if not _coconut_match_check_8:  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #219 (line in Coconut source)
            _coconut_match_set_name_con = _coconut_sentinel  #219 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_sentinel  #219 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #219 (line in Coconut source)
            if TYPE_CHECKING:  #219 (line in Coconut source)
                con = _coconut_sentinel  #219 (line in Coconut source)
                acc = _coconut_sentinel  #219 (line in Coconut source)
                s = _coconut_sentinel  #219 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 3) and ((_coconut.len(_coconut_match_args) > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 2) != ("s" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("con")  #219 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("acc")  #219 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[2] if _coconut.len(_coconut_match_args) > 2 else _coconut_match_kwargs.pop("s")  #219 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_46  #219 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_47  #219 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_48  #219 (line in Coconut source)
                if not _coconut_match_kwargs:  #219 (line in Coconut source)
                    _coconut_match_check_8 = True  #219 (line in Coconut source)
            if _coconut_match_check_8:  #219 (line in Coconut source)
                if _coconut_match_set_name_con is not _coconut_sentinel:  #219 (line in Coconut source)
                    con = _coconut_match_set_name_con  #219 (line in Coconut source)
                if _coconut_match_set_name_acc is not _coconut_sentinel:  #219 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #219 (line in Coconut source)
                if _coconut_match_set_name_s is not _coconut_sentinel:  #219 (line in Coconut source)
                    s = _coconut_match_set_name_s  #219 (line in Coconut source)

            if _coconut_match_check_8:  #219 (line in Coconut source)

                    return [r for x, t in readsPrec(11, s) for r in _read_constructor_args(con, acc + (x,), t)]  #219 (line in Coconut source)



        if _coconut_match_check_8 is False:  #215 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_constructor_args:', _coconut_match_args)  #215 (line in Coconut source)




if TYPE_CHECKING:  #222 (line in Coconut source)
    def _read_record(con: T.Any, acc: T.Tuple[T.Any, ...], s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #222 (line in Coconut source)
        """Read the rest of the {field = value, ...} part of record syntax (after the fields in acc)."""  #222 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #222 (line in Coconut source)
else:  #222 (line in Coconut source)
    @_coconut_mark_as_match  #222 (line in Coconut source)
    def _read_record(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #222 (line in Coconut source)
        """Read the rest of the {field = value, ...} part of record syntax (after the fields in acc)."""  #222 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #222 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #222 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #222 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #222 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #222 (line in Coconut source)
        if not _coconut_match_check_9:  #225 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #225 (line in Coconut source)
            _coconut_match_set_name_con = _coconut_sentinel  #225 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_sentinel  #225 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #225 (line in Coconut source)
            if TYPE_CHECKING:  #225 (line in Coconut source)
                con = _coconut_sentinel  #225 (line in Coconut source)
                acc = _coconut_sentinel  #225 (line in Coconut source)
                s = _coconut_sentinel  #225 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 3) and ((_coconut.len(_coconut_match_args) > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 2) != ("s" in _coconut_match_kwargs)):  #225 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("con")  #225 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("acc")  #225 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2] if _coconut.len(_coconut_match_args) > 2 else _coconut_match_kwargs.pop("s")  #225 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_49  #225 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_50  #225 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_51  #225 (line in Coconut source)
                if not _coconut_match_kwargs:  #225 (line in Coconut source)
                    _coconut_match_check_9 = True  #225 (line in Coconut source)
            if _coconut_match_check_9:  #225 (line in Coconut source)
                if _coconut_match_set_name_con is not _coconut_sentinel:  #225 (line in Coconut source)
                    con = _coconut_match_set_name_con  #225 (line in Coconut source)
                if _coconut_match_set_name_acc is not _coconut_sentinel:  #225 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #225 (line in Coconut source)
                if _coconut_match_set_name_s is not _coconut_sentinel:  #225 (line in Coconut source)
                    s = _coconut_match_set_name_s  #225 (line in Coconut source)
            if _coconut_match_check_9 and not (len(acc) == len(con._fields)):  #225 (line in Coconut source)
                _coconut_match_check_9 = False  #225 (line in Coconut source)

            if _coconut_match_check_9:  #225 (line in Coconut source)

                    if TYPE_CHECKING:  #225 (line in Coconut source)
                        assert len(acc) == len(con._fields)  #225 (line in Coconut source)
                    return [(con(*acc), t) for t in _after(["}",], s)]  #225 (line in Coconut source)

        if not _coconut_match_check_9:  #226 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #226 (line in Coconut source)
            _coconut_match_set_name_con = _coconut_sentinel  #226 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_sentinel  #226 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #226 (line in Coconut source)
            if TYPE_CHECKING:  #226 (line in Coconut source)
                con = _coconut_sentinel  #226 (line in Coconut source)
                acc = _coconut_sentinel  #226 (line in Coconut source)
                s = _coconut_sentinel  #226 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 3) and ((_coconut.len(_coconut_match_args) > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 2) != ("s" in _coconut_match_kwargs)):  #226 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("con")  #226 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("acc")  #226 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[2] if _coconut.len(_coconut_match_args) > 2 else _coconut_match_kwargs.pop("s")  #226 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_52  #226 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_53  #226 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_54  #226 (line in Coconut source)
                if not _coconut_match_kwargs:  #226 (line in Coconut source)
                    _coconut_match_check_9 = True  #226 (line in Coconut source)
            if _coconut_match_check_9:  #226 (line in Coconut source)
                if _coconut_match_set_name_con is not _coconut_sentinel:  #226 (line in Coconut source)
                    con = _coconut_match_set_name_con  #226 (line in Coconut source)
                if _coconut_match_set_name_acc is not _coconut_sentinel:  #226 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #226 (line in Coconut source)
                if _coconut_match_set_name_s is not _coconut_sentinel:  #226 (line in Coconut source)
                    s = _coconut_match_set_name_s  #226 (line in Coconut source)

            if _coconut_match_check_9:  #226 (line in Coconut source)

                    return [r for t in _after(["," if acc else "{", con._fields[len(acc)], "="], s) for x, u in readsPrec(0, t) for r in _read_record(con, acc + (x,), u)]  #226 (line in Coconut source)



        if _coconut_match_check_9 is False:  #222 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_record:', _coconut_match_args)  #222 (line in Coconut source)




if TYPE_CHECKING:  #234 (line in Coconut source)
    @_coconut_tco  #234 (line in Coconut source)
    def _read_constructor(d: int, con: T.Any, rest: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #234 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #234 (line in Coconut source)
else:  #234 (line in Coconut source)
    @_coconut_tco  #234 (line in Coconut source)
    @_coconut_mark_as_match  #235 (line in Coconut source)
    def _read_constructor(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #234 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #234 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #234 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #234 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #234 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #234 (line in Coconut source)
        if not _coconut_match_check_10:  #236 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #236 (line in Coconut source)
            _coconut_match_set_name_con = _coconut_sentinel  #236 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #236 (line in Coconut source)
            if TYPE_CHECKING:  #236 (line in Coconut source)
                con = _coconut_sentinel  #236 (line in Coconut source)
                rest = _coconut_sentinel  #236 (line in Coconut source)
            if (1 <= _coconut.len(_coconut_match_args) <= 3) and ((_coconut.len(_coconut_match_args) > 1) != ("con" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 2) != ("rest" in _coconut_match_kwargs)):  #236 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("con")  #236 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[2] if _coconut.len(_coconut_match_args) > 2 else _coconut_match_kwargs.pop("rest")  #236 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_55  #236 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_56  #236 (line in Coconut source)
                if not _coconut_match_kwargs:  #236 (line in Coconut source)
                    _coconut_match_check_10 = True  #236 (line in Coconut source)
            if _coconut_match_check_10:  #236 (line in Coconut source)
                if _coconut_match_set_name_con is not _coconut_sentinel:  #236 (line in Coconut source)
                    con = _coconut_match_set_name_con  #236 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #236 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #236 (line in Coconut source)
            if _coconut_match_check_10 and not (not con._fields):  #236 (line in Coconut source)
                _coconut_match_check_10 = False  #236 (line in Coconut source)

            if _coconut_match_check_10:  #236 (line in Coconut source)

                    if TYPE_CHECKING:  #236 (line in Coconut source)
                        assert not con._fields  #236 (line in Coconut source)
                    return [(con(), rest),]  #236 (line in Coconut source)

        if not _coconut_match_check_10:  #237 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #237 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #237 (line in Coconut source)
            _coconut_match_set_name_con = _coconut_sentinel  #237 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #237 (line in Coconut source)
            if TYPE_CHECKING:  #237 (line in Coconut source)
                d = _coconut_sentinel  #237 (line in Coconut source)
                con = _coconut_sentinel  #237 (line in Coconut source)
                rest = _coconut_sentinel  #237 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 3) and ((_coconut.len(_coconut_match_args) > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("con" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 2) != ("rest" in _coconut_match_kwargs)):  #237 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("d")  #237 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("con")  #237 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[2] if _coconut.len(_coconut_match_args) > 2 else _coconut_match_kwargs.pop("rest")  #237 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_57  #237 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_58  #237 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_59  #237 (line in Coconut source)
                if not _coconut_match_kwargs:  #237 (line in Coconut source)
                    _coconut_match_check_10 = True  #237 (line in Coconut source)
            if _coconut_match_check_10:  #237 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #237 (line in Coconut source)
                    d = _coconut_match_set_name_d  #237 (line in Coconut source)
                if _coconut_match_set_name_con is not _coconut_sentinel:  #237 (line in Coconut source)
                    con = _coconut_match_set_name_con  #237 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #237 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #237 (line in Coconut source)
            if _coconut_match_check_10 and not (getattr(con, "__record_syntax__", False) and d <= 11):  #237 (line in Coconut source)
                _coconut_match_check_10 = False  #237 (line in Coconut source)

            if _coconut_match_check_10:  #237 (line in Coconut source)

                    if TYPE_CHECKING:  #237 (line in Coconut source)
                        assert getattr(con, "__record_syntax__", False) and d <= 11  #237 (line in Coconut source)
                    return _coconut_tail_call(_read_record, con, (), rest)  #237 (line in Coconut source)

        if not _coconut_match_check_10:  #238 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #238 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #238 (line in Coconut source)
            _coconut_match_set_name_con = _coconut_sentinel  #238 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #238 (line in Coconut source)
            if TYPE_CHECKING:  #238 (line in Coconut source)
                d = _coconut_sentinel  #238 (line in Coconut source)
                con = _coconut_sentinel  #238 (line in Coconut source)
                rest = _coconut_sentinel  #238 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 3) and ((_coconut.len(_coconut_match_args) > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("con" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 2) != ("rest" in _coconut_match_kwargs)):  #238 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("d")  #238 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("con")  #238 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[2] if _coconut.len(_coconut_match_args) > 2 else _coconut_match_kwargs.pop("rest")  #238 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_60  #238 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_61  #238 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_62  #238 (line in Coconut source)
                if not _coconut_match_kwargs:  #238 (line in Coconut source)
                    _coconut_match_check_10 = True  #238 (line in Coconut source)
            if _coconut_match_check_10:  #238 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #238 (line in Coconut source)
                    d = _coconut_match_set_name_d  #238 (line in Coconut source)
                if _coconut_match_set_name_con is not _coconut_sentinel:  #238 (line in Coconut source)
                    con = _coconut_match_set_name_con  #238 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #238 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #238 (line in Coconut source)
            if _coconut_match_check_10 and not (d <= 10):  #238 (line in Coconut source)
                _coconut_match_check_10 = False  #238 (line in Coconut source)

            if _coconut_match_check_10:  #238 (line in Coconut source)

                    if TYPE_CHECKING:  #238 (line in Coconut source)
                        assert d <= 10  #238 (line in Coconut source)
                    return _coconut_tail_call(_read_constructor_args, con, (), rest)  #238 (line in Coconut source)

        if not _coconut_match_check_10:  #239 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #239 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 3:  #239 (line in Coconut source)
                if not _coconut_match_kwargs:  #239 (line in Coconut source)
                    _coconut_match_check_10 = True  #239 (line in Coconut source)

            if _coconut_match_check_10:  #239 (line in Coconut source)

                    return []  #239 (line in Coconut source)



        if _coconut_match_check_10 is False:  #234 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_constructor:', _coconut_match_args)  #234 (line in Coconut source)




if TYPE_CHECKING:  #242 (line in Coconut source)
    @_coconut_tco  #242 (line in Coconut source)
    def _read_token(d: int, token: str, rest: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #242 (line in Coconut source)
        """Read the value that starts with token (with rest after it) at precedence d."""  #242 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #242 (line in Coconut source)
else:  #242 (line in Coconut source)
    @_coconut_tco  #242 (line in Coconut source)
    @_coconut_mark_as_match  #243 (line in Coconut source)
    def _read_token(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #242 (line in Coconut source)
        """Read the value that starts with token (with rest after it) at precedence d."""  #242 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #242 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #242 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #242 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #242 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #242 (line in Coconut source)
        if not _coconut_match_check_11:  #245 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #245 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 3:  #245 (line in Coconut source)
                if _coconut_match_args[1] == "":  #245 (line in Coconut source)
                    if not _coconut_match_kwargs:  #245 (line in Coconut source)
                        _coconut_match_check_11 = True  #245 (line in Coconut source)

            if _coconut_match_check_11:  #245 (line in Coconut source)

                    return []  #245 (line in Coconut source)

        if not _coconut_match_check_11:  #246 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #246 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #246 (line in Coconut source)
            if TYPE_CHECKING:  #246 (line in Coconut source)
                rest = _coconut_sentinel  #246 (line in Coconut source)
            if (2 <= _coconut.len(_coconut_match_args) <= 3) and ((_coconut.len(_coconut_match_args) > 2) != ("rest" in _coconut_match_kwargs)):  #246 (line in Coconut source)
                if _coconut_match_args[1] == "(":  #246 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[2] if _coconut.len(_coconut_match_args) > 2 else _coconut_match_kwargs.pop("rest")  #246 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_63  #246 (line in Coconut source)
                    if not _coconut_match_kwargs:  #246 (line in Coconut source)
                        _coconut_match_check_11 = True  #246 (line in Coconut source)
            if _coconut_match_check_11:  #246 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #246 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #246 (line in Coconut source)

            if _coconut_match_check_11:  #246 (line in Coconut source)

                    return [(items[0] if len(items) == 1 else tuple(items), t) for items, t in _read_items(")", (), rest)]  #246 (line in Coconut source)

        if not _coconut_match_check_11:  #249 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #249 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #249 (line in Coconut source)
            if TYPE_CHECKING:  #249 (line in Coconut source)
                rest = _coconut_sentinel  #249 (line in Coconut source)
            if (2 <= _coconut.len(_coconut_match_args) <= 3) and ((_coconut.len(_coconut_match_args) > 2) != ("rest" in _coconut_match_kwargs)):  #249 (line in Coconut source)
                if _coconut_match_args[1] == "[":  #249 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[2] if _coconut.len(_coconut_match_args) > 2 else _coconut_match_kwargs.pop("rest")  #249 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_64  #249 (line in Coconut source)
                    if not _coconut_match_kwargs:  #249 (line in Coconut source)
                        _coconut_match_check_11 = True  #249 (line in Coconut source)
            if _coconut_match_check_11:  #249 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #249 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #249 (line in Coconut source)

            if _coconut_match_check_11:  #249 (line in Coconut source)

                    return _coconut_tail_call(_read_items, "]", (), rest)  #249 (line in Coconut source)

        if not _coconut_match_check_11:  #250 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #250 (line in Coconut source)
            _coconut_match_set_name_token = _coconut_sentinel  #250 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #250 (line in Coconut source)
            if TYPE_CHECKING:  #250 (line in Coconut source)
                token = _coconut_sentinel  #250 (line in Coconut source)
                rest = _coconut_sentinel  #250 (line in Coconut source)
            if (1 <= _coconut.len(_coconut_match_args) <= 3) and ((_coconut.len(_coconut_match_args) > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 2) != ("rest" in _coconut_match_kwargs)):  #250 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("token")  #250 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[2] if _coconut.len(_coconut_match_args) > 2 else _coconut_match_kwargs.pop("rest")  #250 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_65  #250 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_66  #250 (line in Coconut source)
                if not _coconut_match_kwargs:  #250 (line in Coconut source)
                    _coconut_match_check_11 = True  #250 (line in Coconut source)
            if _coconut_match_check_11:  #250 (line in Coconut source)
                if _coconut_match_set_name_token is not _coconut_sentinel:  #250 (line in Coconut source)
                    token = _coconut_match_set_name_token  #250 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #250 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #250 (line in Coconut source)
            if _coconut_match_check_11 and not (token[0].isdigit()):  #250 (line in Coconut source)
                _coconut_match_check_11 = False  #250 (line in Coconut source)

            if _coconut_match_check_11:  #250 (line in Coconut source)

                    if TYPE_CHECKING:  #250 (line in Coconut source)
                        assert token[0].isdigit()  #250 (line in Coconut source)
                    return [(_read_number_token(token), rest),]  #250 (line in Coconut source)

        if not _coconut_match_check_11:  #251 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #251 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #251 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #251 (line in Coconut source)
            if TYPE_CHECKING:  #251 (line in Coconut source)
                d = _coconut_sentinel  #251 (line in Coconut source)
                rest = _coconut_sentinel  #251 (line in Coconut source)
            if (2 <= _coconut.len(_coconut_match_args) <= 3) and ("d" not in _coconut_match_kwargs) and ((_coconut.len(_coconut_match_args) > 2) != ("rest" in _coconut_match_kwargs)):  #251 (line in Coconut source)
                if _coconut_match_args[1] == "-":  #251 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("d")  #251 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[2] if _coconut.len(_coconut_match_args) > 2 else _coconut_match_kwargs.pop("rest")  #251 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_67  #251 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_68  #251 (line in Coconut source)
                    if not _coconut_match_kwargs:  #251 (line in Coconut source)
                        _coconut_match_check_11 = True  #251 (line in Coconut source)
            if _coconut_match_check_11:  #251 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #251 (line in Coconut source)
                    d = _coconut_match_set_name_d  #251 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #251 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #251 (line in Coconut source)
            if _coconut_match_check_11 and not (d <= 6):  #251 (line in Coconut source)
                _coconut_match_check_11 = False  #251 (line in Coconut source)

            if _coconut_match_check_11:  #251 (line in Coconut source)

                    if TYPE_CHECKING:  #251 (line in Coconut source)
                        assert d <= 6  #251 (line in Coconut source)
                    return [(-x, t) for x, t in _read_atom(7, rest) if (isinstance)(x, (int, float, _Fraction))]  #251 (line in Coconut source)

        if not _coconut_match_check_11:  #252 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #252 (line in Coconut source)
            _coconut_match_set_name_body = _coconut_sentinel  #252 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #252 (line in Coconut source)
            if TYPE_CHECKING:  #252 (line in Coconut source)
                body = _coconut_sentinel  #252 (line in Coconut source)
                rest = _coconut_sentinel  #252 (line in Coconut source)
            if (2 <= _coconut.len(_coconut_match_args) <= 3) and ((_coconut.len(_coconut_match_args) > 2) != ("rest" in _coconut_match_kwargs)):  #252 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith('"')):  #252 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_args[2] if _coconut.len(_coconut_match_args) > 2 else _coconut_match_kwargs.pop("rest")  #252 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[1][1:]  #252 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_69  #252 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_70  #252 (line in Coconut source)
                    if not _coconut_match_kwargs:  #252 (line in Coconut source)
                        _coconut_match_check_11 = True  #252 (line in Coconut source)
            if _coconut_match_check_11:  #252 (line in Coconut source)
                if _coconut_match_set_name_body is not _coconut_sentinel:  #252 (line in Coconut source)
                    body = _coconut_match_set_name_body  #252 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #252 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #252 (line in Coconut source)

            if _coconut_match_check_11:  #252 (line in Coconut source)

                    return [(val, rest) for val, _ in _read_string_body((), body)]  #252 (line in Coconut source)

        if not _coconut_match_check_11:  #253 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #253 (line in Coconut source)
            _coconut_match_set_name_body = _coconut_sentinel  #253 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #253 (line in Coconut source)
            if TYPE_CHECKING:  #253 (line in Coconut source)
                body = _coconut_sentinel  #253 (line in Coconut source)
                rest = _coconut_sentinel  #253 (line in Coconut source)
            if (2 <= _coconut.len(_coconut_match_args) <= 3) and ((_coconut.len(_coconut_match_args) > 2) != ("rest" in _coconut_match_kwargs)):  #253 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith("'")):  #253 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[2] if _coconut.len(_coconut_match_args) > 2 else _coconut_match_kwargs.pop("rest")  #253 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_args[1][1:]  #253 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_71  #253 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_72  #253 (line in Coconut source)
                    if not _coconut_match_kwargs:  #253 (line in Coconut source)
                        _coconut_match_check_11 = True  #253 (line in Coconut source)
            if _coconut_match_check_11:  #253 (line in Coconut source)
                if _coconut_match_set_name_body is not _coconut_sentinel:  #253 (line in Coconut source)
                    body = _coconut_match_set_name_body  #253 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #253 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #253 (line in Coconut source)

            if _coconut_match_check_11:  #253 (line in Coconut source)

                    return [(c, rest) for c, _ in readLitChar(body[:-1])]  #253 (line in Coconut source)

        if not _coconut_match_check_11:  #254 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #254 (line in Coconut source)
            _coconut_match_set_name_token = _coconut_sentinel  #254 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #254 (line in Coconut source)
            if TYPE_CHECKING:  #254 (line in Coconut source)
                token = _coconut_sentinel  #254 (line in Coconut source)
                rest = _coconut_sentinel  #254 (line in Coconut source)
            if (1 <= _coconut.len(_coconut_match_args) <= 3) and ((_coconut.len(_coconut_match_args) > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 2) != ("rest" in _coconut_match_kwargs)):  #254 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("token")  #254 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[2] if _coconut.len(_coconut_match_args) > 2 else _coconut_match_kwargs.pop("rest")  #254 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_73  #254 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_74  #254 (line in Coconut source)
                if not _coconut_match_kwargs:  #254 (line in Coconut source)
                    _coconut_match_check_11 = True  #254 (line in Coconut source)
            if _coconut_match_check_11:  #254 (line in Coconut source)
                _coconut_match_check_11 = False  #254 (line in Coconut source)
                if not _coconut_match_check_11:  #254 (line in Coconut source)
                    if _coconut_match_temp_73 == "True":  #254 (line in Coconut source)
                        _coconut_match_check_11 = True  #254 (line in Coconut source)

                if not _coconut_match_check_11:  #254 (line in Coconut source)
                    if _coconut_match_temp_73 == "False":  #254 (line in Coconut source)
                        _coconut_match_check_11 = True  #254 (line in Coconut source)


            if _coconut_match_check_11:  #254 (line in Coconut source)
                if _coconut_match_set_name_token is not _coconut_sentinel:  #254 (line in Coconut source)
                    token = _coconut_match_set_name_token  #254 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #254 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #254 (line in Coconut source)

            if _coconut_match_check_11:  #254 (line in Coconut source)

                    return [(token == "True", rest),]  #254 (line in Coconut source)

        if not _coconut_match_check_11:  #255 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #255 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #255 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #255 (line in Coconut source)
            if TYPE_CHECKING:  #255 (line in Coconut source)
                d = _coconut_sentinel  #255 (line in Coconut source)
                rest = _coconut_sentinel  #255 (line in Coconut source)
            if (2 <= _coconut.len(_coconut_match_args) <= 3) and ("d" not in _coconut_match_kwargs) and ((_coconut.len(_coconut_match_args) > 2) != ("rest" in _coconut_match_kwargs)):  #255 (line in Coconut source)
                if _coconut_match_args[1] == "fromList":  #255 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("d")  #255 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_args[2] if _coconut.len(_coconut_match_args) > 2 else _coconut_match_kwargs.pop("rest")  #255 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_75  #255 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_76  #255 (line in Coconut source)
                    if not _coconut_match_kwargs:  #255 (line in Coconut source)
                        _coconut_match_check_11 = True  #255 (line in Coconut source)
            if _coconut_match_check_11:  #255 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #255 (line in Coconut source)
                    d = _coconut_match_set_name_d  #255 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #255 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #255 (line in Coconut source)
            if _coconut_match_check_11 and not (d <= 10):  #255 (line in Coconut source)
                _coconut_match_check_11 = False  #255 (line in Coconut source)

            if _coconut_match_check_11:  #255 (line in Coconut source)

                    if TYPE_CHECKING:  #255 (line in Coconut source)
                        assert d <= 10  #255 (line in Coconut source)
                    return [(dict(items) if all(((isinstance)(i, tuple) and len(i) == 2 for i in items)) else set(items), t) for items, t in readsPrec(11, rest) if (isinstance)(items, list)]  #255 (line in Coconut source)

        if not _coconut_match_check_11:  #260 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #260 (line in Coconut source)
            _coconut_match_set_name_token = _coconut_sentinel  #260 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #260 (line in Coconut source)
            if TYPE_CHECKING:  #260 (line in Coconut source)
                token = _coconut_sentinel  #260 (line in Coconut source)
                rest = _coconut_sentinel  #260 (line in Coconut source)
            if (1 <= _coconut.len(_coconut_match_args) <= 3) and ((_coconut.len(_coconut_match_args) > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 2) != ("rest" in _coconut_match_kwargs)):  #260 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("token")  #260 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[2] if _coconut.len(_coconut_match_args) > 2 else _coconut_match_kwargs.pop("rest")  #260 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_77  #260 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_78  #260 (line in Coconut source)
                if not _coconut_match_kwargs:  #260 (line in Coconut source)
                    _coconut_match_check_11 = True  #260 (line in Coconut source)
            if _coconut_match_check_11:  #260 (line in Coconut source)
                _coconut_match_check_11 = False  #260 (line in Coconut source)
                if not _coconut_match_check_11:  #260 (line in Coconut source)
                    if _coconut_match_temp_77 == "NaN":  #260 (line in Coconut source)
                        _coconut_match_check_11 = True  #260 (line in Coconut source)

                if not _coconut_match_check_11:  #260 (line in Coconut source)
                    if _coconut_match_temp_77 == "Infinity":  #260 (line in Coconut source)
                        _coconut_match_check_11 = True  #260 (line in Coconut source)


            if _coconut_match_check_11:  #260 (line in Coconut source)
                if _coconut_match_set_name_token is not _coconut_sentinel:  #260 (line in Coconut source)
                    token = _coconut_match_set_name_token  #260 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #260 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #260 (line in Coconut source)

            if _coconut_match_check_11:  #260 (line in Coconut source)

                    return [(float(token.lower().replace("infinity", "inf")), rest),]  #260 (line in Coconut source)

        if not _coconut_match_check_11:  #261 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #261 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #261 (line in Coconut source)
            _coconut_match_set_name_token = _coconut_sentinel  #261 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #261 (line in Coconut source)
            if TYPE_CHECKING:  #261 (line in Coconut source)
                d = _coconut_sentinel  #261 (line in Coconut source)
                token = _coconut_sentinel  #261 (line in Coconut source)
                rest = _coconut_sentinel  #261 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 3) and ((_coconut.len(_coconut_match_args) > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 2) != ("rest" in _coconut_match_kwargs)):  #261 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("d")  #261 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("token")  #261 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[2] if _coconut.len(_coconut_match_args) > 2 else _coconut_match_kwargs.pop("rest")  #261 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_79  #261 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_80  #261 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_81  #261 (line in Coconut source)
                if not _coconut_match_kwargs:  #261 (line in Coconut source)
                    _coconut_match_check_11 = True  #261 (line in Coconut source)
            if _coconut_match_check_11:  #261 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #261 (line in Coconut source)
                    d = _coconut_match_set_name_d  #261 (line in Coconut source)
                if _coconut_match_set_name_token is not _coconut_sentinel:  #261 (line in Coconut source)
                    token = _coconut_match_set_name_token  #261 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #261 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #261 (line in Coconut source)
            if _coconut_match_check_11 and not (token in readable_constructors):  #261 (line in Coconut source)
                _coconut_match_check_11 = False  #261 (line in Coconut source)

            if _coconut_match_check_11:  #261 (line in Coconut source)

                    if TYPE_CHECKING:  #261 (line in Coconut source)
                        assert token in readable_constructors  #261 (line in Coconut source)
                    return [r for con in readable_constructors[token] for r in _read_constructor(d, con, rest)]  #261 (line in Coconut source)

        if not _coconut_match_check_11:  #264 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #264 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 3:  #264 (line in Coconut source)
                if not _coconut_match_kwargs:  #264 (line in Coconut source)
                    _coconut_match_check_11 = True  #264 (line in Coconut source)

            if _coconut_match_check_11:  #264 (line in Coconut source)

                    return []  #264 (line in Coconut source)



        if _coconut_match_check_11 is False:  #242 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_token:', _coconut_match_args)  #242 (line in Coconut source)




def _read_atom(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #267 (line in Coconut source)
    return [r for token, rest in lex(s) for r in _read_token(d, token, rest)]  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_atom)  #267 (line in Coconut source)


if TYPE_CHECKING:  #271 (line in Coconut source)
    @_coconut_tco  #271 (line in Coconut source)
    def _read_operators(d: int, x: T.Any, t: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #271 (line in Coconut source)
        """Read any operators (%, :+, and infix constructors) that follow x."""  #271 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #271 (line in Coconut source)
else:  #271 (line in Coconut source)
    @_coconut_tco  #271 (line in Coconut source)
    @_coconut_mark_as_match  #272 (line in Coconut source)
    def _read_operators(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #271 (line in Coconut source)
        """Read any operators (%, :+, and infix constructors) that follow x."""  #271 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #271 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #271 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #271 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #271 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #271 (line in Coconut source)
        if not _coconut_match_check_12:  #274 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #274 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #274 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #274 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #274 (line in Coconut source)
            if TYPE_CHECKING:  #274 (line in Coconut source)
                d = _coconut_sentinel  #274 (line in Coconut source)
                x = _coconut_sentinel  #274 (line in Coconut source)
                t = _coconut_sentinel  #274 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 3) and ((_coconut.len(_coconut_match_args) > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 2) != ("t" in _coconut_match_kwargs)):  #274 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("d")  #274 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("x")  #274 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[2] if _coconut.len(_coconut_match_args) > 2 else _coconut_match_kwargs.pop("t")  #274 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_83, int):  #274 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_82  #274 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_83  #274 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_84  #274 (line in Coconut source)
                    if not _coconut_match_kwargs:  #274 (line in Coconut source)
                        _coconut_match_check_12 = True  #274 (line in Coconut source)
            if _coconut_match_check_12:  #274 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #274 (line in Coconut source)
                    d = _coconut_match_set_name_d  #274 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #274 (line in Coconut source)
                    x = _coconut_match_set_name_x  #274 (line in Coconut source)
                if _coconut_match_set_name_t is not _coconut_sentinel:  #274 (line in Coconut source)
                    t = _coconut_match_set_name_t  #274 (line in Coconut source)
            if _coconut_match_check_12 and not (d <= 7 and _after(["%",], t)):  #274 (line in Coconut source)
                _coconut_match_check_12 = False  #274 (line in Coconut source)

            if _coconut_match_check_12:  #274 (line in Coconut source)

                    if TYPE_CHECKING:  #274 (line in Coconut source)
                        assert d <= 7 and _after(["%",], t)  #274 (line in Coconut source)
                    return [(_Fraction(x, y), v) for u in _after(["%",], t) for y, v in _read_atom(8, u) if (isinstance)(y, int)]  #274 (line in Coconut source)

        if not _coconut_match_check_12:  #277 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #277 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #277 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #277 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #277 (line in Coconut source)
            if TYPE_CHECKING:  #277 (line in Coconut source)
                d = _coconut_sentinel  #277 (line in Coconut source)
                x = _coconut_sentinel  #277 (line in Coconut source)
                t = _coconut_sentinel  #277 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 3) and ((_coconut.len(_coconut_match_args) > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 2) != ("t" in _coconut_match_kwargs)):  #277 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("d")  #277 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("x")  #277 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[2] if _coconut.len(_coconut_match_args) > 2 else _coconut_match_kwargs.pop("t")  #277 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_86, (int, float)):  #277 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_85  #277 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_86  #277 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_87  #277 (line in Coconut source)
                    if not _coconut_match_kwargs:  #277 (line in Coconut source)
                        _coconut_match_check_12 = True  #277 (line in Coconut source)
            if _coconut_match_check_12:  #277 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #277 (line in Coconut source)
                    d = _coconut_match_set_name_d  #277 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #277 (line in Coconut source)
                    x = _coconut_match_set_name_x  #277 (line in Coconut source)
                if _coconut_match_set_name_t is not _coconut_sentinel:  #277 (line in Coconut source)
                    t = _coconut_match_set_name_t  #277 (line in Coconut source)
            if _coconut_match_check_12 and not (d <= 6 and _after([":+",], t)):  #277 (line in Coconut source)
                _coconut_match_check_12 = False  #277 (line in Coconut source)

            if _coconut_match_check_12:  #277 (line in Coconut source)

                    if TYPE_CHECKING:  #277 (line in Coconut source)
                        assert d <= 6 and _after([":+",], t)  #277 (line in Coconut source)
                    return [(complex(x, y), v) for u in _after([":+",], t) for y, v in readsPrec(7, u) if (isinstance)(y, (int, float))]  #277 (line in Coconut source)

        if not _coconut_match_check_12:  #280 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #280 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #280 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #280 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #280 (line in Coconut source)
            if TYPE_CHECKING:  #280 (line in Coconut source)
                d = _coconut_sentinel  #280 (line in Coconut source)
                x = _coconut_sentinel  #280 (line in Coconut source)
                t = _coconut_sentinel  #280 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 3) and ((_coconut.len(_coconut_match_args) > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 2) != ("t" in _coconut_match_kwargs)):  #280 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("d")  #280 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("x")  #280 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[2] if _coconut.len(_coconut_match_args) > 2 else _coconut_match_kwargs.pop("t")  #280 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_88  #280 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_89  #280 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_90  #280 (line in Coconut source)
                if not _coconut_match_kwargs:  #280 (line in Coconut source)
                    _coconut_match_check_12 = True  #280 (line in Coconut source)
            if _coconut_match_check_12:  #280 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #280 (line in Coconut source)
                    d = _coconut_match_set_name_d  #280 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #280 (line in Coconut source)
                    x = _coconut_match_set_name_x  #280 (line in Coconut source)
                if _coconut_match_set_name_t is not _coconut_sentinel:  #280 (line in Coconut source)
                    t = _coconut_match_set_name_t  #280 (line in Coconut source)

            if _coconut_match_check_12:  #280 (line in Coconut source)

                    return _coconut_tail_call((_coconut_complex_partial(next, {1: [(x, t),]}, 2, ())), ([(con(x, y), v) for u in after_op for y, v in readsPrec(prec + 1, u)] for op, (prec, con) in readable_infix_constructors.items() if d <= prec for after_op in (_after([op,], t),) if after_op))  #280 (line in Coconut source)



        if _coconut_match_check_12 is False:  #271 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_operators:', _coconut_match_args)  #271 (line in Coconut source)




def readsPrec(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #289 (line in Coconut source)
    """
    readsPrec :: Read a => Int -> ReadS a
    -- d is the operator precedence of the enclosing context (0-11)
    """  #293 (line in Coconut source)
    return ([r for x, t in _read_atom(d, s) for r in _read_operators(d, x, t)] or [(x, v) for t in _after(["(",], s) for x, u in readsPrec(0, t) for v in _after([")",], u)])  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readsPrec)  #289 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def reads(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #300 (line in Coconut source)
    """
    reads :: Read a => ReadS a
    """  #303 (line in Coconut source)
    return _coconut_tail_call(readsPrec, 0, s)  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reads)  #300 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #307 (line in Coconut source)

def readParen(mandatory: bool, g: ReadS[_coconut_typevar_A_1]) -> ReadS[_coconut_typevar_A_1]:  #307 (line in Coconut source)
    """
    readParen :: Bool -> ReadS a -> ReadS a
    -- readParen(True, g) reads what g reads inside of mandatory parentheses,
    --  and readParen(False, g) inside of optional ones
    """  #312 (line in Coconut source)

    def optional(r: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_1, str])]:  #314 (line in Coconut source)
        return list(g(r)) + list(mandatory_(r))  #315 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional, None, {"str": lambda: str, "_coconut": lambda: _coconut, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #314 (line in Coconut source)


    def mandatory_(r: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_1, str])]:  #317 (line in Coconut source)
        return [(x, v) for s in _after(["(",], r) for x, t in optional(s) for v in _after([")",], t)]  #318 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(mandatory_, None, {"str": lambda: str, "_coconut": lambda: _coconut, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #317 (line in Coconut source)


    return mandatory_ if mandatory else optional  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readParen)  #307 (line in Coconut source)


def readList(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]:  #323 (line in Coconut source)
    """
    readList :: Read a => ReadS [a]
    """  #326 (line in Coconut source)
    return [r for r in reads(s) if (isinstance)(r[0], list)]  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readList)  #323 (line in Coconut source)


if TYPE_CHECKING:  #330 (line in Coconut source)
    @_coconut_tco  #330 (line in Coconut source)
    def _convert(x: T.Any, typ: T.Any) -> T.Any:  #330 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #330 (line in Coconut source)
else:  #330 (line in Coconut source)
    @_coconut_tco  #330 (line in Coconut source)
    @_coconut_mark_as_match  #331 (line in Coconut source)
    def _convert(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #330 (line in Coconut source)

        def _coconut_mock_2(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #330 (line in Coconut source)
            if _coconut_match_first_arg is _coconut_sentinel: _coconut_match_first_arg = _coconut_recursive_func_2._coconut_tco_func.__defaults__[0]  # type: ignore  #330 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #330 (line in Coconut source)
        while True:  #330 (line in Coconut source)
            _coconut_match_check_13 = False  # type: _coconut.bool  #330 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #330 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #330 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #330 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #330 (line in Coconut source)
            if not _coconut_match_check_13:  #332 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #332 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #332 (line in Coconut source)
                if TYPE_CHECKING:  #332 (line in Coconut source)
                    x = _coconut_sentinel  #332 (line in Coconut source)
                if (_coconut.len(_coconut_match_args) == 2) and ("x" not in _coconut_match_kwargs):  #332 (line in Coconut source)
                    if _coconut_match_args[1] is None:  #332 (line in Coconut source)
                        _coconut_match_temp_91 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #332 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_91  #332 (line in Coconut source)
                        if not _coconut_match_kwargs:  #332 (line in Coconut source)
                            _coconut_match_check_13 = True  #332 (line in Coconut source)
                if _coconut_match_check_13:  #332 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #332 (line in Coconut source)
                        x = _coconut_match_set_name_x  #332 (line in Coconut source)

                if _coconut_match_check_13:  #332 (line in Coconut source)

                        return x  #332 (line in Coconut source)

            if not _coconut_match_check_13:  #333 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #333 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #333 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_sentinel  #333 (line in Coconut source)
                if TYPE_CHECKING:  #333 (line in Coconut source)
                    x = _coconut_sentinel  #333 (line in Coconut source)
                    typ = _coconut_sentinel  #333 (line in Coconut source)
                if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("typ" in _coconut_match_kwargs)):  #333 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #333 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("typ")  #333 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_92  #333 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_93  #333 (line in Coconut source)
                    if not _coconut_match_kwargs:  #333 (line in Coconut source)
                        _coconut_match_check_13 = True  #333 (line in Coconut source)
                if _coconut_match_check_13:  #333 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #333 (line in Coconut source)
                        x = _coconut_match_set_name_x  #333 (line in Coconut source)
                    if _coconut_match_set_name_typ is not _coconut_sentinel:  #333 (line in Coconut source)
                        typ = _coconut_match_set_name_typ  #333 (line in Coconut source)
                if _coconut_match_check_13 and not (unalias(typ) is not typ):  #333 (line in Coconut source)
                    _coconut_match_check_13 = False  #333 (line in Coconut source)

                if _coconut_match_check_13:  #333 (line in Coconut source)

                        if TYPE_CHECKING:  #333 (line in Coconut source)
                            assert unalias(typ) is not typ  #333 (line in Coconut source)
                        try:  #333 (line in Coconut source)
                            _coconut_tre_check_0 = _convert is _coconut_recursive_func_2  #333 (line in Coconut source)
                        except _coconut.NameError:  #333 (line in Coconut source)
                            _coconut_tre_check_0 = False  #333 (line in Coconut source)
                        if _coconut_tre_check_0:  #333 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2(x, unalias(typ))  #333 (line in Coconut source)
                            continue  #333 (line in Coconut source)
                        else:  #333 (line in Coconut source)
                            return _coconut_tail_call(_convert, x, unalias(typ))  #333 (line in Coconut source)


            if not _coconut_match_check_13:  #334 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #334 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #334 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_sentinel  #334 (line in Coconut source)
                if TYPE_CHECKING:  #334 (line in Coconut source)
                    x = _coconut_sentinel  #334 (line in Coconut source)
                    typ = _coconut_sentinel  #334 (line in Coconut source)
                if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("typ" in _coconut_match_kwargs)):  #334 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #334 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("typ")  #334 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_94, int):  #334 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_94  #334 (line in Coconut source)
                        _coconut_match_set_name_typ = _coconut_match_temp_95  #334 (line in Coconut source)
                        if not _coconut_match_kwargs:  #334 (line in Coconut source)
                            _coconut_match_check_13 = True  #334 (line in Coconut source)
                if _coconut_match_check_13:  #334 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #334 (line in Coconut source)
                        x = _coconut_match_set_name_x  #334 (line in Coconut source)
                    if _coconut_match_set_name_typ is not _coconut_sentinel:  #334 (line in Coconut source)
                        typ = _coconut_match_set_name_typ  #334 (line in Coconut source)
                if _coconut_match_check_13 and not (not (isinstance)(x, bool) and (issubclass)(typ, float)):  #334 (line in Coconut source)
                    _coconut_match_check_13 = False  #334 (line in Coconut source)

                if _coconut_match_check_13:  #334 (line in Coconut source)

                        if TYPE_CHECKING:  #334 (line in Coconut source)
                            assert not (isinstance)(x, bool) and (issubclass)(typ, float)  #334 (line in Coconut source)
                        return float(x)  #334 (line in Coconut source)

            if not _coconut_match_check_13:  #335 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #335 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #335 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_sentinel  #335 (line in Coconut source)
                if TYPE_CHECKING:  #335 (line in Coconut source)
                    x = _coconut_sentinel  #335 (line in Coconut source)
                    typ = _coconut_sentinel  #335 (line in Coconut source)
                if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("typ" in _coconut_match_kwargs)):  #335 (line in Coconut source)
                    _coconut_match_temp_96 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #335 (line in Coconut source)
                    _coconut_match_temp_97 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("typ")  #335 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_96, (int, float)):  #335 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_96  #335 (line in Coconut source)
                        _coconut_match_set_name_typ = _coconut_match_temp_97  #335 (line in Coconut source)
                        if not _coconut_match_kwargs:  #335 (line in Coconut source)
                            _coconut_match_check_13 = True  #335 (line in Coconut source)
                if _coconut_match_check_13:  #335 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #335 (line in Coconut source)
                        x = _coconut_match_set_name_x  #335 (line in Coconut source)
                    if _coconut_match_set_name_typ is not _coconut_sentinel:  #335 (line in Coconut source)
                        typ = _coconut_match_set_name_typ  #335 (line in Coconut source)
                if _coconut_match_check_13 and not (not (isinstance)(x, bool) and (issubclass)(typ, complex)):  #335 (line in Coconut source)
                    _coconut_match_check_13 = False  #335 (line in Coconut source)

                if _coconut_match_check_13:  #335 (line in Coconut source)

                        if TYPE_CHECKING:  #335 (line in Coconut source)
                            assert not (isinstance)(x, bool) and (issubclass)(typ, complex)  #335 (line in Coconut source)
                        return _coconut_tail_call(complex, x)  #335 (line in Coconut source)

            if not _coconut_match_check_13:  #336 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #336 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #336 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_sentinel  #336 (line in Coconut source)
                if TYPE_CHECKING:  #336 (line in Coconut source)
                    x = _coconut_sentinel  #336 (line in Coconut source)
                    typ = _coconut_sentinel  #336 (line in Coconut source)
                if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("typ" in _coconut_match_kwargs)):  #336 (line in Coconut source)
                    _coconut_match_temp_98 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #336 (line in Coconut source)
                    _coconut_match_temp_99 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("typ")  #336 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_98, int):  #336 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_98  #336 (line in Coconut source)
                        _coconut_match_set_name_typ = _coconut_match_temp_99  #336 (line in Coconut source)
                        if not _coconut_match_kwargs:  #336 (line in Coconut source)
                            _coconut_match_check_13 = True  #336 (line in Coconut source)
                if _coconut_match_check_13:  #336 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #336 (line in Coconut source)
                        x = _coconut_match_set_name_x  #336 (line in Coconut source)
                    if _coconut_match_set_name_typ is not _coconut_sentinel:  #336 (line in Coconut source)
                        typ = _coconut_match_set_name_typ  #336 (line in Coconut source)
                if _coconut_match_check_13 and not (not (isinstance)(x, bool) and (issubclass)(typ, _Fraction)):  #336 (line in Coconut source)
                    _coconut_match_check_13 = False  #336 (line in Coconut source)

                if _coconut_match_check_13:  #336 (line in Coconut source)

                        if TYPE_CHECKING:  #336 (line in Coconut source)
                            assert not (isinstance)(x, bool) and (issubclass)(typ, _Fraction)  #336 (line in Coconut source)
                        return _coconut_tail_call(_Fraction, x)  #336 (line in Coconut source)

            if not _coconut_match_check_13:  #337 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #337 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #337 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_sentinel  #337 (line in Coconut source)
                if TYPE_CHECKING:  #337 (line in Coconut source)
                    x = _coconut_sentinel  #337 (line in Coconut source)
                    typ = _coconut_sentinel  #337 (line in Coconut source)
                if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("typ" in _coconut_match_kwargs)):  #337 (line in Coconut source)
                    _coconut_match_temp_100 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #337 (line in Coconut source)
                    _coconut_match_temp_101 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("typ")  #337 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_100, str):  #337 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_100  #337 (line in Coconut source)
                        _coconut_match_set_name_typ = _coconut_match_temp_101  #337 (line in Coconut source)
                        if not _coconut_match_kwargs:  #337 (line in Coconut source)
                            _coconut_match_check_13 = True  #337 (line in Coconut source)
                if _coconut_match_check_13:  #337 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #337 (line in Coconut source)
                        x = _coconut_match_set_name_x  #337 (line in Coconut source)
                    if _coconut_match_set_name_typ is not _coconut_sentinel:  #337 (line in Coconut source)
                        typ = _coconut_match_set_name_typ  #337 (line in Coconut source)
                if _coconut_match_check_13 and not ((issubclass)(typ, str)):  #337 (line in Coconut source)
                    _coconut_match_check_13 = False  #337 (line in Coconut source)

                if _coconut_match_check_13:  #337 (line in Coconut source)

                        if TYPE_CHECKING:  #337 (line in Coconut source)
                            assert (issubclass)(typ, str)  #337 (line in Coconut source)
                        return x  #337 (line in Coconut source)

            if not _coconut_match_check_13:  #338 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #338 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #338 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_sentinel  #338 (line in Coconut source)
                if TYPE_CHECKING:  #338 (line in Coconut source)
                    x = _coconut_sentinel  #338 (line in Coconut source)
                    typ = _coconut_sentinel  #338 (line in Coconut source)
                if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("typ" in _coconut_match_kwargs)):  #338 (line in Coconut source)
                    _coconut_match_temp_102 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #338 (line in Coconut source)
                    _coconut_match_temp_103 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("typ")  #338 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_102  #338 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_103  #338 (line in Coconut source)
                    if not _coconut_match_kwargs:  #338 (line in Coconut source)
                        _coconut_match_check_13 = True  #338 (line in Coconut source)
                if _coconut_match_check_13:  #338 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #338 (line in Coconut source)
                        x = _coconut_match_set_name_x  #338 (line in Coconut source)
                    if _coconut_match_set_name_typ is not _coconut_sentinel:  #338 (line in Coconut source)
                        typ = _coconut_match_set_name_typ  #338 (line in Coconut source)
                if _coconut_match_check_13 and not ((isinstance)(x, typ)):  #338 (line in Coconut source)
                    _coconut_match_check_13 = False  #338 (line in Coconut source)

                if _coconut_match_check_13:  #338 (line in Coconut source)

                        if TYPE_CHECKING:  #338 (line in Coconut source)
                            assert (isinstance)(x, typ)  #338 (line in Coconut source)
                        return x  #338 (line in Coconut source)

            if not _coconut_match_check_13:  #339 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #339 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #339 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_sentinel  #339 (line in Coconut source)
                if TYPE_CHECKING:  #339 (line in Coconut source)
                    x = _coconut_sentinel  #339 (line in Coconut source)
                    typ = _coconut_sentinel  #339 (line in Coconut source)
                if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("typ" in _coconut_match_kwargs)):  #339 (line in Coconut source)
                    _coconut_match_temp_104 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #339 (line in Coconut source)
                    _coconut_match_temp_105 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("typ")  #339 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_104  #339 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_105  #339 (line in Coconut source)
                    if not _coconut_match_kwargs:  #339 (line in Coconut source)
                        _coconut_match_check_13 = True  #339 (line in Coconut source)
                if _coconut_match_check_13:  #339 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #339 (line in Coconut source)
                        x = _coconut_match_set_name_x  #339 (line in Coconut source)
                    if _coconut_match_set_name_typ is not _coconut_sentinel:  #339 (line in Coconut source)
                        typ = _coconut_match_set_name_typ  #339 (line in Coconut source)

                if _coconut_match_check_13:  #339 (line in Coconut source)

                        raise ValueError("Prelude.read: no parse (expected " + typ.__name__ + " but got " + repr(x) + ")")  #340 (line in Coconut source)



            if _coconut_match_check_13 is False:  #330 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _convert:', _coconut_match_args)  #330 (line in Coconut source)
            return None  #330 (line in Coconut source)

    _coconut_recursive_func_2 = _convert  #330 (line in Coconut source)



@_coconut_tco  #343 (line in Coconut source)
def read(s: str, typ: T.Any=None) -> T.Any:  #343 (line in Coconut source)
    """
    read :: Read a => String -> a
    -- read(s) parses s as Haskell syntax (see Read); read(s, T) also
    --  checks that the result is a T, converting numbers if necessary
    --  (e.g. read("1", float) == 1.0)
    """  #349 (line in Coconut source)
    _coconut_case_match_to_0 = [x for x, t in reads(s) if lex(t) == [("", ""),]]  #350 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #351 (line in Coconut source)
    _coconut_match_temp_106 = False  #351 (line in Coconut source)
    _coconut_match_set_name_x = _coconut_sentinel  #351 (line in Coconut source)
    if TYPE_CHECKING:  #351 (line in Coconut source)
        x = _coconut_sentinel  #351 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #351 (line in Coconut source)
        _coconut_match_temp_106 = _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)  #351 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_case_match_to_0[0]  #351 (line in Coconut source)
        _coconut_case_match_check_0 = True  #351 (line in Coconut source)
    if _coconut_case_match_check_0:  #351 (line in Coconut source)
        if _coconut_match_set_name_x is not _coconut_sentinel:  #351 (line in Coconut source)
            x = _coconut_match_set_name_x  #351 (line in Coconut source)
    if _coconut_case_match_check_0 and (_coconut_match_temp_106):  #351 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [x]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #351 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #351 (line in Coconut source)
        return _coconut_tail_call(_convert, x, typ)  #352 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #353 (line in Coconut source)
        _coconut_match_temp_107 = False  #353 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #353 (line in Coconut source)
            _coconut_match_temp_107 = _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)  #353 (line in Coconut source)
            _coconut_case_match_check_0 = True  #353 (line in Coconut source)
        if _coconut_case_match_check_0 and (_coconut_match_temp_107):  #353 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #353 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #353 (line in Coconut source)
            raise ValueError("Prelude.read: no parse")  #354 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #355 (line in Coconut source)
        raise ValueError("Prelude.read: ambiguous parse")  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(read)  #343 (line in Coconut source)


__all__ = ["Read", "ReadS", "lexDigits", "readLitChar", "lexLitChar", "lex", "readsPrec", "reads", "readParen", "readList", "read"]  #359 (line in Coconut source)
