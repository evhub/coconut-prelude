#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbb1cfcd0

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../../prelude-source/Graphics/Vty/Attributes/Color240.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Vty.Attributes.Color240: the 240 colors after a terminal's first 16,
of which 216 are a cube, and 24 are grays.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



from prelude.base.types import Just  #6 (line in Coconut source)
from prelude.base.types import Maybe  #6 (line in Coconut source)
from prelude.base.types import error  #6 (line in Coconut source)
from prelude.base.types import nothing  #6 (line in Coconut source)

_levels = (0, 95, 135, 175, 215, 255)  #8 (line in Coconut source)


if TYPE_CHECKING:  #11 (line in Coconut source)
    @_coconut_tco  #11 (line in Coconut source)
    def rgbColorToColor240(r: int, g: int, b: int) -> int:  #11 (line in Coconut source)
        """
    rgbColorToColor240 :: Integral i => i -> i -> i -> Word8
    -- the closest color (or nearly)
    """  #11 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    @_coconut_tco  #11 (line in Coconut source)
    @_coconut_match_params('0 r, g, b', {"r": 'int', "g": 'int', "b": 'int', "return": 'int'})  #15 (line in Coconut source)
    def rgbColorToColor240(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #11 (line in Coconut source)
        """
    rgbColorToColor240 :: Integral i => i -> i -> i -> Word8
    -- the closest color (or nearly)
    """  #11 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #11 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #11 (line in Coconut source)

        if TYPE_CHECKING:  #11 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #11 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #11 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #11 (line in Coconut source)
        if not _coconut_match_check_0:  #17 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #17 (line in Coconut source)
            if TYPE_CHECKING:  #17 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_sentinel  #17 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #17 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #17 (line in Coconut source)
                r = _coconut_sentinel  #17 (line in Coconut source)
                g = _coconut_sentinel  #17 (line in Coconut source)
                b = _coconut_sentinel  #17 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("r" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #17 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("r")  #17 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #17 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #17 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_0  #17 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_1  #17 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_2  #17 (line in Coconut source)
                if not _coconut_match_kwargs:  #17 (line in Coconut source)
                    _coconut_match_check_0 = True  #17 (line in Coconut source)
            if _coconut_match_check_0:  #17 (line in Coconut source)
                r = _coconut_match_set_name_r  #17 (line in Coconut source)
                g = _coconut_match_set_name_g  #17 (line in Coconut source)
                b = _coconut_match_set_name_b  #17 (line in Coconut source)
                if max(r, g, b) < 0:  #17 (line in Coconut source)

                    return _coconut_tail_call_of(error)("rgbColor with negative color component intensity")  #17 (line in Coconut source)
                else:  #17 (line in Coconut source)
                    _coconut_match_check_0 = False  #17 (line in Coconut source)

        if not _coconut_match_check_0:  #18 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #18 (line in Coconut source)
            if TYPE_CHECKING:  #18 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #18 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_sentinel  #18 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #18 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #18 (line in Coconut source)
                r = _coconut_sentinel  #18 (line in Coconut source)
                g = _coconut_sentinel  #18 (line in Coconut source)
                b = _coconut_sentinel  #18 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("r" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #18 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("r")  #18 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #18 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #18 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_3  #18 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_4  #18 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_5  #18 (line in Coconut source)
                if not _coconut_match_kwargs:  #18 (line in Coconut source)
                    _coconut_match_check_0 = True  #18 (line in Coconut source)
            if _coconut_match_check_0:  #18 (line in Coconut source)
                r = _coconut_match_set_name_r  #18 (line in Coconut source)
                g = _coconut_match_set_name_g  #18 (line in Coconut source)
                b = _coconut_match_set_name_b  #18 (line in Coconut source)
                if max(r, g, b) > 255:  #18 (line in Coconut source)

                    return _coconut_tail_call_of(error)(f"RGB color {r} {g} {b} does not map to 240 palette.")  #18 (line in Coconut source)
                else:  #18 (line in Coconut source)
                    _coconut_match_check_0 = False  #18 (line in Coconut source)

        if not _coconut_match_check_0:  #19 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #19 (line in Coconut source)
            if TYPE_CHECKING:  #19 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #19 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_sentinel  #19 (line in Coconut source)
                r = _coconut_sentinel  #19 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("r" not in _coconut_match_kwargs):  #19 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_args[0]  #19 (line in Coconut source)
                r = _coconut_match_set_name_r  #19 (line in Coconut source)
                if (_coconut_match_args[1] == r) and (_coconut_match_args[2] == r):  #19 (line in Coconut source)
                    if not _coconut_match_kwargs:  #19 (line in Coconut source)
                        _coconut_match_check_0 = True  #19 (line in Coconut source)
            if _coconut_match_check_0:  #19 (line in Coconut source)
                r = _coconut_match_set_name_r  #19 (line in Coconut source)
                if 8 <= r <= 238 and r % 10 == 8:  #19 (line in Coconut source)

                    return 216 + (r - 8) // 10  #19 (line in Coconut source)
                else:  #19 (line in Coconut source)
                    _coconut_match_check_0 = False  #19 (line in Coconut source)

        if not _coconut_match_check_0:  #20 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #20 (line in Coconut source)
            if TYPE_CHECKING:  #20 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #20 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_sentinel  #20 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #20 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #20 (line in Coconut source)
                r = _coconut_sentinel  #20 (line in Coconut source)
                g = _coconut_sentinel  #20 (line in Coconut source)
                b = _coconut_sentinel  #20 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("r" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #20 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("r")  #20 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #20 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #20 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_6  #20 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_7  #20 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_8  #20 (line in Coconut source)
                if not _coconut_match_kwargs:  #20 (line in Coconut source)
                    _coconut_match_check_0 = True  #20 (line in Coconut source)
            if _coconut_match_check_0:  #20 (line in Coconut source)
                r = _coconut_match_set_name_r  #20 (line in Coconut source)
                g = _coconut_match_set_name_g  #20 (line in Coconut source)
                b = _coconut_match_set_name_b  #20 (line in Coconut source)

                return 36 * _level(r) + 6 * _level(g) + _level(b)  #20 (line in Coconut source)



        if _coconut_match_check_0 is False:  #11 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def rgbColorToColor240:', _coconut_match_args, _coconut_match_kwargs)  #11 (line in Coconut source)




def _level(c: int) -> int:  #23 (line in Coconut source)
    return 0 if c <= 0 else 1 if c <= 95 else (c - 16) // 40  #23 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_level)  #23 (line in Coconut source)


if TYPE_CHECKING:  #26 (line in Coconut source)
    @_coconut_tco  #26 (line in Coconut source)
    def color240CodeToRGB(code: int) -> Maybe[(_coconut.typing.Tuple[int, int, int])]:  #26 (line in Coconut source)
        """
    color240CodeToRGB :: Word8 -> Maybe (Int, Int, Int)
    """  #26 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    @_coconut_tco  #26 (line in Coconut source)
    @_coconut_match_params('0 code', {"code": 'int', "return": 'Maybe[(_coconut.typing.Tuple[int, int, int])]'})  #29 (line in Coconut source)
    def color240CodeToRGB(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #26 (line in Coconut source)
        """
    color240CodeToRGB :: Word8 -> Maybe (Int, Int, Int)
    """  #26 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #26 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #26 (line in Coconut source)

        if TYPE_CHECKING:  #26 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #26 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #26 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #26 (line in Coconut source)
        if not _coconut_match_check_1:  #31 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #31 (line in Coconut source)
            if TYPE_CHECKING:  #31 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_sentinel  #31 (line in Coconut source)
                code = _coconut_sentinel  #31 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("code" in _coconut_match_kwargs)):  #31 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("code")  #31 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_temp_9  #31 (line in Coconut source)
                if not _coconut_match_kwargs:  #31 (line in Coconut source)
                    _coconut_match_check_1 = True  #31 (line in Coconut source)
            if _coconut_match_check_1:  #31 (line in Coconut source)
                code = _coconut_match_set_name_code  #31 (line in Coconut source)
                if 0 <= code < 216:  #31 (line in Coconut source)

                    return _coconut_tail_call_of(Just)((_levels[code // 36], _levels[code // 6 % 6], _levels[code % 6]))  #31 (line in Coconut source)
                else:  #31 (line in Coconut source)
                    _coconut_match_check_1 = False  #31 (line in Coconut source)

        if not _coconut_match_check_1:  #32 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #32 (line in Coconut source)
            if TYPE_CHECKING:  #32 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #32 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_sentinel  #32 (line in Coconut source)
                code = _coconut_sentinel  #32 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("code" in _coconut_match_kwargs)):  #32 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("code")  #32 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_temp_10  #32 (line in Coconut source)
                if not _coconut_match_kwargs:  #32 (line in Coconut source)
                    _coconut_match_check_1 = True  #32 (line in Coconut source)
            if _coconut_match_check_1:  #32 (line in Coconut source)
                code = _coconut_match_set_name_code  #32 (line in Coconut source)
                if 216 <= code < 240:  #32 (line in Coconut source)

                    return _coconut_tail_call_of(Just)((8 + 10 * (code - 216),) * 3)  #32 (line in Coconut source)
                else:  #32 (line in Coconut source)
                    _coconut_match_check_1 = False  #32 (line in Coconut source)

        if not _coconut_match_check_1:  #33 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #33 (line in Coconut source)
            if TYPE_CHECKING:  #33 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #33 (line in Coconut source)
            if _coconut_match_args_len == 1:  #33 (line in Coconut source)
                if not _coconut_match_kwargs:  #33 (line in Coconut source)
                    _coconut_match_check_1 = True  #33 (line in Coconut source)
            if _coconut_match_check_1:  #33 (line in Coconut source)

                return nothing  #33 (line in Coconut source)



        if _coconut_match_check_1 is False:  #26 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def color240CodeToRGB:', _coconut_match_args, _coconut_match_kwargs)  #26 (line in Coconut source)




__all__ = [  #36 (line in Coconut source)
    "rgbColorToColor240",  #37 (line in Coconut source)
    "color240CodeToRGB"]  #38 (line in Coconut source)
