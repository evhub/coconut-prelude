#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x69f44ff9

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../prelude-source/Data/Hashable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Hashable (the hashable package): hashes that can be salted, and that are
the same every time a program runs, which Python's own hash isn't for strings
or anything that has one in it.

Lists and Maps have hashes too. A data type's comes from its name and its
fields, unless it has a __hashWithSalt__(salt) method. (HashMap and HashSet use
Python's hash.)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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



import builtins  #11 (line in Coconut source)
import hashlib  #12 (line in Coconut source)
import numbers  #13 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #14 (line in Coconut source)

from prelude.base.classes import fmap  #16 (line in Coconut source)
from prelude.base.classes import noInstance  #16 (line in Coconut source)
from prelude.base.instances import defines  #17 (line in Coconut source)
from prelude.base.instances import method  #17 (line in Coconut source)
from prelude.base.show import showsPrec  #18 (line in Coconut source)

_defaultSalt = -3750763034362895579  #20 (line in Coconut source)


def _mix(salt: int, x: int) -> int:  #23 (line in Coconut source)
    """Combines two hashes into another 64-bit one, scattering the bits (as SplitMix does)."""  #24 (line in Coconut source)
    a = ((salt * 0x100000001B3) ^ x) & 0xFFFFFFFFFFFFFFFF  #25 (line in Coconut source)
    b = ((a ^ (a >> 30)) * 0xBF58476D1CE4E5B9) & 0xFFFFFFFFFFFFFFFF  #26 (line in Coconut source)
    c = ((b ^ (b >> 27)) * 0x94D049BB133111EB) & 0xFFFFFFFFFFFFFFFF  #27 (line in Coconut source)
    d = c ^ (c >> 31)  #28 (line in Coconut source)
    return d - 2**64 if d >= 2**63 else d  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mix)  #23 (line in Coconut source)


if TYPE_CHECKING:  #32 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    def hashWithSalt(salt: int, x: T.Any) -> int:  #32 (line in Coconut source)
        """
    hashWithSalt :: Hashable a => Int -> a -> Int
    -- a different salt gives a different hash
    """  #32 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    @_coconut_match_params('0 salt, x', {"salt": 'int', "x": 'T.Any', "return": 'int'})  #36 (line in Coconut source)
    def hashWithSalt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #32 (line in Coconut source)
        """
    hashWithSalt :: Hashable a => Int -> a -> Int
    -- a different salt gives a different hash
    """  #32 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #32 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #32 (line in Coconut source)
        while True:  #32 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #32 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #32 (line in Coconut source)

            if TYPE_CHECKING:  #32 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #32 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #32 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #32 (line in Coconut source)
            if not _coconut_match_check_0:  #38 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
                if TYPE_CHECKING:  #38 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_sentinel  #38 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #38 (line in Coconut source)
                    salt = _coconut_sentinel  #38 (line in Coconut source)
                    x = _coconut_sentinel  #38 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("salt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("salt")  #38 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #38 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_match_temp_0  #38 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #38 (line in Coconut source)
                    if not _coconut_match_kwargs:  #38 (line in Coconut source)
                        _coconut_match_check_0 = True  #38 (line in Coconut source)
                if _coconut_match_check_0:  #38 (line in Coconut source)
                    salt = _coconut_match_set_name_salt  #38 (line in Coconut source)
                    x = _coconut_match_set_name_x  #38 (line in Coconut source)
                    if (defines)(x, "__hashWithSalt__"):  #38 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__hashWithSalt__"))(salt)  #38 (line in Coconut source)
                    else:  #38 (line in Coconut source)
                        _coconut_match_check_0 = False  #38 (line in Coconut source)

            if not _coconut_match_check_0:  #39 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #39 (line in Coconut source)
                if TYPE_CHECKING:  #39 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #39 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_sentinel  #39 (line in Coconut source)
                    salt = _coconut_sentinel  #39 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("salt" not in _coconut_match_kwargs):  #39 (line in Coconut source)
                    if _coconut_match_args[1] is None:  #39 (line in Coconut source)
                        _coconut_match_set_name_salt = _coconut_match_args[0]  #39 (line in Coconut source)
                        if not _coconut_match_kwargs:  #39 (line in Coconut source)
                            _coconut_match_check_0 = True  #39 (line in Coconut source)
                if _coconut_match_check_0:  #39 (line in Coconut source)
                    salt = _coconut_match_set_name_salt  #39 (line in Coconut source)
# (Python's hashes of numbers don't change, and are the same for equal ones)
                    return _coconut_tail_call_of(_mix)(salt, 0)  #39 (line in Coconut source)


            if not _coconut_match_check_0:  #41 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #41 (line in Coconut source)
                if TYPE_CHECKING:  #41 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #41 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_sentinel  #41 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #41 (line in Coconut source)
                    salt = _coconut_sentinel  #41 (line in Coconut source)
                    x = _coconut_sentinel  #41 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("salt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("salt")  #41 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #41 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_match_temp_2  #41 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_3, numbers.Number):  #41 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3  #41 (line in Coconut source)
                        if not _coconut_match_kwargs:  #41 (line in Coconut source)
                            _coconut_match_check_0 = True  #41 (line in Coconut source)
                if _coconut_match_check_0:  #41 (line in Coconut source)
                    salt = _coconut_match_set_name_salt  #41 (line in Coconut source)
                    x = _coconut_match_set_name_x  #41 (line in Coconut source)

                    return _coconut_tail_call_of(_mix)(salt, builtins.hash(x))  #41 (line in Coconut source)

            if not _coconut_match_check_0:  #42 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #42 (line in Coconut source)
                if TYPE_CHECKING:  #42 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #42 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_sentinel  #42 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #42 (line in Coconut source)
                    salt = _coconut_sentinel  #42 (line in Coconut source)
                    s = _coconut_sentinel  #42 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("salt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("salt")  #42 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #42 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_match_temp_4  #42 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_5, str):  #42 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_5  #42 (line in Coconut source)
                        if not _coconut_match_kwargs:  #42 (line in Coconut source)
                            _coconut_match_check_0 = True  #42 (line in Coconut source)
                if _coconut_match_check_0:  #42 (line in Coconut source)
                    salt = _coconut_match_set_name_salt  #42 (line in Coconut source)
                    s = _coconut_match_set_name_s  #42 (line in Coconut source)

                    try:  #42 (line in Coconut source)
                        _coconut_tre_check_0 = hashWithSalt is _coconut_recursive_func_0  #42 (line in Coconut source)
                    except _coconut.NameError:  #42 (line in Coconut source)
                        _coconut_tre_check_0 = False  #42 (line in Coconut source)
                    if _coconut_tre_check_0:  #42 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(salt, s.encode("utf-8", "surrogatepass"))  #42 (line in Coconut source)
                        continue  #42 (line in Coconut source)
                    else:  #42 (line in Coconut source)
                        return _coconut_tail_call_of(hashWithSalt)(salt, s.encode("utf-8", "surrogatepass"))  #42 (line in Coconut source)


            if not _coconut_match_check_0:  #43 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #43 (line in Coconut source)
                if TYPE_CHECKING:  #43 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #43 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_sentinel  #43 (line in Coconut source)
                    _coconut_match_set_name_bs = _coconut_sentinel  #43 (line in Coconut source)
                    salt = _coconut_sentinel  #43 (line in Coconut source)
                    bs = _coconut_sentinel  #43 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("salt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("bs" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("salt")  #43 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("bs")  #43 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_match_temp_6  #43 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_7, (bytes, bytearray)):  #43 (line in Coconut source)
                        _coconut_match_set_name_bs = _coconut_match_temp_7  #43 (line in Coconut source)
                        if not _coconut_match_kwargs:  #43 (line in Coconut source)
                            _coconut_match_check_0 = True  #43 (line in Coconut source)
                if _coconut_match_check_0:  #43 (line in Coconut source)
                    salt = _coconut_match_set_name_salt  #43 (line in Coconut source)
                    bs = _coconut_match_set_name_bs  #43 (line in Coconut source)

                    return _coconut_tail_call_of(_mix)(salt, int.from_bytes(hashlib.blake2b(bs, digest_size=8).digest(), "big"))  #44 (line in Coconut source)
# (in any order)

            if not _coconut_match_check_0:  #46 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #46 (line in Coconut source)
                if TYPE_CHECKING:  #46 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #46 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_sentinel  #46 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_sentinel  #46 (line in Coconut source)
                    salt = _coconut_sentinel  #46 (line in Coconut source)
                    xs = _coconut_sentinel  #46 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("salt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #46 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("salt")  #46 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #46 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_match_temp_8  #46 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_9, T.AbstractSet):  #46 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_9  #46 (line in Coconut source)
                        if not _coconut_match_kwargs:  #46 (line in Coconut source)
                            _coconut_match_check_0 = True  #46 (line in Coconut source)
                if _coconut_match_check_0:  #46 (line in Coconut source)
                    salt = _coconut_match_set_name_salt  #46 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #46 (line in Coconut source)

                    return _coconut_tail_call_of(_mix)(salt + 2, sum((hashWithSalt(salt, x) for x in xs)))  #46 (line in Coconut source)

            if not _coconut_match_check_0:  #47 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #47 (line in Coconut source)
                if TYPE_CHECKING:  #47 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #47 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_sentinel  #47 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #47 (line in Coconut source)
                    salt = _coconut_sentinel  #47 (line in Coconut source)
                    m = _coconut_sentinel  #47 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("salt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("salt")  #47 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #47 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_match_temp_10  #47 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_11, T.Mapping):  #47 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_11  #47 (line in Coconut source)
                        if not _coconut_match_kwargs:  #47 (line in Coconut source)
                            _coconut_match_check_0 = True  #47 (line in Coconut source)
                if _coconut_match_check_0:  #47 (line in Coconut source)
                    salt = _coconut_match_set_name_salt  #47 (line in Coconut source)
                    m = _coconut_match_set_name_m  #47 (line in Coconut source)

                    return _coconut_tail_call_of(_mix)(salt + 1, sum((hashWithSalt(salt, kv) for kv in m.items())))  #47 (line in Coconut source)

            if not _coconut_match_check_0:  #48 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #48 (line in Coconut source)
                if TYPE_CHECKING:  #48 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #48 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_sentinel  #48 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #48 (line in Coconut source)
                    salt = _coconut_sentinel  #48 (line in Coconut source)
                    x = _coconut_sentinel  #48 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("salt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("salt")  #48 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #48 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_match_temp_12  #48 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_13  #48 (line in Coconut source)
                    if not _coconut_match_kwargs:  #48 (line in Coconut source)
                        _coconut_match_check_0 = True  #48 (line in Coconut source)
                if _coconut_match_check_0:  #48 (line in Coconut source)
                    salt = _coconut_match_set_name_salt  #48 (line in Coconut source)
                    x = _coconut_match_set_name_x  #48 (line in Coconut source)
                    if (hasattr)(x, "_fields"):  #48 (line in Coconut source)

                        return reduce(hashWithSalt, tuple(x), hashWithSalt(salt, type(x).__name__))  #48 (line in Coconut source)
                    else:  #48 (line in Coconut source)
                        _coconut_match_check_0 = False  #48 (line in Coconut source)

            if not _coconut_match_check_0:  #49 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #49 (line in Coconut source)
                if TYPE_CHECKING:  #49 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #49 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_sentinel  #49 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_sentinel  #49 (line in Coconut source)
                    salt = _coconut_sentinel  #49 (line in Coconut source)
                    xs = _coconut_sentinel  #49 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("salt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("salt")  #49 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #49 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_match_temp_14  #49 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_15, T.Sequence):  #49 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_15  #49 (line in Coconut source)
                        if not _coconut_match_kwargs:  #49 (line in Coconut source)
                            _coconut_match_check_0 = True  #49 (line in Coconut source)
                if _coconut_match_check_0:  #49 (line in Coconut source)
                    salt = _coconut_match_set_name_salt  #49 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #49 (line in Coconut source)

                    return _coconut_tail_call_of(_mix)(reduce(hashWithSalt, xs, salt + 3), len(xs))  #49 (line in Coconut source)

            if not _coconut_match_check_0:  #50 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #50 (line in Coconut source)
                if TYPE_CHECKING:  #50 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #50 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #50 (line in Coconut source)
                    x = _coconut_sentinel  #50 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #50 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_16  #50 (line in Coconut source)
                    if not _coconut_match_kwargs:  #50 (line in Coconut source)
                        _coconut_match_check_0 = True  #50 (line in Coconut source)
                if _coconut_match_check_0:  #50 (line in Coconut source)
                    x = _coconut_match_set_name_x  #50 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("Hashable", x)  #50 (line in Coconut source)



            if _coconut_match_check_0 is False:  #32 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def hashWithSalt:', _coconut_match_args, _coconut_match_kwargs)  #32 (line in Coconut source)
            return None  #32 (line in Coconut source)

    _coconut_recursive_func_0 = hashWithSalt  #32 (line in Coconut source)



@_coconut_tco  #53 (line in Coconut source)
def hash(x: T.Any) -> int:  #53 (line in Coconut source)
    """
    hash :: Hashable a => a -> Int
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(hashWithSalt)(_defaultSalt, x)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hash)  #53 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def hashUsing(func: _coconut.typing.Callable[[T.Any], T.Any], salt: int, x: T.Any) -> int:  #60 (line in Coconut source)
    """
    hashUsing :: Hashable b => (a -> b) -> Int -> a -> Int
    -- the hash of func(x), for writing a __hashWithSalt__ method
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(hashWithSalt)(salt, func(x))  #65 (line in Coconut source)


# Hashed:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hashUsing)  #60 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #71 (line in Coconut source)
class Hashed(_coconut.typing.Generic[_coconut_typevar_A_0]):  #71 (line in Coconut source)
    """
    data Hashed a
    -- a value with its hash, which is only found once; two that have
    --  different hashes are known to be different without looking further
    """  #76 (line in Coconut source)
    __slots__ = ("_value", "_hash")  #77 (line in Coconut source)

    def __init__(self, value: _coconut_typevar_A_0) -> None:  #79 (line in Coconut source)
        self._value = value  # NOQA (setting the fields of a new object)  #80 (line in Coconut source)
        self._hash = hash(value)  # NOQA (setting the fields of a new object)  #81 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #83 (line in Coconut source)
        return (isinstance)(other, Hashed) and self._hash == other._hash and self._value == other._value  #84 (line in Coconut source)


    def __hash__(self) -> int:  #86 (line in Coconut source)
        return self._hash  #86 (line in Coconut source)


    @_coconut_tco  #88 (line in Coconut source)
    def __hashWithSalt__(self, salt: int) -> int:  #88 (line in Coconut source)
        return _coconut_tail_call_of(_mix)(salt, self._hash)  #88 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #90 (line in Coconut source)
        return [self._value,]  #90 (line in Coconut source)


    @_coconut_tco  #92 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #92 (line in Coconut source)
        return _coconut_tail_call_of(showsPrec)(d, self._value)  #92 (line in Coconut source)


    def __repr__(self) -> str:  #94 (line in Coconut source)
        return f"hashed({self._value!r})"  #94 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #94 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #97 (line in Coconut source)

def hashed(value: _coconut_typevar_A_1) -> Hashed[_coconut_typevar_A_1]:  #97 (line in Coconut source)
    """
    hashed :: Hashable a => a -> Hashed a
    """  #100 (line in Coconut source)
    return Hashed(value)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hashed)  #97 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #104 (line in Coconut source)

def unhashed(h: Hashed[_coconut_typevar_A_2]) -> _coconut_typevar_A_2:  #104 (line in Coconut source)
    """
    unhashed :: Hashed a -> a
    """  #107 (line in Coconut source)
    return h._value  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unhashed)  #104 (line in Coconut source)


def hashedHash(h: Hashed[T.Any]) -> int:  #111 (line in Coconut source)
    """
    hashedHash :: Hashed a -> Int
    """  #114 (line in Coconut source)
    return h._hash  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hashedHash)  #111 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #118 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #118 (line in Coconut source)

@_coconut_tco  #118 (line in Coconut source)
def mapHashed(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], h: Hashed[_coconut_typevar_A_3]) -> Hashed[_coconut_typevar_B_0]:  #118 (line in Coconut source)
    """
    mapHashed :: Hashable b => (a -> b) -> Hashed a -> Hashed b
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(hashed)(func(unhashed(h)))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapHashed)  #118 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def traverseHashed(func: _coconut.typing.Callable[[T.Any], T.Any], h: Hashed[T.Any]) -> T.Any:  #125 (line in Coconut source)
    """
    traverseHashed :: (Hashable b, Functor f) => (a -> f b) -> Hashed a -> f (Hashed b)
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(hashed, func(unhashed(h)))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseHashed)  #125 (line in Coconut source)


__all__ = [  #132 (line in Coconut source)
    "hash",  #133 (line in Coconut source)
    "hashWithSalt",  #134 (line in Coconut source)
    "hashUsing",  #135 (line in Coconut source)
    "Hashed",  #136 (line in Coconut source)
    "hashed",  #137 (line in Coconut source)
    "unhashed",  #138 (line in Coconut source)
    "hashedHash",  #139 (line in Coconut source)
    "mapHashed",  #140 (line in Coconut source)
    "traverseHashed"]  #141 (line in Coconut source)
