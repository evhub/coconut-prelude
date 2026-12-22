#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6629f5d0

# Compiled with Coconut version 3.4.0-post_dev17
# This file was compiled from ../../prelude-source/base/show.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The Show type class: converting values to Haskell syntax.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev17', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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

_char_escapes: T.Dict[str, str] = {  #43 (line in Coconut source)
    "\\": "\\\\",  #44 (line in Coconut source)
    "\n": "\\n",  #45 (line in Coconut source)
    "\t": "\\t",  #46 (line in Coconut source)
    "\r": "\\r",  #47 (line in Coconut source)
    "\a": "\\a",  #48 (line in Coconut source)
    "\b": "\\b",  #49 (line in Coconut source)
    "\f": "\\f",  #50 (line in Coconut source)
    "\v": "\\v",  #51 (line in Coconut source)
    "\x00": "\\NUL",  #52 (line in Coconut source)
    "\x7f": "\\DEL"}  #53 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)

_ascii_names: T.Tuple[str, ...] = (  #56 (line in Coconut source)
    "NUL", "SOH", "STX", "ETX", "EOT", "ENQ", "ACK", "BEL", "BS", "HT", "LF", "VT",  #57 (line in Coconut source)
    "FF", "CR", "SO", "SI", "DLE", "DC1", "DC2", "DC3", "DC4", "NAK", "SYN", "ETB",  #58 (line in Coconut source)
    "CAN", "EM", "SUB", "ESC", "FS", "GS", "RS", "US")  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #56 (line in Coconut source)


if TYPE_CHECKING:  #63 (line in Coconut source)
    def _escape_char(c: str) -> str:  #63 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    @_coconut_match_params('0 c', {"c": 'str', "return": 'str'})  #63 (line in Coconut source)
    def _escape_char(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #63 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #63 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #63 (line in Coconut source)

        if TYPE_CHECKING:  #63 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #63 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #63 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #63 (line in Coconut source)
        if not _coconut_match_check_0:  #65 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #65 (line in Coconut source)
            if TYPE_CHECKING:  #65 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #65 (line in Coconut source)
                c = _coconut_sentinel  #65 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #65 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_0  #65 (line in Coconut source)
                if not _coconut_match_kwargs:  #65 (line in Coconut source)
                    _coconut_match_check_0 = True  #65 (line in Coconut source)
            if _coconut_match_check_0:  #65 (line in Coconut source)
                c = _coconut_match_set_name_c  #65 (line in Coconut source)
                if c in _char_escapes:  #65 (line in Coconut source)

                    return _char_escapes[c]  #65 (line in Coconut source)
                else:  #65 (line in Coconut source)
                    _coconut_match_check_0 = False  #65 (line in Coconut source)

        if not _coconut_match_check_0:  #66 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #66 (line in Coconut source)
            if TYPE_CHECKING:  #66 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #66 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #66 (line in Coconut source)
                c = _coconut_sentinel  #66 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #66 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_1  #66 (line in Coconut source)
                if not _coconut_match_kwargs:  #66 (line in Coconut source)
                    _coconut_match_check_0 = True  #66 (line in Coconut source)
            if _coconut_match_check_0:  #66 (line in Coconut source)
                c = _coconut_match_set_name_c  #66 (line in Coconut source)
                if ord(c) < 32:  #66 (line in Coconut source)

                    return "\\" + _ascii_names[ord(c)]  #66 (line in Coconut source)
                else:  #66 (line in Coconut source)
                    _coconut_match_check_0 = False  #66 (line in Coconut source)

        if not _coconut_match_check_0:  #67 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #67 (line in Coconut source)
            if TYPE_CHECKING:  #67 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #67 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #67 (line in Coconut source)
                c = _coconut_sentinel  #67 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #67 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_2  #67 (line in Coconut source)
                if not _coconut_match_kwargs:  #67 (line in Coconut source)
                    _coconut_match_check_0 = True  #67 (line in Coconut source)
            if _coconut_match_check_0:  #67 (line in Coconut source)
                c = _coconut_match_set_name_c  #67 (line in Coconut source)
                if ord(c) > 126:  #67 (line in Coconut source)

                    return "\\" + str(ord(c))  #67 (line in Coconut source)
                else:  #67 (line in Coconut source)
                    _coconut_match_check_0 = False  #67 (line in Coconut source)

        if not _coconut_match_check_0:  #68 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #68 (line in Coconut source)
            if TYPE_CHECKING:  #68 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #68 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #68 (line in Coconut source)
                c = _coconut_sentinel  #68 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)):  #68 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #68 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_3  #68 (line in Coconut source)
                if not _coconut_match_kwargs:  #68 (line in Coconut source)
                    _coconut_match_check_0 = True  #68 (line in Coconut source)
            if _coconut_match_check_0:  #68 (line in Coconut source)
                c = _coconut_match_set_name_c  #68 (line in Coconut source)

                return c  #68 (line in Coconut source)



        if _coconut_match_check_0 is False:  #63 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _escape_char:', _coconut_match_args)  #63 (line in Coconut source)




def showLitString(s: str) -> str:  #71 (line in Coconut source)
    """
    The Haskell string literal for s, e.g. showLitString('a"b') == '"a\\"b"'.
    """  #74 (line in Coconut source)
    return '"' + "".join(  #75 (line in Coconut source)
        ((r"\&" if _runs_on(before, c) else "") + ('\\"' if c == '"' else _escape_char(c))  #76 (line in Coconut source)
        for before, c in zip(" " + s, s))  #77 (line in Coconut source)
        ) + '"'  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showLitString)  #71 (line in Coconut source)


def _runs_on(before: str, c: str) -> bool:  #81 (line in Coconut source)
    """Whether c would be taken as part of the escape before it (as a digit of a number, or the H of \\SOH)."""  #82 (line in Coconut source)
    return before > "\x7f" and c in "0123456789" or before == "\x0e" and c == "H"  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_runs_on)  #81 (line in Coconut source)


def showLitChar(c: str) -> str:  #86 (line in Coconut source)
    """
    The Haskell character literal for c, e.g. showLitChar("'") == "'\\\\''".
    """  #89 (line in Coconut source)
    return "'" + ("\\'" if c == "'" else _escape_char(c)) + "'"  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showLitChar)  #86 (line in Coconut source)


if TYPE_CHECKING:  #93 (line in Coconut source)
    def showFloat(x: float) -> str:  #93 (line in Coconut source)
        """
    Show a float as Haskell does: in fixed notation for 0.1 <= |x| < 10^7,
    and in scientific notation otherwise (e.g. "1.0e-2", "1.0e7").
    """  #93 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #93 (line in Coconut source)
else:  #93 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'float', "return": 'str'})  #93 (line in Coconut source)
    def showFloat(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #93 (line in Coconut source)
        """
    Show a float as Haskell does: in fixed notation for 0.1 <= |x| < 10^7,
    and in scientific notation otherwise (e.g. "1.0e-2", "1.0e7").
    """  #93 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #93 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #93 (line in Coconut source)

        if TYPE_CHECKING:  #93 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #93 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #93 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #93 (line in Coconut source)
        if not _coconut_match_check_1:  #99 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #99 (line in Coconut source)
            if TYPE_CHECKING:  #99 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #99 (line in Coconut source)
                x = _coconut_sentinel  #99 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #99 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #99 (line in Coconut source)
                if not _coconut_match_kwargs:  #99 (line in Coconut source)
                    _coconut_match_check_1 = True  #99 (line in Coconut source)
            if _coconut_match_check_1:  #99 (line in Coconut source)
                x = _coconut_match_set_name_x  #99 (line in Coconut source)
                if x != x:  #99 (line in Coconut source)

                    return "NaN"  #99 (line in Coconut source)
                else:  #99 (line in Coconut source)
                    _coconut_match_check_1 = False  #99 (line in Coconut source)

        if not _coconut_match_check_1:  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #100 (line in Coconut source)
            if TYPE_CHECKING:  #100 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #100 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #100 (line in Coconut source)
                x = _coconut_sentinel  #100 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #100 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #100 (line in Coconut source)
                if not _coconut_match_kwargs:  #100 (line in Coconut source)
                    _coconut_match_check_1 = True  #100 (line in Coconut source)
            if _coconut_match_check_1:  #100 (line in Coconut source)
                x = _coconut_match_set_name_x  #100 (line in Coconut source)
                if x == float("inf"):  #100 (line in Coconut source)

                    return "Infinity"  #100 (line in Coconut source)
                else:  #100 (line in Coconut source)
                    _coconut_match_check_1 = False  #100 (line in Coconut source)

        if not _coconut_match_check_1:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #101 (line in Coconut source)
            if TYPE_CHECKING:  #101 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #101 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #101 (line in Coconut source)
                x = _coconut_sentinel  #101 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #101 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_6  #101 (line in Coconut source)
                if not _coconut_match_kwargs:  #101 (line in Coconut source)
                    _coconut_match_check_1 = True  #101 (line in Coconut source)
            if _coconut_match_check_1:  #101 (line in Coconut source)
                x = _coconut_match_set_name_x  #101 (line in Coconut source)
                if x == float("-inf"):  #101 (line in Coconut source)

                    return "-Infinity"  #101 (line in Coconut source)
                else:  #101 (line in Coconut source)
                    _coconut_match_check_1 = False  #101 (line in Coconut source)

        if not _coconut_match_check_1:  #102 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #102 (line in Coconut source)
            if TYPE_CHECKING:  #102 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #102 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #102 (line in Coconut source)
                x = _coconut_sentinel  #102 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #102 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #102 (line in Coconut source)
                if not _coconut_match_kwargs:  #102 (line in Coconut source)
                    _coconut_match_check_1 = True  #102 (line in Coconut source)
            if _coconut_match_check_1:  #102 (line in Coconut source)
                x = _coconut_match_set_name_x  #102 (line in Coconut source)
                if x == 0:  #102 (line in Coconut source)

                    return "-0.0" if str(x).startswith("-") else "0.0"  #102 (line in Coconut source)
                else:  #102 (line in Coconut source)
                    _coconut_match_check_1 = False  #102 (line in Coconut source)

        if not _coconut_match_check_1:  #103 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #103 (line in Coconut source)
            if TYPE_CHECKING:  #103 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #103 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #103 (line in Coconut source)
                x = _coconut_sentinel  #103 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #103 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #103 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_8  #103 (line in Coconut source)
                if not _coconut_match_kwargs:  #103 (line in Coconut source)
                    _coconut_match_check_1 = True  #103 (line in Coconut source)
            if _coconut_match_check_1:  #103 (line in Coconut source)
                x = _coconut_match_set_name_x  #103 (line in Coconut source)

                sign = "-" if x < 0 else ""  #104 (line in Coconut source)
                digits_tuple = _Decimal(repr(abs(x))).normalize().as_tuple()  #105 (line in Coconut source)
                digits = "".join((str(d) for d in digits_tuple.digits))  #106 (line in Coconut source)
                exp10 = len(digits) + T.cast(int, digits_tuple.exponent)  # x = 0.digits * 10^exp10  #107 (line in Coconut source)
                return (  #108 (line in Coconut source)
                    sign + (digits[:exp10].ljust(exp10, "0") or "0") + "." + (digits[exp10:] or "0") if 0 <= exp10 <= 7  #109 (line in Coconut source)
                    else sign + digits[0] + "." + (digits[1:] or "0") + "e" + str(exp10 - 1))  #110 (line in Coconut source)


# showsPrec:



        if _coconut_match_check_1 is False:  #93 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def showFloat:', _coconut_match_args)  #93 (line in Coconut source)




def _paren(cond: bool, s: str) -> str:  #117 (line in Coconut source)
    return "(" + s + ")" if cond else s  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_paren)  #117 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def _is_data(x: T.Any) -> bool:  #121 (line in Coconut source)
    if TYPE_CHECKING:  #122 (line in Coconut source)
        return (isinstance)(x, tuple) and type(x) is not tuple and (hasattr)(x, "_fields")  #122 (line in Coconut source)
    else:  #122 (line in Coconut source)
        _coconut_tail_operand_0 = (isinstance)(x, tuple)  #122 (line in Coconut source)
        if not _coconut_tail_operand_0:  #122 (line in Coconut source)
            return _coconut_tail_operand_0  #122 (line in Coconut source)
        if not (type(x) is not tuple):  #122 (line in Coconut source)
            return False  #122 (line in Coconut source)
        return _coconut_tail_call_of((hasattr))(x, "_fields")  #122 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_data)  #121 (line in Coconut source)


def _show_items(items: _coconut.typing.Iterable[T.Any], open_: str, close: str) -> str:  #125 (line in Coconut source)
    return open_ + ",".join((showPrec(0, x) for x in items)) + close  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_items)  #125 (line in Coconut source)


def _sorted_if_possible(xs: _coconut.typing.Iterable[T.Any], key: _coconut.typing.Callable[[T.Any], T.Any]) -> T.List[T.Any]:  #129 (line in Coconut source)
    """Sort xs by key (as Haskell's Map and Set always are), if the keys are comparable."""  #130 (line in Coconut source)
    try:  #131 (line in Coconut source)
        return sorted(xs, key=key)  #132 (line in Coconut source)
    except TypeError:  #133 (line in Coconut source)
        return list(xs)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted_if_possible)  #129 (line in Coconut source)


if TYPE_CHECKING:  #137 (line in Coconut source)
    @_coconut_tco  #137 (line in Coconut source)
    def showPrec(d: int, x: T.Any) -> str:  #137 (line in Coconut source)
        """
    showPrec(d, x) == showsPrec(d, x)("")
    """  #137 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #137 (line in Coconut source)
else:  #137 (line in Coconut source)
    @_coconut_tco  #137 (line in Coconut source)
    @_coconut_match_params('0 d, x', {"d": 'int', "x": 'T.Any', "return": 'str'})  #140 (line in Coconut source)
    def showPrec(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #137 (line in Coconut source)
        """
    showPrec(d, x) == showsPrec(d, x)("")
    """  #137 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #137 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #137 (line in Coconut source)

        if TYPE_CHECKING:  #137 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #137 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #137 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #137 (line in Coconut source)
        if not _coconut_match_check_2:  #142 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #142 (line in Coconut source)
            if TYPE_CHECKING:  #142 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #142 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #142 (line in Coconut source)
                d = _coconut_sentinel  #142 (line in Coconut source)
                x = _coconut_sentinel  #142 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #142 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #142 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_9  #142 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #142 (line in Coconut source)
                if not _coconut_match_kwargs:  #142 (line in Coconut source)
                    _coconut_match_check_2 = True  #142 (line in Coconut source)
            if _coconut_match_check_2:  #142 (line in Coconut source)
                d = _coconut_match_set_name_d  #142 (line in Coconut source)
                x = _coconut_match_set_name_x  #142 (line in Coconut source)
                if (defines)(x, "__showsPrec__"):  #142 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__showsPrec__")(d))("")  #142 (line in Coconut source)
                else:  #142 (line in Coconut source)
                    _coconut_match_check_2 = False  #142 (line in Coconut source)

        if not _coconut_match_check_2:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #143 (line in Coconut source)
            if TYPE_CHECKING:  #143 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #143 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #143 (line in Coconut source)
                x = _coconut_sentinel  #143 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #143 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11  #143 (line in Coconut source)
                if not _coconut_match_kwargs:  #143 (line in Coconut source)
                    _coconut_match_check_2 = True  #143 (line in Coconut source)
            if _coconut_match_check_2:  #143 (line in Coconut source)
                x = _coconut_match_set_name_x  #143 (line in Coconut source)
                if (defines)(x, "__show__"):  #143 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__show__"))()  #143 (line in Coconut source)
                else:  #143 (line in Coconut source)
                    _coconut_match_check_2 = False  #143 (line in Coconut source)

        if not _coconut_match_check_2:  #144 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #144 (line in Coconut source)
            if TYPE_CHECKING:  #144 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #144 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #144 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #144 (line in Coconut source)
                d = _coconut_sentinel  #144 (line in Coconut source)
                x = _coconut_sentinel  #144 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #144 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #144 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #144 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_13, Polymorphic):  #144 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_12  #144 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_13  #144 (line in Coconut source)
                    if not _coconut_match_kwargs:  #144 (line in Coconut source)
                        _coconut_match_check_2 = True  #144 (line in Coconut source)
            if _coconut_match_check_2:  #144 (line in Coconut source)
                d = _coconut_match_set_name_d  #144 (line in Coconut source)
                x = _coconut_match_set_name_x  #144 (line in Coconut source)

                return _coconut_tail_call_of(_show_polymorphic)(d, x)  #144 (line in Coconut source)

        if not _coconut_match_check_2:  #145 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #145 (line in Coconut source)
            if TYPE_CHECKING:  #145 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #145 (line in Coconut source)
            if _coconut_match_args_len == 2:  #145 (line in Coconut source)
                if _coconut_match_args[1] is None:  #145 (line in Coconut source)
                    if not _coconut_match_kwargs:  #145 (line in Coconut source)
                        _coconut_match_check_2 = True  #145 (line in Coconut source)
            if _coconut_match_check_2:  #145 (line in Coconut source)

                return "()"  #145 (line in Coconut source)

        if not _coconut_match_check_2:  #146 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #146 (line in Coconut source)
            if TYPE_CHECKING:  #146 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #146 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #146 (line in Coconut source)
                x = _coconut_sentinel  #146 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #146 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #146 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_14, bool):  #146 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14  #146 (line in Coconut source)
                    if not _coconut_match_kwargs:  #146 (line in Coconut source)
                        _coconut_match_check_2 = True  #146 (line in Coconut source)
            if _coconut_match_check_2:  #146 (line in Coconut source)
                x = _coconut_match_set_name_x  #146 (line in Coconut source)

                return "True" if x else "False"  #146 (line in Coconut source)

        if not _coconut_match_check_2:  #147 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #147 (line in Coconut source)
            if TYPE_CHECKING:  #147 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #147 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #147 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #147 (line in Coconut source)
                d = _coconut_sentinel  #147 (line in Coconut source)
                x = _coconut_sentinel  #147 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #147 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #147 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_16, int):  #147 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_15  #147 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_16  #147 (line in Coconut source)
                    if not _coconut_match_kwargs:  #147 (line in Coconut source)
                        _coconut_match_check_2 = True  #147 (line in Coconut source)
            if _coconut_match_check_2:  #147 (line in Coconut source)
                d = _coconut_match_set_name_d  #147 (line in Coconut source)
                x = _coconut_match_set_name_x  #147 (line in Coconut source)

                return _coconut_tail_call_of(_paren)(d > 6 and x < 0, str(x))  #147 (line in Coconut source)

        if not _coconut_match_check_2:  #148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #148 (line in Coconut source)
            if TYPE_CHECKING:  #148 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #148 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #148 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #148 (line in Coconut source)
                d = _coconut_sentinel  #148 (line in Coconut source)
                x = _coconut_sentinel  #148 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #148 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #148 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #148 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_18, float):  #148 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_17  #148 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_18  #148 (line in Coconut source)
                    if not _coconut_match_kwargs:  #148 (line in Coconut source)
                        _coconut_match_check_2 = True  #148 (line in Coconut source)
            if _coconut_match_check_2:  #148 (line in Coconut source)
                d = _coconut_match_set_name_d  #148 (line in Coconut source)
                x = _coconut_match_set_name_x  #148 (line in Coconut source)

                return _coconut_tail_call_of(_paren)(d > 6 and (x < 0 or str(x).startswith("-")), showFloat(x))  #148 (line in Coconut source)

        if not _coconut_match_check_2:  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #149 (line in Coconut source)
            if TYPE_CHECKING:  #149 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #149 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #149 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #149 (line in Coconut source)
                d = _coconut_sentinel  #149 (line in Coconut source)
                x = _coconut_sentinel  #149 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #149 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #149 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_20, _Fraction):  #149 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_19  #149 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20  #149 (line in Coconut source)
                    if not _coconut_match_kwargs:  #149 (line in Coconut source)
                        _coconut_match_check_2 = True  #149 (line in Coconut source)
            if _coconut_match_check_2:  #149 (line in Coconut source)
                d = _coconut_match_set_name_d  #149 (line in Coconut source)
                x = _coconut_match_set_name_x  #149 (line in Coconut source)

                return _coconut_tail_call_of(_paren)(d > 7, showPrec(8, x.numerator) + " % " + showPrec(8, x.denominator))  #149 (line in Coconut source)

        if not _coconut_match_check_2:  #150 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #150 (line in Coconut source)
            if TYPE_CHECKING:  #150 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #150 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #150 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #150 (line in Coconut source)
                d = _coconut_sentinel  #150 (line in Coconut source)
                x = _coconut_sentinel  #150 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #150 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #150 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #150 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_22, complex):  #150 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_21  #150 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_22  #150 (line in Coconut source)
                    if not _coconut_match_kwargs:  #150 (line in Coconut source)
                        _coconut_match_check_2 = True  #150 (line in Coconut source)
            if _coconut_match_check_2:  #150 (line in Coconut source)
                d = _coconut_match_set_name_d  #150 (line in Coconut source)
                x = _coconut_match_set_name_x  #150 (line in Coconut source)

                return _coconut_tail_call_of(_paren)(d > 6, showPrec(7, x.real) + " :+ " + showPrec(7, x.imag))  #150 (line in Coconut source)

        if not _coconut_match_check_2:  #151 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #151 (line in Coconut source)
            if TYPE_CHECKING:  #151 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #151 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #151 (line in Coconut source)
                x = _coconut_sentinel  #151 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #151 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #151 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_23, str):  #151 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_23  #151 (line in Coconut source)
                    if not _coconut_match_kwargs:  #151 (line in Coconut source)
                        _coconut_match_check_2 = True  #151 (line in Coconut source)
            if _coconut_match_check_2:  #151 (line in Coconut source)
                x = _coconut_match_set_name_x  #151 (line in Coconut source)

                return _coconut_tail_call_of(showLitString)(x)  #151 (line in Coconut source)

        if not _coconut_match_check_2:  #152 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #152 (line in Coconut source)
            if TYPE_CHECKING:  #152 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #152 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #152 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #152 (line in Coconut source)
                d = _coconut_sentinel  #152 (line in Coconut source)
                x = _coconut_sentinel  #152 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #152 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #152 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #152 (line in Coconut source)
                if (_is_data)(_coconut_match_temp_25):  #152 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_24  #152 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_25  #152 (line in Coconut source)
                    if not _coconut_match_kwargs:  #152 (line in Coconut source)
                        _coconut_match_check_2 = True  #152 (line in Coconut source)
            if _coconut_match_check_2:  #152 (line in Coconut source)
                d = _coconut_match_set_name_d  #152 (line in Coconut source)
                x = _coconut_match_set_name_x  #152 (line in Coconut source)

                return _coconut_tail_call_of(_show_data)(d, x)  #152 (line in Coconut source)

        if not _coconut_match_check_2:  #153 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #153 (line in Coconut source)
            if TYPE_CHECKING:  #153 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #153 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #153 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #153 (line in Coconut source)
                d = _coconut_sentinel  #153 (line in Coconut source)
                x = _coconut_sentinel  #153 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #153 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #153 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #153 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_26  #153 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_27  #153 (line in Coconut source)
                if not _coconut_match_kwargs:  #153 (line in Coconut source)
                    _coconut_match_check_2 = True  #153 (line in Coconut source)
            if _coconut_match_check_2:  #153 (line in Coconut source)
                d = _coconut_match_set_name_d  #153 (line in Coconut source)
                x = _coconut_match_set_name_x  #153 (line in Coconut source)
                if (isinstance)(x, tuple) and len(x) == 1:  #153 (line in Coconut source)

                    return _coconut_tail_call_of(_paren)(d > 10, "MkSolo " + showPrec(11, x[0]))  #153 (line in Coconut source)
                else:  #153 (line in Coconut source)
                    _coconut_match_check_2 = False  #153 (line in Coconut source)

        if not _coconut_match_check_2:  #154 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #154 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #154 (line in Coconut source)
                x = _coconut_sentinel  #154 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #154 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #154 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_28, tuple):  #154 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_28  #154 (line in Coconut source)
                    if not _coconut_match_kwargs:  #154 (line in Coconut source)
                        _coconut_match_check_2 = True  #154 (line in Coconut source)
            if _coconut_match_check_2:  #154 (line in Coconut source)
                x = _coconut_match_set_name_x  #154 (line in Coconut source)

                return _coconut_tail_call_of(_show_items)(x, "(", ")")  #154 (line in Coconut source)

        if not _coconut_match_check_2:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #155 (line in Coconut source)
            if TYPE_CHECKING:  #155 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #155 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #155 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #155 (line in Coconut source)
                d = _coconut_sentinel  #155 (line in Coconut source)
                x = _coconut_sentinel  #155 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #155 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #155 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_30, _Mapping):  #155 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_29  #155 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_30  #155 (line in Coconut source)
                    if not _coconut_match_kwargs:  #155 (line in Coconut source)
                        _coconut_match_check_2 = True  #155 (line in Coconut source)
            if _coconut_match_check_2:  #155 (line in Coconut source)
                d = _coconut_match_set_name_d  #155 (line in Coconut source)
                x = _coconut_match_set_name_x  #155 (line in Coconut source)

                return _coconut_tail_call_of(_paren)(  #155 (line in Coconut source)
                    d > 10, "fromList " + _show_items(_sorted_if_possible(x.items(), _coconut.operator.itemgetter((0))), "[", "]"))  #156 (line in Coconut source)

        if not _coconut_match_check_2:  #158 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #158 (line in Coconut source)
            if TYPE_CHECKING:  #158 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #158 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #158 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #158 (line in Coconut source)
                d = _coconut_sentinel  #158 (line in Coconut source)
                x = _coconut_sentinel  #158 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #158 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #158 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #158 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_32, _Set):  #158 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_31  #158 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_32  #158 (line in Coconut source)
                    if not _coconut_match_kwargs:  #158 (line in Coconut source)
                        _coconut_match_check_2 = True  #158 (line in Coconut source)
            if _coconut_match_check_2:  #158 (line in Coconut source)
                d = _coconut_match_set_name_d  #158 (line in Coconut source)
                x = _coconut_match_set_name_x  #158 (line in Coconut source)

                return _coconut_tail_call_of(_paren)(d > 10, "fromList " + _show_items(_sorted_if_possible(x, ident), "[", "]"))  #158 (line in Coconut source)

        if not _coconut_match_check_2:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #159 (line in Coconut source)
            if TYPE_CHECKING:  #159 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #159 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #159 (line in Coconut source)
                x = _coconut_sentinel  #159 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #159 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_33, (bytes, bytearray)):  #159 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_33  #159 (line in Coconut source)
                    if not _coconut_match_kwargs:  #159 (line in Coconut source)
                        _coconut_match_check_2 = True  #159 (line in Coconut source)
            if _coconut_match_check_2:  #159 (line in Coconut source)
                x = _coconut_match_set_name_x  #159 (line in Coconut source)

                return _coconut_tail_call_of(showLitString)(x.decode("latin-1"))  #159 (line in Coconut source)

        if not _coconut_match_check_2:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #160 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #160 (line in Coconut source)
                x = _coconut_sentinel  #160 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #160 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_34, _Iterable):  #160 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_34  #160 (line in Coconut source)
                    if not _coconut_match_kwargs:  #160 (line in Coconut source)
                        _coconut_match_check_2 = True  #160 (line in Coconut source)
            if _coconut_match_check_2:  #160 (line in Coconut source)
                x = _coconut_match_set_name_x  #160 (line in Coconut source)

                return _coconut_tail_call_of(_show_items)(x, "[", "]")  #160 (line in Coconut source)

        if not _coconut_match_check_2:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #161 (line in Coconut source)
            if TYPE_CHECKING:  #161 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #161 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #161 (line in Coconut source)
                x = _coconut_sentinel  #161 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #161 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_35, (OSError, EOFError)):  #161 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_35  #161 (line in Coconut source)
                    if not _coconut_match_kwargs:  #161 (line in Coconut source)
                        _coconut_match_check_2 = True  #161 (line in Coconut source)
            if _coconut_match_check_2:  #161 (line in Coconut source)
                x = _coconut_match_set_name_x  #161 (line in Coconut source)

                from prelude.base.ioerror import _show_ioerror  #162 (line in Coconut source)
                return _coconut_tail_call_of(_show_ioerror)(x)  #163 (line in Coconut source)

        if not _coconut_match_check_2:  #164 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #164 (line in Coconut source)
            if TYPE_CHECKING:  #164 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #164 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #164 (line in Coconut source)
                x = _coconut_sentinel  #164 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #164 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_36  #164 (line in Coconut source)
                if not _coconut_match_kwargs:  #164 (line in Coconut source)
                    _coconut_match_check_2 = True  #164 (line in Coconut source)
            if _coconut_match_check_2:  #164 (line in Coconut source)
                x = _coconut_match_set_name_x  #164 (line in Coconut source)

                return repr(x)  #164 (line in Coconut source)



        if _coconut_match_check_2 is False:  #137 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def showPrec:', _coconut_match_args)  #137 (line in Coconut source)




if TYPE_CHECKING:  #167 (line in Coconut source)
    @_coconut_tco  #167 (line in Coconut source)
    def _show_data(d: int, x: T.Any) -> str:  #167 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #167 (line in Coconut source)
else:  #167 (line in Coconut source)
    @_coconut_tco  #167 (line in Coconut source)
    @_coconut_match_params('0 d, x', {"d": 'int', "x": 'T.Any', "return": 'str'})  #168 (line in Coconut source)
    def _show_data(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #167 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #167 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #167 (line in Coconut source)

        if TYPE_CHECKING:  #167 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #167 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #167 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #167 (line in Coconut source)
        if not _coconut_match_check_3:  #169 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #169 (line in Coconut source)
            if TYPE_CHECKING:  #169 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #169 (line in Coconut source)
                x = _coconut_sentinel  #169 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #169 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #169 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_37  #169 (line in Coconut source)
                if not _coconut_match_kwargs:  #169 (line in Coconut source)
                    _coconut_match_check_3 = True  #169 (line in Coconut source)
            if _coconut_match_check_3:  #169 (line in Coconut source)
                x = _coconut_match_set_name_x  #169 (line in Coconut source)
                if not tuple.__len__(x):  #169 (line in Coconut source)

                    return type(x).__name__  #169 (line in Coconut source)
                else:  #169 (line in Coconut source)
                    _coconut_match_check_3 = False  #169 (line in Coconut source)

        if not _coconut_match_check_3:  #170 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #170 (line in Coconut source)
            if TYPE_CHECKING:  #170 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #170 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #170 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #170 (line in Coconut source)
                d = _coconut_sentinel  #170 (line in Coconut source)
                x = _coconut_sentinel  #170 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #170 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #170 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_38  #170 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_39  #170 (line in Coconut source)
                if not _coconut_match_kwargs:  #170 (line in Coconut source)
                    _coconut_match_check_3 = True  #170 (line in Coconut source)
            if _coconut_match_check_3:  #170 (line in Coconut source)
                d = _coconut_match_set_name_d  #170 (line in Coconut source)
                x = _coconut_match_set_name_x  #170 (line in Coconut source)
                if getattr(x, "__record_syntax__", False):  #170 (line in Coconut source)

                    fields = zip(x._fields, tuple.__iter__(x))  #171 (line in Coconut source)
                    return _coconut_tail_call_of(_paren)(d > 10, type(x).__name__ + " {" + ", ".join(("{_coconut_format_0} = {_coconut_format_1}".format(_coconut_format_0=(k), _coconut_format_1=(showPrec(0, v))) for k, v in fields)) + "}")  #172 (line in Coconut source)
                else:  #170 (line in Coconut source)
                    _coconut_match_check_3 = False  #170 (line in Coconut source)

        if not _coconut_match_check_3:  #173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #173 (line in Coconut source)
            if TYPE_CHECKING:  #173 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #173 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #173 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #173 (line in Coconut source)
                d = _coconut_sentinel  #173 (line in Coconut source)
                x = _coconut_sentinel  #173 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #173 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #173 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #173 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_40  #173 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_41  #173 (line in Coconut source)
                if not _coconut_match_kwargs:  #173 (line in Coconut source)
                    _coconut_match_check_3 = True  #173 (line in Coconut source)
            if _coconut_match_check_3:  #173 (line in Coconut source)
                d = _coconut_match_set_name_d  #173 (line in Coconut source)
                x = _coconut_match_set_name_x  #173 (line in Coconut source)

                return _coconut_tail_call_of(_paren)(d > 10, type(x).__name__ + "".join((" " + showPrec(11, f) for f in tuple.__iter__(x))))  #173 (line in Coconut source)



        if _coconut_match_check_3 is False:  #167 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_data:', _coconut_match_args)  #167 (line in Coconut source)




if TYPE_CHECKING:  #176 (line in Coconut source)
    @_coconut_tco  #176 (line in Coconut source)
    def _show_polymorphic(d: int, x: Polymorphic) -> str:  #176 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #176 (line in Coconut source)
else:  #176 (line in Coconut source)
    @_coconut_tco  #176 (line in Coconut source)
    @_coconut_match_params('0 d, x', {"d": 'int', "x": 'Polymorphic', "return": 'str'})  #177 (line in Coconut source)
    def _show_polymorphic(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #176 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #176 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #176 (line in Coconut source)

        if TYPE_CHECKING:  #176 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #176 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #176 (line in Coconut source)
        if not _coconut_match_check_4:  #178 (line in Coconut source)
            if TYPE_CHECKING:  #178 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #178 (line in Coconut source)
                _coconut_match_set_name_val = _coconut_sentinel  #178 (line in Coconut source)
                d = _coconut_sentinel  #178 (line in Coconut source)
                val = _coconut_sentinel  #178 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs):  #178 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_args[0]  #178 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1]  #178 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, Pure):  #178 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_42, Pure, 'Pure', 1)  #178 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #178 (line in Coconut source)
                        _coconut_match_set_name_val = _coconut_match_temp_43[0]  #178 (line in Coconut source)
                        if not _coconut_match_kwargs:  #178 (line in Coconut source)
                            _coconut_match_check_4 = True  #178 (line in Coconut source)
            if _coconut_match_check_4:  #178 (line in Coconut source)
                d = _coconut_match_set_name_d  #178 (line in Coconut source)
                val = _coconut_match_set_name_val  #178 (line in Coconut source)

                return _coconut_tail_call_of(_paren)(d > 10, "pure " + showPrec(11, val))  #178 (line in Coconut source)

        if not _coconut_match_check_4:  #179 (line in Coconut source)
            if TYPE_CHECKING:  #179 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #179 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #179 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #179 (line in Coconut source)
                d = _coconut_sentinel  #179 (line in Coconut source)
                msg = _coconut_sentinel  #179 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs):  #179 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_args[0]  #179 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1]  #179 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, Fail):  #179 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, Fail, 'Fail', 1)  #179 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #179 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_45[0]  #179 (line in Coconut source)
                        if not _coconut_match_kwargs:  #179 (line in Coconut source)
                            _coconut_match_check_4 = True  #179 (line in Coconut source)
            if _coconut_match_check_4:  #179 (line in Coconut source)
                d = _coconut_match_set_name_d  #179 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #179 (line in Coconut source)

                return _coconut_tail_call_of(_paren)(d > 10, "fail " + showPrec(11, msg))  #179 (line in Coconut source)

        if not _coconut_match_check_4:  #180 (line in Coconut source)
            if TYPE_CHECKING:  #180 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #180 (line in Coconut source)
            if _coconut_match_args_len == 2:  #180 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1]  #180 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, Mempty):  #180 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_46, Mempty, 'Mempty', 0)  #180 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #180 (line in Coconut source)
                        if not _coconut_match_kwargs:  #180 (line in Coconut source)
                            _coconut_match_check_4 = True  #180 (line in Coconut source)
            if _coconut_match_check_4:  #180 (line in Coconut source)

                return "mempty"  #180 (line in Coconut source)

        if not _coconut_match_check_4:  #181 (line in Coconut source)
            if TYPE_CHECKING:  #181 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #181 (line in Coconut source)
            if _coconut_match_args_len == 2:  #181 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1]  #181 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, Empty):  #181 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_48, Empty, 'Empty', 0)  #181 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #181 (line in Coconut source)
                        if not _coconut_match_kwargs:  #181 (line in Coconut source)
                            _coconut_match_check_4 = True  #181 (line in Coconut source)
            if _coconut_match_check_4:  #181 (line in Coconut source)

                return "empty"  #181 (line in Coconut source)

        if not _coconut_match_check_4:  #182 (line in Coconut source)
            if TYPE_CHECKING:  #182 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #182 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #182 (line in Coconut source)
                x = _coconut_sentinel  #182 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #182 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_50  #182 (line in Coconut source)
                if not _coconut_match_kwargs:  #182 (line in Coconut source)
                    _coconut_match_check_4 = True  #182 (line in Coconut source)
            if _coconut_match_check_4:  #182 (line in Coconut source)
                x = _coconut_match_set_name_x  #182 (line in Coconut source)

                return repr(x)  #182 (line in Coconut source)



        if _coconut_match_check_4 is False:  #176 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_polymorphic:', _coconut_match_args)  #176 (line in Coconut source)




def showsPrec(d: int, x: T.Any) -> ShowS:  #185 (line in Coconut source)
    """
    showsPrec :: Show a => Int -> a -> ShowS
    -- d is the operator precedence of the enclosing context (0-11), which
    --  decides whether x needs parentheses (function application is 10)
    """  #190 (line in Coconut source)
    return lambda s: showPrec(d, x) + s  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showsPrec)  #185 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def show(x: T.Any) -> str:  #194 (line in Coconut source)
    """
    show :: Show a => a -> String
    -- show gives Haskell syntax, e.g. show(Just([1, 2])) == "Just [1,2]"
    --  (see repr for Python syntax)
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(showPrec)(0, x)  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(show)  #194 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def shows(x: T.Any) -> ShowS:  #203 (line in Coconut source)
    """
    shows :: Show a => a -> ShowS
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(showsPrec)(0, x)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shows)  #203 (line in Coconut source)


if TYPE_CHECKING:  #210 (line in Coconut source)
    @_coconut_tco  #210 (line in Coconut source)
    def showList(xs: _coconut.typing.Iterable[T.Any]) -> ShowS:  #210 (line in Coconut source)
        """
    showList :: Show a => [a] -> ShowS
    -- a list of Chars (a str) is shown as a string, as in Haskell
    """  #210 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #210 (line in Coconut source)
else:  #210 (line in Coconut source)
    @_coconut_tco  #210 (line in Coconut source)
    @_coconut_match_params('0 xs', {"xs": '_coconut.typing.Iterable[T.Any]', "return": 'ShowS'})  #214 (line in Coconut source)
    def showList(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #210 (line in Coconut source)
        """
    showList :: Show a => [a] -> ShowS
    -- a list of Chars (a str) is shown as a string, as in Haskell
    """  #210 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #210 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #210 (line in Coconut source)

        if TYPE_CHECKING:  #210 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #210 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #210 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #210 (line in Coconut source)
        if not _coconut_match_check_5:  #216 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #216 (line in Coconut source)
            if TYPE_CHECKING:  #216 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #216 (line in Coconut source)
                xs = _coconut_sentinel  #216 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #216 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #216 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_51, str):  #216 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_51  #216 (line in Coconut source)
                    if not _coconut_match_kwargs:  #216 (line in Coconut source)
                        _coconut_match_check_5 = True  #216 (line in Coconut source)
            if _coconut_match_check_5:  #216 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #216 (line in Coconut source)

                return _coconut_tail_call_of(shows)(xs)  #216 (line in Coconut source)

        if not _coconut_match_check_5:  #217 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #217 (line in Coconut source)
            if TYPE_CHECKING:  #217 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #217 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #217 (line in Coconut source)
                xs = _coconut_sentinel  #217 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #217 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #217 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_52  #217 (line in Coconut source)
                if not _coconut_match_kwargs:  #217 (line in Coconut source)
                    _coconut_match_check_5 = True  #217 (line in Coconut source)
            if _coconut_match_check_5:  #217 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #217 (line in Coconut source)

                return lambda s: _show_items(xs, "[", "]") + s  #217 (line in Coconut source)



        if _coconut_match_check_5 is False:  #210 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def showList:', _coconut_match_args)  #210 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #220 (line in Coconut source)

def showListWith(showx: _coconut.typing.Callable[[_coconut_typevar_A_0], ShowS], xs: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> ShowS:  #220 (line in Coconut source)
    """
    import Text.Show
    showListWith :: (a -> ShowS) -> [a] -> ShowS
    """  #224 (line in Coconut source)
    return lambda s: "[" + ",".join((showx(x)("") for x in xs)) + "]" + s  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showListWith)  #220 (line in Coconut source)


def showString(x: str) -> ShowS:  #228 (line in Coconut source)
    """
    showString :: String -> ShowS
    """  #231 (line in Coconut source)
    return lambda s: x + s  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showString)  #228 (line in Coconut source)


def showChar(c: str) -> ShowS:  #235 (line in Coconut source)
    """
    showChar :: Char -> ShowS
    """  #238 (line in Coconut source)
    return lambda s: c + s  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showChar)  #235 (line in Coconut source)


def showParen(parens: bool, showFunc: ShowS) -> ShowS:  #242 (line in Coconut source)
    """
    showParen :: Bool -> ShowS -> ShowS
    """  #245 (line in Coconut source)
    return lambda s: "(" + showFunc(")" + s) if parens else showFunc(s)  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showParen)  #242 (line in Coconut source)


def showSpace(s: str) -> str:  #249 (line in Coconut source)
    """
    import GHC.Show
    showSpace :: ShowS
    """  #253 (line in Coconut source)
    return " " + s  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showSpace)  #249 (line in Coconut source)


__all__ = [  #257 (line in Coconut source)
    "Show",  #258 (line in Coconut source)
    "ShowS",  #259 (line in Coconut source)
    "showLitString",  #260 (line in Coconut source)
    "showLitChar",  #261 (line in Coconut source)
    "showFloat",  #262 (line in Coconut source)
    "showPrec",  #263 (line in Coconut source)
    "showsPrec",  #264 (line in Coconut source)
    "show",  #265 (line in Coconut source)
    "shows",  #266 (line in Coconut source)
    "showList",  #267 (line in Coconut source)
    "showListWith",  #268 (line in Coconut source)
    "showString",  #269 (line in Coconut source)
    "showChar",  #270 (line in Coconut source)
    "showParen",  #271 (line in Coconut source)
    "showSpace"]  #272 (line in Coconut source)
