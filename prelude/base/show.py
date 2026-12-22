#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x67cb95bb

# Compiled with Coconut version 3.4.0-post_dev6
# This file was compiled from ../../prelude-source/base/show.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The Show type class: converting values to Haskell syntax.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev6', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)
from decimal import Decimal as _Decimal  #6 (line in Coconut source)
from fractions import Fraction as _Fraction  #7 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #8 (line in Coconut source)
from collections.abc import Set as _Set  #8 (line in Coconut source)
from collections.abc import Iterable as _Iterable  #8 (line in Coconut source)

from prelude.base.instances import defines  #14 (line in Coconut source)
from prelude.base.instances import method  #14 (line in Coconut source)
from prelude.base.classes import Polymorphic  #15 (line in Coconut source)
from prelude.base.classes import Pure  #15 (line in Coconut source)
from prelude.base.classes import Fail  #15 (line in Coconut source)
from prelude.base.classes import Mempty  #15 (line in Coconut source)
from prelude.base.classes import Empty  #15 (line in Coconut source)


class Show(T.Protocol):  #18 (line in Coconut source)
    """
    class Show a where
        showsPrec :: Int -> a -> ShowS
        show :: a -> String
        showList :: [a] -> ShowS
    -- show is overridden by either the __showsPrec__(self, d) method, which
    --  should return a ShowS, or the __show__(self) method, which should
    --  return a String; by default, data types are shown as constructor
    --  applications (e.g. show(Just(-1)) == "Just (-1)"), or in record
    --  syntax if the class sets __record_syntax__ = True (e.g.
    --  show(Sum(1)) == "Sum {getSum = 1}"), and Python's
    --  built-in types are shown in Haskell syntax (e.g. lists as
    --  "[1,2,3]", strs as Haskell string literals, None as "()", dicts as
    --  "fromList [(k,v)]", Fractions as "n % d", and complex numbers as
    --  "re :+ im")
    """  #34 (line in Coconut source)


#: type ShowS = String -> String
if TYPE_CHECKING:  #38 (line in Coconut source)
    ShowS: _coconut.typing.TypeAlias = '_coconut.typing.Callable[[str], str]'  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    ShowS = _coconut_type_alias('ShowS', '_coconut.typing.Callable[[str], str]', _coconut.globals())  #38 (line in Coconut source)



# Literals:

_char_escapes: T.Dict[str, str] = {"\\": "\\\\", "\n": "\\n", "\t": "\\t", "\r": "\\r", "\a": "\\a", "\b": "\\b", "\f": "\\f", "\v": "\\v", "\x00": "\\NUL", "\x7f": "\\DEL"}  #43 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)

_ascii_names: T.Tuple[str, ...] = ("NUL", "SOH", "STX", "ETX", "EOT", "ENQ", "ACK", "BEL", "BS", "HT", "LF", "VT", "FF", "CR", "SO", "SI", "DLE", "DC1", "DC2", "DC3", "DC4", "NAK", "SYN", "ETB", "CAN", "EM", "SUB", "ESC", "FS", "GS", "RS", "US")  #56 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #56 (line in Coconut source)


if TYPE_CHECKING:  #63 (line in Coconut source)
    def _escape_char(c: str) -> str:  #63 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    @_coconut_mark_as_match  #63 (line in Coconut source)
    def _escape_char(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #63 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #63 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #63 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #63 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #63 (line in Coconut source)
        if TYPE_CHECKING:  #63 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #63 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #63 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #63 (line in Coconut source)
        if not _coconut_match_check_0:  #65 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #65 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_sentinel  #65 (line in Coconut source)
            if TYPE_CHECKING:  #65 (line in Coconut source)
                c = _coconut_sentinel  #65 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #65 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_0  #65 (line in Coconut source)
                if not _coconut_match_kwargs:  #65 (line in Coconut source)
                    _coconut_match_check_0 = True  #65 (line in Coconut source)
            if _coconut_match_check_0:  #65 (line in Coconut source)
                if _coconut_match_set_name_c is not _coconut_sentinel:  #65 (line in Coconut source)
                    c = _coconut_match_set_name_c  #65 (line in Coconut source)
            if _coconut_match_check_0 and not (c in _char_escapes):  #65 (line in Coconut source)
                _coconut_match_check_0 = False  #65 (line in Coconut source)

            if _coconut_match_check_0:  #65 (line in Coconut source)

                    if TYPE_CHECKING:  #65 (line in Coconut source)
                        assert c in _char_escapes  #65 (line in Coconut source)
                    return _char_escapes[c]  #65 (line in Coconut source)

        if not _coconut_match_check_0:  #66 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #66 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_sentinel  #66 (line in Coconut source)
            if TYPE_CHECKING:  #66 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #66 (line in Coconut source)
                c = _coconut_sentinel  #66 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #66 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_1  #66 (line in Coconut source)
                if not _coconut_match_kwargs:  #66 (line in Coconut source)
                    _coconut_match_check_0 = True  #66 (line in Coconut source)
            if _coconut_match_check_0:  #66 (line in Coconut source)
                if _coconut_match_set_name_c is not _coconut_sentinel:  #66 (line in Coconut source)
                    c = _coconut_match_set_name_c  #66 (line in Coconut source)
            if _coconut_match_check_0 and not (ord(c) < 32):  #66 (line in Coconut source)
                _coconut_match_check_0 = False  #66 (line in Coconut source)

            if _coconut_match_check_0:  #66 (line in Coconut source)

                    if TYPE_CHECKING:  #66 (line in Coconut source)
                        assert ord(c) < 32  #66 (line in Coconut source)
                    return "\\" + _ascii_names[ord(c)]  #66 (line in Coconut source)

        if not _coconut_match_check_0:  #67 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #67 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_sentinel  #67 (line in Coconut source)
            if TYPE_CHECKING:  #67 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #67 (line in Coconut source)
                c = _coconut_sentinel  #67 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #67 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_2  #67 (line in Coconut source)
                if not _coconut_match_kwargs:  #67 (line in Coconut source)
                    _coconut_match_check_0 = True  #67 (line in Coconut source)
            if _coconut_match_check_0:  #67 (line in Coconut source)
                if _coconut_match_set_name_c is not _coconut_sentinel:  #67 (line in Coconut source)
                    c = _coconut_match_set_name_c  #67 (line in Coconut source)
            if _coconut_match_check_0 and not (ord(c) > 126):  #67 (line in Coconut source)
                _coconut_match_check_0 = False  #67 (line in Coconut source)

            if _coconut_match_check_0:  #67 (line in Coconut source)

                    if TYPE_CHECKING:  #67 (line in Coconut source)
                        assert ord(c) > 126  #67 (line in Coconut source)
                    return "\\" + str(ord(c))  #67 (line in Coconut source)

        if not _coconut_match_check_0:  #68 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #68 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_sentinel  #68 (line in Coconut source)
            if TYPE_CHECKING:  #68 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #68 (line in Coconut source)
                c = _coconut_sentinel  #68 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)):  #68 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #68 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_3  #68 (line in Coconut source)
                if not _coconut_match_kwargs:  #68 (line in Coconut source)
                    _coconut_match_check_0 = True  #68 (line in Coconut source)
            if _coconut_match_check_0:  #68 (line in Coconut source)
                if _coconut_match_set_name_c is not _coconut_sentinel:  #68 (line in Coconut source)
                    c = _coconut_match_set_name_c  #68 (line in Coconut source)

            if _coconut_match_check_0:  #68 (line in Coconut source)

                    return c  #68 (line in Coconut source)



        if _coconut_match_check_0 is False:  #63 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _escape_char:', _coconut_match_args)  #63 (line in Coconut source)




def showLitString(s: str) -> str:  #71 (line in Coconut source)
    """
    The Haskell string literal for s, e.g. showLitString('a"b') == '"a\\"b"'.
    """  #74 (line in Coconut source)

    def go(acc: T.Tuple[str, ...], ic: (_coconut.typing.Tuple[int, str])) -> T.Tuple[str, ...]:  #76 (line in Coconut source)
        i, c = ic  #77 (line in Coconut source)
        escaped = '\\"' if c == '"' else _escape_char(c)  #78 (line in Coconut source)
# a numeric escape followed by a digit needs a \& separator, as does \SO followed by H
        needs_sep = (i > 0 and ((_escape_char(s[i - 1]).lstrip("\\").isdigit() and c.isdigit()) or (s[i - 1] == "\x0e" and c == "H")))  #80 (line in Coconut source)
        return acc + (("\\&" if needs_sep else "") + escaped,)  #85 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, {"T": lambda: T, "str": lambda: str, "_coconut": lambda: _coconut, "int": lambda: int})  #76 (line in Coconut source)


    return '"' + "".join(reduce(go, enumerate(s), ())) + '"'  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showLitString)  #71 (line in Coconut source)


def showLitChar(c: str) -> str:  #90 (line in Coconut source)
    """
    The Haskell character literal for c, e.g. showLitChar("'") == "'\\\\''".
    """  #93 (line in Coconut source)
    return "'" + ("\\'" if c == "'" else _escape_char(c)) + "'"  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showLitChar)  #90 (line in Coconut source)


if TYPE_CHECKING:  #97 (line in Coconut source)
    def showFloat(x: float) -> str:  #97 (line in Coconut source)
        """
    Show a float as Haskell does: in fixed notation for 0.1 <= |x| < 10^7,
    and in scientific notation otherwise (e.g. "1.0e-2", "1.0e7").
    """  #97 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #97 (line in Coconut source)
else:  #97 (line in Coconut source)
    @_coconut_mark_as_match  #97 (line in Coconut source)
    def showFloat(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)
        """
    Show a float as Haskell does: in fixed notation for 0.1 <= |x| < 10^7,
    and in scientific notation otherwise (e.g. "1.0e-2", "1.0e7").
    """  #97 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #97 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #97 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #97 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #97 (line in Coconut source)
        if TYPE_CHECKING:  #97 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #97 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #97 (line in Coconut source)
        if not _coconut_match_check_1:  #103 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #103 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #103 (line in Coconut source)
            if TYPE_CHECKING:  #103 (line in Coconut source)
                x = _coconut_sentinel  #103 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #103 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #103 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #103 (line in Coconut source)
                if not _coconut_match_kwargs:  #103 (line in Coconut source)
                    _coconut_match_check_1 = True  #103 (line in Coconut source)
            if _coconut_match_check_1:  #103 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #103 (line in Coconut source)
                    x = _coconut_match_set_name_x  #103 (line in Coconut source)
            if _coconut_match_check_1 and not (x != x):  #103 (line in Coconut source)
                _coconut_match_check_1 = False  #103 (line in Coconut source)

            if _coconut_match_check_1:  #103 (line in Coconut source)

                    if TYPE_CHECKING:  #103 (line in Coconut source)
                        assert x != x  #103 (line in Coconut source)
                    return "NaN"  #103 (line in Coconut source)

        if not _coconut_match_check_1:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #104 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #104 (line in Coconut source)
            if TYPE_CHECKING:  #104 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #104 (line in Coconut source)
                x = _coconut_sentinel  #104 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #104 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #104 (line in Coconut source)
                if not _coconut_match_kwargs:  #104 (line in Coconut source)
                    _coconut_match_check_1 = True  #104 (line in Coconut source)
            if _coconut_match_check_1:  #104 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #104 (line in Coconut source)
                    x = _coconut_match_set_name_x  #104 (line in Coconut source)
            if _coconut_match_check_1 and not (x == float("inf")):  #104 (line in Coconut source)
                _coconut_match_check_1 = False  #104 (line in Coconut source)

            if _coconut_match_check_1:  #104 (line in Coconut source)

                    if TYPE_CHECKING:  #104 (line in Coconut source)
                        assert x == float("inf")  #104 (line in Coconut source)
                    return "Infinity"  #104 (line in Coconut source)

        if not _coconut_match_check_1:  #105 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #105 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #105 (line in Coconut source)
            if TYPE_CHECKING:  #105 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #105 (line in Coconut source)
                x = _coconut_sentinel  #105 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #105 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #105 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_6  #105 (line in Coconut source)
                if not _coconut_match_kwargs:  #105 (line in Coconut source)
                    _coconut_match_check_1 = True  #105 (line in Coconut source)
            if _coconut_match_check_1:  #105 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #105 (line in Coconut source)
                    x = _coconut_match_set_name_x  #105 (line in Coconut source)
            if _coconut_match_check_1 and not (x == float("-inf")):  #105 (line in Coconut source)
                _coconut_match_check_1 = False  #105 (line in Coconut source)

            if _coconut_match_check_1:  #105 (line in Coconut source)

                    if TYPE_CHECKING:  #105 (line in Coconut source)
                        assert x == float("-inf")  #105 (line in Coconut source)
                    return "-Infinity"  #105 (line in Coconut source)

        if not _coconut_match_check_1:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #106 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #106 (line in Coconut source)
            if TYPE_CHECKING:  #106 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #106 (line in Coconut source)
                x = _coconut_sentinel  #106 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #106 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #106 (line in Coconut source)
                if not _coconut_match_kwargs:  #106 (line in Coconut source)
                    _coconut_match_check_1 = True  #106 (line in Coconut source)
            if _coconut_match_check_1:  #106 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #106 (line in Coconut source)
                    x = _coconut_match_set_name_x  #106 (line in Coconut source)
            if _coconut_match_check_1 and not (x == 0):  #106 (line in Coconut source)
                _coconut_match_check_1 = False  #106 (line in Coconut source)

            if _coconut_match_check_1:  #106 (line in Coconut source)

                    if TYPE_CHECKING:  #106 (line in Coconut source)
                        assert x == 0  #106 (line in Coconut source)
                    return "-0.0" if str(x).startswith("-") else "0.0"  #106 (line in Coconut source)

        if not _coconut_match_check_1:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #107 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #107 (line in Coconut source)
            if TYPE_CHECKING:  #107 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #107 (line in Coconut source)
                x = _coconut_sentinel  #107 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #107 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_8  #107 (line in Coconut source)
                if not _coconut_match_kwargs:  #107 (line in Coconut source)
                    _coconut_match_check_1 = True  #107 (line in Coconut source)
            if _coconut_match_check_1:  #107 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #107 (line in Coconut source)
                    x = _coconut_match_set_name_x  #107 (line in Coconut source)

            if _coconut_match_check_1:  #107 (line in Coconut source)

                    sign = "-" if x < 0 else ""  #108 (line in Coconut source)
                    digits_tuple = _Decimal(repr(abs(x))).normalize().as_tuple()  #109 (line in Coconut source)
                    digits = "".join((str(d) for d in digits_tuple.digits))  #110 (line in Coconut source)
                    exp10 = len(digits) + T.cast(int, digits_tuple.exponent)  # x = 0.digits * 10^exp10  #111 (line in Coconut source)
                    return (sign + (digits[:exp10].ljust(exp10, "0") or "0") + "." + (digits[exp10:] or "0") if 0 <= exp10 <= 7 else sign + digits[0] + "." + (digits[1:] or "0") + "e" + str(exp10 - 1))  #112 (line in Coconut source)


# showsPrec:



        if _coconut_match_check_1 is False:  #97 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def showFloat:', _coconut_match_args)  #97 (line in Coconut source)




def _paren(cond: bool, s: str) -> str:  #121 (line in Coconut source)
    return "(" + s + ")" if cond else s  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_paren)  #121 (line in Coconut source)


def _is_data(x: T.Any) -> bool:  #125 (line in Coconut source)
    return (isinstance)(x, tuple) and type(x) is not tuple and (hasattr)(x, "_fields")  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_data)  #125 (line in Coconut source)


def _show_items(items: _coconut.typing.Iterable[T.Any], open_: str, close: str) -> str:  #129 (line in Coconut source)
    return open_ + ",".join((showPrec(0, x) for x in items)) + close  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_items)  #129 (line in Coconut source)


def _sorted_if_possible(xs: _coconut.typing.Iterable[T.Any], key: _coconut.typing.Callable[[T.Any], T.Any]) -> T.List[T.Any]:  #133 (line in Coconut source)
    """Sort xs by key (as Haskell's Map and Set always are), if the keys are comparable."""  #134 (line in Coconut source)
    try:  #135 (line in Coconut source)
        return sorted(xs, key=key)  #136 (line in Coconut source)
    except TypeError:  #137 (line in Coconut source)
        return list(xs)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted_if_possible)  #133 (line in Coconut source)


if TYPE_CHECKING:  #141 (line in Coconut source)
    @_coconut_tco  #141 (line in Coconut source)
    def showPrec(d: int, x: T.Any) -> str:  #141 (line in Coconut source)
        """
    showPrec(d, x) == showsPrec(d, x)("")
    """  #141 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #141 (line in Coconut source)
else:  #141 (line in Coconut source)
    @_coconut_tco  #141 (line in Coconut source)
    @_coconut_mark_as_match  #144 (line in Coconut source)
    def showPrec(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #141 (line in Coconut source)
        """
    showPrec(d, x) == showsPrec(d, x)("")
    """  #141 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #141 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #141 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #141 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #141 (line in Coconut source)
        if TYPE_CHECKING:  #141 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #141 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #141 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #141 (line in Coconut source)
        if not _coconut_match_check_2:  #146 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #146 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #146 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #146 (line in Coconut source)
            if TYPE_CHECKING:  #146 (line in Coconut source)
                d = _coconut_sentinel  #146 (line in Coconut source)
                x = _coconut_sentinel  #146 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #146 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #146 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #146 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_9  #146 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #146 (line in Coconut source)
                if not _coconut_match_kwargs:  #146 (line in Coconut source)
                    _coconut_match_check_2 = True  #146 (line in Coconut source)
            if _coconut_match_check_2:  #146 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #146 (line in Coconut source)
                    d = _coconut_match_set_name_d  #146 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #146 (line in Coconut source)
                    x = _coconut_match_set_name_x  #146 (line in Coconut source)
            if _coconut_match_check_2 and not ((defines)(x, "__showsPrec__")):  #146 (line in Coconut source)
                _coconut_match_check_2 = False  #146 (line in Coconut source)

            if _coconut_match_check_2:  #146 (line in Coconut source)

                    if TYPE_CHECKING:  #146 (line in Coconut source)
                        assert (defines)(x, "__showsPrec__")  #146 (line in Coconut source)
                    return _coconut_tail_call_of(method(x, "__showsPrec__")(d))("")  #146 (line in Coconut source)

        if not _coconut_match_check_2:  #147 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #147 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #147 (line in Coconut source)
            if TYPE_CHECKING:  #147 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #147 (line in Coconut source)
                x = _coconut_sentinel  #147 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #147 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11  #147 (line in Coconut source)
                if not _coconut_match_kwargs:  #147 (line in Coconut source)
                    _coconut_match_check_2 = True  #147 (line in Coconut source)
            if _coconut_match_check_2:  #147 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #147 (line in Coconut source)
                    x = _coconut_match_set_name_x  #147 (line in Coconut source)
            if _coconut_match_check_2 and not ((defines)(x, "__show__")):  #147 (line in Coconut source)
                _coconut_match_check_2 = False  #147 (line in Coconut source)

            if _coconut_match_check_2:  #147 (line in Coconut source)

                    if TYPE_CHECKING:  #147 (line in Coconut source)
                        assert (defines)(x, "__show__")  #147 (line in Coconut source)
                    return _coconut_tail_call_of(method(x, "__show__"))()  #147 (line in Coconut source)

        if not _coconut_match_check_2:  #148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #148 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #148 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #148 (line in Coconut source)
            if TYPE_CHECKING:  #148 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #148 (line in Coconut source)
                d = _coconut_sentinel  #148 (line in Coconut source)
                x = _coconut_sentinel  #148 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #148 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #148 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #148 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_13, Polymorphic):  #148 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_12  #148 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_13  #148 (line in Coconut source)
                    if not _coconut_match_kwargs:  #148 (line in Coconut source)
                        _coconut_match_check_2 = True  #148 (line in Coconut source)
            if _coconut_match_check_2:  #148 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #148 (line in Coconut source)
                    d = _coconut_match_set_name_d  #148 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #148 (line in Coconut source)
                    x = _coconut_match_set_name_x  #148 (line in Coconut source)

            if _coconut_match_check_2:  #148 (line in Coconut source)

                    return _coconut_tail_call_of(_show_polymorphic)(d, x)  #148 (line in Coconut source)

        if not _coconut_match_check_2:  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #149 (line in Coconut source)
            if TYPE_CHECKING:  #149 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #149 (line in Coconut source)
            if _coconut_match_args_len == 2:  #149 (line in Coconut source)
                if _coconut_match_args[1] is None:  #149 (line in Coconut source)
                    if not _coconut_match_kwargs:  #149 (line in Coconut source)
                        _coconut_match_check_2 = True  #149 (line in Coconut source)

            if _coconut_match_check_2:  #149 (line in Coconut source)

                    return "()"  #149 (line in Coconut source)

        if not _coconut_match_check_2:  #150 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #150 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #150 (line in Coconut source)
            if TYPE_CHECKING:  #150 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #150 (line in Coconut source)
                x = _coconut_sentinel  #150 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #150 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #150 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_14, bool):  #150 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14  #150 (line in Coconut source)
                    if not _coconut_match_kwargs:  #150 (line in Coconut source)
                        _coconut_match_check_2 = True  #150 (line in Coconut source)
            if _coconut_match_check_2:  #150 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #150 (line in Coconut source)
                    x = _coconut_match_set_name_x  #150 (line in Coconut source)

            if _coconut_match_check_2:  #150 (line in Coconut source)

                    return "True" if x else "False"  #150 (line in Coconut source)

        if not _coconut_match_check_2:  #151 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #151 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #151 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #151 (line in Coconut source)
            if TYPE_CHECKING:  #151 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #151 (line in Coconut source)
                d = _coconut_sentinel  #151 (line in Coconut source)
                x = _coconut_sentinel  #151 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #151 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #151 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #151 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_16, int):  #151 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_15  #151 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_16  #151 (line in Coconut source)
                    if not _coconut_match_kwargs:  #151 (line in Coconut source)
                        _coconut_match_check_2 = True  #151 (line in Coconut source)
            if _coconut_match_check_2:  #151 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #151 (line in Coconut source)
                    d = _coconut_match_set_name_d  #151 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #151 (line in Coconut source)
                    x = _coconut_match_set_name_x  #151 (line in Coconut source)

            if _coconut_match_check_2:  #151 (line in Coconut source)

                    return _coconut_tail_call_of(_paren)(d > 6 and x < 0, str(x))  #151 (line in Coconut source)

        if not _coconut_match_check_2:  #152 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #152 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #152 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #152 (line in Coconut source)
            if TYPE_CHECKING:  #152 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #152 (line in Coconut source)
                d = _coconut_sentinel  #152 (line in Coconut source)
                x = _coconut_sentinel  #152 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #152 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #152 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #152 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_18, float):  #152 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_17  #152 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_18  #152 (line in Coconut source)
                    if not _coconut_match_kwargs:  #152 (line in Coconut source)
                        _coconut_match_check_2 = True  #152 (line in Coconut source)
            if _coconut_match_check_2:  #152 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #152 (line in Coconut source)
                    d = _coconut_match_set_name_d  #152 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #152 (line in Coconut source)
                    x = _coconut_match_set_name_x  #152 (line in Coconut source)

            if _coconut_match_check_2:  #152 (line in Coconut source)

                    return _coconut_tail_call_of(_paren)(d > 6 and (x < 0 or str(x).startswith("-")), showFloat(x))  #152 (line in Coconut source)

        if not _coconut_match_check_2:  #153 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #153 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #153 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #153 (line in Coconut source)
            if TYPE_CHECKING:  #153 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #153 (line in Coconut source)
                d = _coconut_sentinel  #153 (line in Coconut source)
                x = _coconut_sentinel  #153 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #153 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #153 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #153 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_20, _Fraction):  #153 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_19  #153 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20  #153 (line in Coconut source)
                    if not _coconut_match_kwargs:  #153 (line in Coconut source)
                        _coconut_match_check_2 = True  #153 (line in Coconut source)
            if _coconut_match_check_2:  #153 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #153 (line in Coconut source)
                    d = _coconut_match_set_name_d  #153 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #153 (line in Coconut source)
                    x = _coconut_match_set_name_x  #153 (line in Coconut source)

            if _coconut_match_check_2:  #153 (line in Coconut source)

                    return _coconut_tail_call_of(_paren)(d > 7, showPrec(8, x.numerator) + " % " + showPrec(8, x.denominator))  #153 (line in Coconut source)

        if not _coconut_match_check_2:  #154 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #154 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #154 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #154 (line in Coconut source)
                d = _coconut_sentinel  #154 (line in Coconut source)
                x = _coconut_sentinel  #154 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #154 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #154 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #154 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_22, complex):  #154 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_21  #154 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_22  #154 (line in Coconut source)
                    if not _coconut_match_kwargs:  #154 (line in Coconut source)
                        _coconut_match_check_2 = True  #154 (line in Coconut source)
            if _coconut_match_check_2:  #154 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #154 (line in Coconut source)
                    d = _coconut_match_set_name_d  #154 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #154 (line in Coconut source)
                    x = _coconut_match_set_name_x  #154 (line in Coconut source)

            if _coconut_match_check_2:  #154 (line in Coconut source)

                    return _coconut_tail_call_of(_paren)(d > 6, showPrec(7, x.real) + " :+ " + showPrec(7, x.imag))  #154 (line in Coconut source)

        if not _coconut_match_check_2:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #155 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #155 (line in Coconut source)
            if TYPE_CHECKING:  #155 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #155 (line in Coconut source)
                x = _coconut_sentinel  #155 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #155 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_23, str):  #155 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_23  #155 (line in Coconut source)
                    if not _coconut_match_kwargs:  #155 (line in Coconut source)
                        _coconut_match_check_2 = True  #155 (line in Coconut source)
            if _coconut_match_check_2:  #155 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #155 (line in Coconut source)
                    x = _coconut_match_set_name_x  #155 (line in Coconut source)

            if _coconut_match_check_2:  #155 (line in Coconut source)

                    return _coconut_tail_call_of(showLitString)(x)  #155 (line in Coconut source)

        if not _coconut_match_check_2:  #156 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #156 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #156 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #156 (line in Coconut source)
            if TYPE_CHECKING:  #156 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #156 (line in Coconut source)
                d = _coconut_sentinel  #156 (line in Coconut source)
                x = _coconut_sentinel  #156 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #156 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #156 (line in Coconut source)
                if (_is_data)(_coconut_match_temp_25):  #156 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_24  #156 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_25  #156 (line in Coconut source)
                    if not _coconut_match_kwargs:  #156 (line in Coconut source)
                        _coconut_match_check_2 = True  #156 (line in Coconut source)
            if _coconut_match_check_2:  #156 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #156 (line in Coconut source)
                    d = _coconut_match_set_name_d  #156 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #156 (line in Coconut source)
                    x = _coconut_match_set_name_x  #156 (line in Coconut source)

            if _coconut_match_check_2:  #156 (line in Coconut source)

                    return _coconut_tail_call_of(_show_data)(d, x)  #156 (line in Coconut source)

        if not _coconut_match_check_2:  #157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #157 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #157 (line in Coconut source)
            if TYPE_CHECKING:  #157 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #157 (line in Coconut source)
                x = _coconut_sentinel  #157 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #157 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_26  #157 (line in Coconut source)
                if not _coconut_match_kwargs:  #157 (line in Coconut source)
                    _coconut_match_check_2 = True  #157 (line in Coconut source)
            if _coconut_match_check_2:  #157 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #157 (line in Coconut source)
                    x = _coconut_match_set_name_x  #157 (line in Coconut source)
            if _coconut_match_check_2 and not ((isinstance)(x, tuple) and len(x) == 1):  #157 (line in Coconut source)
                _coconut_match_check_2 = False  #157 (line in Coconut source)

            if _coconut_match_check_2:  #157 (line in Coconut source)

                    if TYPE_CHECKING:  #157 (line in Coconut source)
                        assert (isinstance)(x, tuple) and len(x) == 1  #157 (line in Coconut source)
                    return "Solo " + showPrec(11, x[0])  #157 (line in Coconut source)

        if not _coconut_match_check_2:  #158 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #158 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #158 (line in Coconut source)
            if TYPE_CHECKING:  #158 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #158 (line in Coconut source)
                x = _coconut_sentinel  #158 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #158 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #158 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_27, tuple):  #158 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_27  #158 (line in Coconut source)
                    if not _coconut_match_kwargs:  #158 (line in Coconut source)
                        _coconut_match_check_2 = True  #158 (line in Coconut source)
            if _coconut_match_check_2:  #158 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #158 (line in Coconut source)
                    x = _coconut_match_set_name_x  #158 (line in Coconut source)

            if _coconut_match_check_2:  #158 (line in Coconut source)

                    return _coconut_tail_call_of(_show_items)(x, "(", ")")  #158 (line in Coconut source)

        if not _coconut_match_check_2:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #159 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #159 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #159 (line in Coconut source)
            if TYPE_CHECKING:  #159 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #159 (line in Coconut source)
                d = _coconut_sentinel  #159 (line in Coconut source)
                x = _coconut_sentinel  #159 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #159 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #159 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_29, _Mapping):  #159 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_28  #159 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_29  #159 (line in Coconut source)
                    if not _coconut_match_kwargs:  #159 (line in Coconut source)
                        _coconut_match_check_2 = True  #159 (line in Coconut source)
            if _coconut_match_check_2:  #159 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #159 (line in Coconut source)
                    d = _coconut_match_set_name_d  #159 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #159 (line in Coconut source)
                    x = _coconut_match_set_name_x  #159 (line in Coconut source)

            if _coconut_match_check_2:  #159 (line in Coconut source)

                    return _coconut_tail_call_of(_paren)(d > 10, "fromList " + _show_items(_sorted_if_possible(x.items(), _coconut.operator.itemgetter((0))), "[", "]"))  #159 (line in Coconut source)

        if not _coconut_match_check_2:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #162 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #162 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #162 (line in Coconut source)
                d = _coconut_sentinel  #162 (line in Coconut source)
                x = _coconut_sentinel  #162 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #162 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #162 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_31, _Set):  #162 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_30  #162 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_31  #162 (line in Coconut source)
                    if not _coconut_match_kwargs:  #162 (line in Coconut source)
                        _coconut_match_check_2 = True  #162 (line in Coconut source)
            if _coconut_match_check_2:  #162 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #162 (line in Coconut source)
                    d = _coconut_match_set_name_d  #162 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #162 (line in Coconut source)
                    x = _coconut_match_set_name_x  #162 (line in Coconut source)

            if _coconut_match_check_2:  #162 (line in Coconut source)

                    return _coconut_tail_call_of(_paren)(d > 10, "fromList " + _show_items(_sorted_if_possible(x, ident), "[", "]"))  #162 (line in Coconut source)

        if not _coconut_match_check_2:  #163 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #163 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #163 (line in Coconut source)
            if TYPE_CHECKING:  #163 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #163 (line in Coconut source)
                x = _coconut_sentinel  #163 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #163 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_32, (bytes, bytearray)):  #163 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_32  #163 (line in Coconut source)
                    if not _coconut_match_kwargs:  #163 (line in Coconut source)
                        _coconut_match_check_2 = True  #163 (line in Coconut source)
            if _coconut_match_check_2:  #163 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #163 (line in Coconut source)
                    x = _coconut_match_set_name_x  #163 (line in Coconut source)

            if _coconut_match_check_2:  #163 (line in Coconut source)

                    return _coconut_tail_call_of(showLitString)(x.decode("latin-1"))  #163 (line in Coconut source)

        if not _coconut_match_check_2:  #164 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #164 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #164 (line in Coconut source)
            if TYPE_CHECKING:  #164 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #164 (line in Coconut source)
                x = _coconut_sentinel  #164 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #164 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_33, _Iterable):  #164 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_33  #164 (line in Coconut source)
                    if not _coconut_match_kwargs:  #164 (line in Coconut source)
                        _coconut_match_check_2 = True  #164 (line in Coconut source)
            if _coconut_match_check_2:  #164 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #164 (line in Coconut source)
                    x = _coconut_match_set_name_x  #164 (line in Coconut source)

            if _coconut_match_check_2:  #164 (line in Coconut source)

                    return _coconut_tail_call_of(_show_items)(x, "[", "]")  #164 (line in Coconut source)

        if not _coconut_match_check_2:  #165 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #165 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #165 (line in Coconut source)
            if TYPE_CHECKING:  #165 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #165 (line in Coconut source)
                x = _coconut_sentinel  #165 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #165 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_34, (OSError, EOFError)):  #165 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_34  #165 (line in Coconut source)
                    if not _coconut_match_kwargs:  #165 (line in Coconut source)
                        _coconut_match_check_2 = True  #165 (line in Coconut source)
            if _coconut_match_check_2:  #165 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #165 (line in Coconut source)
                    x = _coconut_match_set_name_x  #165 (line in Coconut source)

            if _coconut_match_check_2:  #165 (line in Coconut source)

                    from prelude.base.ioerror import _show_ioerror  #166 (line in Coconut source)
                    return _coconut_tail_call_of(_show_ioerror)(x)  #167 (line in Coconut source)

        if not _coconut_match_check_2:  #168 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #168 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #168 (line in Coconut source)
            if TYPE_CHECKING:  #168 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #168 (line in Coconut source)
                x = _coconut_sentinel  #168 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #168 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #168 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_35  #168 (line in Coconut source)
                if not _coconut_match_kwargs:  #168 (line in Coconut source)
                    _coconut_match_check_2 = True  #168 (line in Coconut source)
            if _coconut_match_check_2:  #168 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #168 (line in Coconut source)
                    x = _coconut_match_set_name_x  #168 (line in Coconut source)

            if _coconut_match_check_2:  #168 (line in Coconut source)

                    return repr(x)  #168 (line in Coconut source)



        if _coconut_match_check_2 is False:  #141 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def showPrec:', _coconut_match_args)  #141 (line in Coconut source)




if TYPE_CHECKING:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    def _show_data(d: int, x: T.Any) -> str:  #171 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #171 (line in Coconut source)
else:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    @_coconut_mark_as_match  #172 (line in Coconut source)
    def _show_data(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #171 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #171 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #171 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #171 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #171 (line in Coconut source)
        if TYPE_CHECKING:  #171 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #171 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #171 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #171 (line in Coconut source)
        if not _coconut_match_check_3:  #173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #173 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #173 (line in Coconut source)
            if TYPE_CHECKING:  #173 (line in Coconut source)
                x = _coconut_sentinel  #173 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #173 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #173 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_36  #173 (line in Coconut source)
                if not _coconut_match_kwargs:  #173 (line in Coconut source)
                    _coconut_match_check_3 = True  #173 (line in Coconut source)
            if _coconut_match_check_3:  #173 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #173 (line in Coconut source)
                    x = _coconut_match_set_name_x  #173 (line in Coconut source)
            if _coconut_match_check_3 and not (not tuple.__len__(x)):  #173 (line in Coconut source)
                _coconut_match_check_3 = False  #173 (line in Coconut source)

            if _coconut_match_check_3:  #173 (line in Coconut source)

                    if TYPE_CHECKING:  #173 (line in Coconut source)
                        assert not tuple.__len__(x)  #173 (line in Coconut source)
                    return type(x).__name__  #173 (line in Coconut source)

        if not _coconut_match_check_3:  #174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #174 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #174 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #174 (line in Coconut source)
            if TYPE_CHECKING:  #174 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #174 (line in Coconut source)
                d = _coconut_sentinel  #174 (line in Coconut source)
                x = _coconut_sentinel  #174 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #174 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #174 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_37  #174 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_38  #174 (line in Coconut source)
                if not _coconut_match_kwargs:  #174 (line in Coconut source)
                    _coconut_match_check_3 = True  #174 (line in Coconut source)
            if _coconut_match_check_3:  #174 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #174 (line in Coconut source)
                    d = _coconut_match_set_name_d  #174 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #174 (line in Coconut source)
                    x = _coconut_match_set_name_x  #174 (line in Coconut source)
            if _coconut_match_check_3 and not (getattr(x, "__record_syntax__", False)):  #174 (line in Coconut source)
                _coconut_match_check_3 = False  #174 (line in Coconut source)

            if _coconut_match_check_3:  #174 (line in Coconut source)

                    if TYPE_CHECKING:  #174 (line in Coconut source)
                        assert getattr(x, "__record_syntax__", False)  #174 (line in Coconut source)
                    fields = zip(x._fields, tuple.__iter__(x))  #175 (line in Coconut source)
                    return _coconut_tail_call_of(_paren)(d > 10, type(x).__name__ + " {" + ", ".join(("{_coconut_format_0} = {_coconut_format_1}".format(_coconut_format_0=(k), _coconut_format_1=(showPrec(0, v))) for k, v in fields)) + "}")  #176 (line in Coconut source)

        if not _coconut_match_check_3:  #177 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #177 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #177 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #177 (line in Coconut source)
            if TYPE_CHECKING:  #177 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #177 (line in Coconut source)
                d = _coconut_sentinel  #177 (line in Coconut source)
                x = _coconut_sentinel  #177 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #177 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #177 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #177 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_39  #177 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_40  #177 (line in Coconut source)
                if not _coconut_match_kwargs:  #177 (line in Coconut source)
                    _coconut_match_check_3 = True  #177 (line in Coconut source)
            if _coconut_match_check_3:  #177 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #177 (line in Coconut source)
                    d = _coconut_match_set_name_d  #177 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #177 (line in Coconut source)
                    x = _coconut_match_set_name_x  #177 (line in Coconut source)

            if _coconut_match_check_3:  #177 (line in Coconut source)

                    return _coconut_tail_call_of(_paren)(d > 10, type(x).__name__ + "".join((" " + showPrec(11, f) for f in tuple.__iter__(x))))  #177 (line in Coconut source)



        if _coconut_match_check_3 is False:  #171 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_data:', _coconut_match_args)  #171 (line in Coconut source)




if TYPE_CHECKING:  #180 (line in Coconut source)
    @_coconut_tco  #180 (line in Coconut source)
    def _show_polymorphic(d: int, x: Polymorphic) -> str:  #180 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #180 (line in Coconut source)
else:  #180 (line in Coconut source)
    @_coconut_tco  #180 (line in Coconut source)
    @_coconut_mark_as_match  #181 (line in Coconut source)
    def _show_polymorphic(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #180 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #180 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #180 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #180 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #180 (line in Coconut source)
        if TYPE_CHECKING:  #180 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #180 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #180 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #180 (line in Coconut source)
        if not _coconut_match_check_4:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #182 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #182 (line in Coconut source)
            if TYPE_CHECKING:  #182 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_sentinel  #182 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_sentinel  #182 (line in Coconut source)
                _coconut_match_temp_43 = False  # type: _coconut.bool  #182 (line in Coconut source)
                d = _coconut_sentinel  #182 (line in Coconut source)
                val = _coconut_sentinel  #182 (line in Coconut source)
            if (_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs):  #182 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #182 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1]  #182 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_44  #182 (line in Coconut source)
                _coconut_match_temp_45 = Pure  #182 (line in Coconut source)
                if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_41, _coconut_match_temp_45)):  #182 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut.getattr(_coconut_match_temp_45, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_45, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_45)  #182 (line in Coconut source)
                    if not _coconut_match_kwargs:  #182 (line in Coconut source)
                        _coconut_match_check_4 = True  #182 (line in Coconut source)
            if _coconut_match_check_4:  #182 (line in Coconut source)
                _coconut_match_check_4 = False  #182 (line in Coconut source)
                if not _coconut_match_check_4 and not TYPE_CHECKING:  #182 (line in Coconut source)
                    _coconut_match_set_name_val = _coconut_sentinel  #182 (line in Coconut source)
                    if _coconut_match_temp_42:  #182 (line in Coconut source)
                        if TYPE_CHECKING:  #182 (line in Coconut source)
                            _coconut_match_temp_46 = _coconut_match_temp_41  #182 (line in Coconut source)
                        else:  #182 (line in Coconut source)
                            _coconut_match_temp_46 = _coconut_tuple_getitem(_coconut_match_temp_41, _coconut_all_fields)  #182 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_46) >= 1:  #182 (line in Coconut source)
                            _coconut_match_set_name_val = _coconut_match_temp_46[0]  #182 (line in Coconut source)
                            _coconut_match_temp_47 = (_coconut.len(_coconut_match_temp_46) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_41, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_46) <= _coconut.len(_coconut.getattr(_coconut_match_temp_41, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_41, "_coconut_data_defaults", {}) and _coconut_match_temp_46[i] == _coconut.getattr(_coconut_match_temp_41, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_41, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_41, "__match_args__") else _coconut.len(_coconut_match_temp_46) == 1  #182 (line in Coconut source)
                            if _coconut_match_temp_47:  #182 (line in Coconut source)
                                _coconut_match_check_4 = True  #182 (line in Coconut source)
                    if _coconut_match_check_4:  #182 (line in Coconut source)
                        if _coconut_match_set_name_val is not _coconut_sentinel:  #182 (line in Coconut source)
                            val = _coconut_match_set_name_val  #182 (line in Coconut source)

                if not _coconut_match_check_4:  #182 (line in Coconut source)
                    if not _coconut_match_temp_42:  #182 (line in Coconut source)
                        if TYPE_CHECKING:  #182 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_41, Pure)  #182 (line in Coconut source)
                            _coconut_match_temp_43 = _coconut_self_match(Pure, _coconut_match_temp_41)  #182 (line in Coconut source)
                        else:  #182 (line in Coconut source)
                            _coconut_match_temp_43 = _coconut_self_match(Pure, _coconut_match_temp_41)  #182 (line in Coconut source)
                        _coconut_match_check_4 = True  #182 (line in Coconut source)
                    if _coconut_match_check_4:  #182 (line in Coconut source)
                        _coconut_match_check_4 = False  #182 (line in Coconut source)
                        if not _coconut_match_check_4 and not TYPE_CHECKING:  #182 (line in Coconut source)
                            _coconut_match_set_name_val = _coconut_sentinel  #182 (line in Coconut source)
                            if _coconut_match_temp_43:  #182 (line in Coconut source)
                                _coconut_match_set_name_val = _coconut_match_temp_41  #182 (line in Coconut source)
                                _coconut_match_check_4 = True  #182 (line in Coconut source)
                            if _coconut_match_check_4:  #182 (line in Coconut source)
                                if _coconut_match_set_name_val is not _coconut_sentinel:  #182 (line in Coconut source)
                                    val = _coconut_match_set_name_val  #182 (line in Coconut source)

                        if not _coconut_match_check_4:  #182 (line in Coconut source)
                            _coconut_match_set_name_val = _coconut_sentinel  #182 (line in Coconut source)
                            if not _coconut_match_temp_43:  #182 (line in Coconut source)
                                _coconut_match_temp_48 = _coconut.getattr(Pure, '__match_args__', ())  # type: _coconut.typing.Any  #182 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_48) is not _coconut.tuple:  #182 (line in Coconut source)
                                    raise _coconut.TypeError("Pure.__match_args__ must be a tuple")  #182 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_48) < 1:  #182 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Pure' only supports %s)" % (_coconut.len(_coconut_match_temp_48),))  #182 (line in Coconut source)
                                _coconut_match_temp_49 = _coconut.getattr(_coconut_match_temp_41, _coconut_match_temp_48[0], _coconut_sentinel)  #182 (line in Coconut source)
                                if _coconut_match_temp_49 is not _coconut_sentinel:  #182 (line in Coconut source)
                                    _coconut_match_set_name_val = _coconut_match_temp_49  #182 (line in Coconut source)
                                    _coconut_match_check_4 = True  #182 (line in Coconut source)
                            if _coconut_match_check_4:  #182 (line in Coconut source)
                                if _coconut_match_set_name_val is not _coconut_sentinel:  #182 (line in Coconut source)
                                    val = _coconut_match_set_name_val  #182 (line in Coconut source)




            if _coconut_match_check_4:  #182 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #182 (line in Coconut source)
                    d = _coconut_match_set_name_d  #182 (line in Coconut source)

            if _coconut_match_check_4:  #182 (line in Coconut source)

                    return _coconut_tail_call_of(_paren)(d > 10, "pure " + showPrec(11, val))  #182 (line in Coconut source)

        if not _coconut_match_check_4:  #183 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs_store)) and (_coconut.isinstance(_coconut_match_args[1], Fail)):  #183 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #183 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #183 (line in Coconut source)
                if TYPE_CHECKING:  #183 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #183 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_sentinel  #183 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_sentinel  #183 (line in Coconut source)
                    _coconut_match_temp_52 = False  # type: _coconut.bool  #183 (line in Coconut source)
                    d = _coconut_sentinel  #183 (line in Coconut source)
                    msg = _coconut_sentinel  #183 (line in Coconut source)
                if (_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs):  #183 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #183 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[1]  #183 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_53  #183 (line in Coconut source)
                    _coconut_match_temp_54 = Fail  #183 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_50, _coconut_match_temp_54)):  #183 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut.getattr(_coconut_match_temp_54, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_54, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_54)  #183 (line in Coconut source)
                        if not _coconut_match_kwargs:  #183 (line in Coconut source)
                            _coconut_match_check_4 = True  #183 (line in Coconut source)
                if _coconut_match_check_4:  #183 (line in Coconut source)
                    _coconut_match_check_4 = False  #183 (line in Coconut source)
                    if not _coconut_match_check_4 and not TYPE_CHECKING:  #183 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_sentinel  #183 (line in Coconut source)
                        if _coconut_match_temp_51:  #183 (line in Coconut source)
                            if TYPE_CHECKING:  #183 (line in Coconut source)
                                _coconut_match_temp_55 = _coconut_match_temp_50  #183 (line in Coconut source)
                            else:  #183 (line in Coconut source)
                                _coconut_match_temp_55 = _coconut_tuple_getitem(_coconut_match_temp_50, _coconut_all_fields)  #183 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_55) >= 1:  #183 (line in Coconut source)
                                _coconut_match_set_name_msg = _coconut_match_temp_55[0]  #183 (line in Coconut source)
                                _coconut_match_temp_56 = (_coconut.len(_coconut_match_temp_55) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_50, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_55) <= _coconut.len(_coconut.getattr(_coconut_match_temp_50, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_50, "_coconut_data_defaults", {}) and _coconut_match_temp_55[i] == _coconut.getattr(_coconut_match_temp_50, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_50, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_50, "__match_args__") else _coconut.len(_coconut_match_temp_55) == 1  #183 (line in Coconut source)
                                if _coconut_match_temp_56:  #183 (line in Coconut source)
                                    _coconut_match_check_4 = True  #183 (line in Coconut source)
                        if _coconut_match_check_4:  #183 (line in Coconut source)
                            if _coconut_match_set_name_msg is not _coconut_sentinel:  #183 (line in Coconut source)
                                msg = _coconut_match_set_name_msg  #183 (line in Coconut source)

                    if not _coconut_match_check_4:  #183 (line in Coconut source)
                        if not _coconut_match_temp_51:  #183 (line in Coconut source)
                            if TYPE_CHECKING:  #183 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_50, Fail)  #183 (line in Coconut source)
                                _coconut_match_temp_52 = _coconut_self_match(Fail, _coconut_match_temp_50)  #183 (line in Coconut source)
                            else:  #183 (line in Coconut source)
                                _coconut_match_temp_52 = _coconut_self_match(Fail, _coconut_match_temp_50)  #183 (line in Coconut source)
                            _coconut_match_check_4 = True  #183 (line in Coconut source)
                        if _coconut_match_check_4:  #183 (line in Coconut source)
                            _coconut_match_check_4 = False  #183 (line in Coconut source)
                            if not _coconut_match_check_4 and not TYPE_CHECKING:  #183 (line in Coconut source)
                                _coconut_match_set_name_msg = _coconut_sentinel  #183 (line in Coconut source)
                                if _coconut_match_temp_52:  #183 (line in Coconut source)
                                    _coconut_match_set_name_msg = _coconut_match_temp_50  #183 (line in Coconut source)
                                    _coconut_match_check_4 = True  #183 (line in Coconut source)
                                if _coconut_match_check_4:  #183 (line in Coconut source)
                                    if _coconut_match_set_name_msg is not _coconut_sentinel:  #183 (line in Coconut source)
                                        msg = _coconut_match_set_name_msg  #183 (line in Coconut source)

                            if not _coconut_match_check_4:  #183 (line in Coconut source)
                                _coconut_match_set_name_msg = _coconut_sentinel  #183 (line in Coconut source)
                                if not _coconut_match_temp_52:  #183 (line in Coconut source)
                                    _coconut_match_temp_57 = _coconut.getattr(Fail, '__match_args__', ())  # type: _coconut.typing.Any  #183 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_57) is not _coconut.tuple:  #183 (line in Coconut source)
                                        raise _coconut.TypeError("Fail.__match_args__ must be a tuple")  #183 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_57) < 1:  #183 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Fail' only supports %s)" % (_coconut.len(_coconut_match_temp_57),))  #183 (line in Coconut source)
                                    _coconut_match_temp_58 = _coconut.getattr(_coconut_match_temp_50, _coconut_match_temp_57[0], _coconut_sentinel)  #183 (line in Coconut source)
                                    if _coconut_match_temp_58 is not _coconut_sentinel:  #183 (line in Coconut source)
                                        _coconut_match_set_name_msg = _coconut_match_temp_58  #183 (line in Coconut source)
                                        _coconut_match_check_4 = True  #183 (line in Coconut source)
                                if _coconut_match_check_4:  #183 (line in Coconut source)
                                    if _coconut_match_set_name_msg is not _coconut_sentinel:  #183 (line in Coconut source)
                                        msg = _coconut_match_set_name_msg  #183 (line in Coconut source)




                if _coconut_match_check_4:  #183 (line in Coconut source)
                    if _coconut_match_set_name_d is not _coconut_sentinel:  #183 (line in Coconut source)
                        d = _coconut_match_set_name_d  #183 (line in Coconut source)

            if _coconut_match_check_4:  #183 (line in Coconut source)

                    return _coconut_tail_call_of(_paren)(d > 10, "fail " + showPrec(11, msg))  #183 (line in Coconut source)

        if not _coconut_match_check_4:  #184 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and (_coconut.isinstance(_coconut_match_args[1], Mempty)):  #184 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #184 (line in Coconut source)
                if TYPE_CHECKING:  #184 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #184 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_sentinel  #184 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_sentinel  #184 (line in Coconut source)
                    _coconut_match_temp_61 = False  # type: _coconut.bool  #184 (line in Coconut source)
                if _coconut_match_args_len == 2:  #184 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[1]  #184 (line in Coconut source)
                    _coconut_match_temp_62 = Mempty  #184 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_59, _coconut_match_temp_62)):  #184 (line in Coconut source)
                        _coconut_match_temp_60 = _coconut.getattr(_coconut_match_temp_62, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_62, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_62)  #184 (line in Coconut source)
                        if not _coconut_match_kwargs:  #184 (line in Coconut source)
                            _coconut_match_check_4 = True  #184 (line in Coconut source)
                if _coconut_match_check_4:  #184 (line in Coconut source)
                    _coconut_match_check_4 = False  #184 (line in Coconut source)
                    if not _coconut_match_check_4 and not TYPE_CHECKING:  #184 (line in Coconut source)
                        if _coconut_match_temp_60:  #184 (line in Coconut source)
                            _coconut_match_temp_63 = (_coconut_tuple_len(_coconut_match_temp_59) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_59, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_59) <= _coconut.len(_coconut.getattr(_coconut_match_temp_59, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_59, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_59, i) == _coconut.getattr(_coconut_match_temp_59, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_59, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_59, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_59) == 0  #184 (line in Coconut source)
                            if _coconut_match_temp_63:  #184 (line in Coconut source)
                                _coconut_match_check_4 = True  #184 (line in Coconut source)

                    if not _coconut_match_check_4:  #184 (line in Coconut source)
                        if not _coconut_match_temp_60:  #184 (line in Coconut source)
                            if TYPE_CHECKING:  #184 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_59, Mempty)  #184 (line in Coconut source)
                                _coconut_match_temp_61 = _coconut_self_match(Mempty, _coconut_match_temp_59)  #184 (line in Coconut source)
                            else:  #184 (line in Coconut source)
                                _coconut_match_temp_61 = _coconut_self_match(Mempty, _coconut_match_temp_59)  #184 (line in Coconut source)
                            _coconut_match_check_4 = True  #184 (line in Coconut source)
                        if _coconut_match_check_4:  #184 (line in Coconut source)
                            _coconut_match_check_4 = False  #184 (line in Coconut source)
                            if not _coconut_match_check_4 and not TYPE_CHECKING:  #184 (line in Coconut source)
                                if _coconut_match_temp_61:  #184 (line in Coconut source)
                                    _coconut_match_check_4 = True  #184 (line in Coconut source)

                            if not _coconut_match_check_4:  #184 (line in Coconut source)
                                if not _coconut_match_temp_61:  #184 (line in Coconut source)
                                    _coconut_match_check_4 = True  #184 (line in Coconut source)





            if _coconut_match_check_4:  #184 (line in Coconut source)

                    return "mempty"  #184 (line in Coconut source)

        if not _coconut_match_check_4:  #185 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and (_coconut.isinstance(_coconut_match_args[1], Empty)):  #185 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #185 (line in Coconut source)
                if TYPE_CHECKING:  #185 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #185 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_sentinel  #185 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_sentinel  #185 (line in Coconut source)
                    _coconut_match_temp_66 = False  # type: _coconut.bool  #185 (line in Coconut source)
                if _coconut_match_args_len == 2:  #185 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[1]  #185 (line in Coconut source)
                    _coconut_match_temp_67 = Empty  #185 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_64, _coconut_match_temp_67)):  #185 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut.getattr(_coconut_match_temp_67, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_67)  #185 (line in Coconut source)
                        if not _coconut_match_kwargs:  #185 (line in Coconut source)
                            _coconut_match_check_4 = True  #185 (line in Coconut source)
                if _coconut_match_check_4:  #185 (line in Coconut source)
                    _coconut_match_check_4 = False  #185 (line in Coconut source)
                    if not _coconut_match_check_4 and not TYPE_CHECKING:  #185 (line in Coconut source)
                        if _coconut_match_temp_65:  #185 (line in Coconut source)
                            _coconut_match_temp_68 = (_coconut_tuple_len(_coconut_match_temp_64) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_64, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_64) <= _coconut.len(_coconut.getattr(_coconut_match_temp_64, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_64, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_64, i) == _coconut.getattr(_coconut_match_temp_64, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_64, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_64, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_64) == 0  #185 (line in Coconut source)
                            if _coconut_match_temp_68:  #185 (line in Coconut source)
                                _coconut_match_check_4 = True  #185 (line in Coconut source)

                    if not _coconut_match_check_4:  #185 (line in Coconut source)
                        if not _coconut_match_temp_65:  #185 (line in Coconut source)
                            if TYPE_CHECKING:  #185 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_64, Empty)  #185 (line in Coconut source)
                                _coconut_match_temp_66 = _coconut_self_match(Empty, _coconut_match_temp_64)  #185 (line in Coconut source)
                            else:  #185 (line in Coconut source)
                                _coconut_match_temp_66 = _coconut_self_match(Empty, _coconut_match_temp_64)  #185 (line in Coconut source)
                            _coconut_match_check_4 = True  #185 (line in Coconut source)
                        if _coconut_match_check_4:  #185 (line in Coconut source)
                            _coconut_match_check_4 = False  #185 (line in Coconut source)
                            if not _coconut_match_check_4 and not TYPE_CHECKING:  #185 (line in Coconut source)
                                if _coconut_match_temp_66:  #185 (line in Coconut source)
                                    _coconut_match_check_4 = True  #185 (line in Coconut source)

                            if not _coconut_match_check_4:  #185 (line in Coconut source)
                                if not _coconut_match_temp_66:  #185 (line in Coconut source)
                                    _coconut_match_check_4 = True  #185 (line in Coconut source)





            if _coconut_match_check_4:  #185 (line in Coconut source)

                    return "empty"  #185 (line in Coconut source)

        if not _coconut_match_check_4:  #186 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #186 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #186 (line in Coconut source)
            if TYPE_CHECKING:  #186 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #186 (line in Coconut source)
                x = _coconut_sentinel  #186 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #186 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #186 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_69  #186 (line in Coconut source)
                if not _coconut_match_kwargs:  #186 (line in Coconut source)
                    _coconut_match_check_4 = True  #186 (line in Coconut source)
            if _coconut_match_check_4:  #186 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #186 (line in Coconut source)
                    x = _coconut_match_set_name_x  #186 (line in Coconut source)

            if _coconut_match_check_4:  #186 (line in Coconut source)

                    return repr(x)  #186 (line in Coconut source)



        if _coconut_match_check_4 is False:  #180 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_polymorphic:', _coconut_match_args)  #180 (line in Coconut source)




def showsPrec(d: int, x: T.Any) -> ShowS:  #189 (line in Coconut source)
    """
    showsPrec :: Show a => Int -> a -> ShowS
    -- d is the operator precedence of the enclosing context (0-11), which
    --  decides whether x needs parentheses (function application is 10)
    """  #194 (line in Coconut source)
    return lambda s: showPrec(d, x) + s  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showsPrec)  #189 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def show(x: T.Any) -> str:  #198 (line in Coconut source)
    """
    show :: Show a => a -> String
    -- show gives Haskell syntax, e.g. show(Just([1, 2])) == "Just [1,2]"
    --  (see repr for Python syntax)
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(showPrec)(0, x)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(show)  #198 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def shows(x: T.Any) -> ShowS:  #207 (line in Coconut source)
    """
    shows :: Show a => a -> ShowS
    """  #210 (line in Coconut source)
    return _coconut_tail_call_of(showsPrec)(0, x)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shows)  #207 (line in Coconut source)


if TYPE_CHECKING:  #214 (line in Coconut source)
    @_coconut_tco  #214 (line in Coconut source)
    def showList(xs: _coconut.typing.Iterable[T.Any]) -> ShowS:  #214 (line in Coconut source)
        """
    showList :: Show a => [a] -> ShowS
    -- a list of Chars (a str) is shown as a string, as in Haskell
    """  #214 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #214 (line in Coconut source)
else:  #214 (line in Coconut source)
    @_coconut_tco  #214 (line in Coconut source)
    @_coconut_mark_as_match  #218 (line in Coconut source)
    def showList(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #214 (line in Coconut source)
        """
    showList :: Show a => [a] -> ShowS
    -- a list of Chars (a str) is shown as a string, as in Haskell
    """  #214 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #214 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #214 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #214 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #214 (line in Coconut source)
        if TYPE_CHECKING:  #214 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #214 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #214 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #214 (line in Coconut source)
        if not _coconut_match_check_5:  #220 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #220 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #220 (line in Coconut source)
            if TYPE_CHECKING:  #220 (line in Coconut source)
                xs = _coconut_sentinel  #220 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #220 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #220 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_70, str):  #220 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_70  #220 (line in Coconut source)
                    if not _coconut_match_kwargs:  #220 (line in Coconut source)
                        _coconut_match_check_5 = True  #220 (line in Coconut source)
            if _coconut_match_check_5:  #220 (line in Coconut source)
                if _coconut_match_set_name_xs is not _coconut_sentinel:  #220 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #220 (line in Coconut source)

            if _coconut_match_check_5:  #220 (line in Coconut source)

                    return _coconut_tail_call_of(shows)(xs)  #220 (line in Coconut source)

        if not _coconut_match_check_5:  #221 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #221 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #221 (line in Coconut source)
            if TYPE_CHECKING:  #221 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #221 (line in Coconut source)
                xs = _coconut_sentinel  #221 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #221 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #221 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_71  #221 (line in Coconut source)
                if not _coconut_match_kwargs:  #221 (line in Coconut source)
                    _coconut_match_check_5 = True  #221 (line in Coconut source)
            if _coconut_match_check_5:  #221 (line in Coconut source)
                if _coconut_match_set_name_xs is not _coconut_sentinel:  #221 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #221 (line in Coconut source)

            if _coconut_match_check_5:  #221 (line in Coconut source)

                    return lambda s: _show_items(xs, "[", "]") + s  #221 (line in Coconut source)



        if _coconut_match_check_5 is False:  #214 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def showList:', _coconut_match_args)  #214 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #224 (line in Coconut source)

def showListWith(showx: _coconut.typing.Callable[[_coconut_typevar_A_0], ShowS], xs: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> ShowS:  #224 (line in Coconut source)
    """
    import Text.Show
    showListWith :: (a -> ShowS) -> [a] -> ShowS
    """  #228 (line in Coconut source)
    return lambda s: "[" + ",".join((showx(x)("") for x in xs)) + "]" + s  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showListWith)  #224 (line in Coconut source)


def showString(x: str) -> ShowS:  #232 (line in Coconut source)
    """
    showString :: String -> ShowS
    """  #235 (line in Coconut source)
    return lambda s: x + s  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showString)  #232 (line in Coconut source)


def showChar(c: str) -> ShowS:  #239 (line in Coconut source)
    """
    showChar :: Char -> ShowS
    """  #242 (line in Coconut source)
    return lambda s: c + s  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showChar)  #239 (line in Coconut source)


def showParen(parens: bool, showFunc: ShowS) -> ShowS:  #246 (line in Coconut source)
    """
    showParen :: Bool -> ShowS -> ShowS
    """  #249 (line in Coconut source)
    return lambda s: "(" + showFunc(")" + s) if parens else showFunc(s)  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showParen)  #246 (line in Coconut source)


def showSpace(s: str) -> str:  #253 (line in Coconut source)
    """
    import GHC.Show
    showSpace :: ShowS
    """  #257 (line in Coconut source)
    return " " + s  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showSpace)  #253 (line in Coconut source)


__all__ = ["Show", "ShowS", "showLitString", "showLitChar", "showFloat", "showPrec", "showsPrec", "show", "shows", "showList", "showListWith", "showString", "showChar", "showParen", "showSpace"]  #261 (line in Coconut source)
