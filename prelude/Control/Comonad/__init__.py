#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4c6f8348

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../../prelude-source/Control/Comonad/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Comonad: comonads (the comonad package), the duals of monads. A
comonad w has extract :: w a -> a, which reads the value in focus, and
extend :: (w a -> b) -> w a -> w b, which runs a function that looks at
the whole structure at every focus (as duplicate :: w a -> w (w a) puts
the structure, refocused, at every position).

Instances: NonEmpty (focus on each suffix), Data.Tree (each subtree),
Identity, and Store, Env, and Traced (Control.Comonad.Store, .Env, and
.Traced). (Haskell's pairs are the Env comonad, but the prelude's tuples
are lists, so use Env.) Other types are comonads when they define
__extract__ and either __duplicate__ or __extend__ (and __fmap__).

    # each element with the sum of everything after it
    extend(ne => sum(toList(ne)), NonEmpty(1, [2, 3])) == NonEmpty(6, [5, 3])

Haskell's (=>>), (=>=), and (=<=) are Coconut operators (import them with
e.g. from prelude.Control.Comonad import operator =>>); (<<=) is <<<=,
since <<= is Python's augmented shift.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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



if TYPE_CHECKING:  #22 (line in Coconut source)
    import typing as T  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    try:  #22 (line in Coconut source)
        T = _coconut.typing  #22 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #22 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #22 (line in Coconut source)

from prelude.base.instances import defines  #24 (line in Coconut source)
from prelude.base.instances import method  #24 (line in Coconut source)
from prelude.base.classes import fmap  #25 (line in Coconut source)


if TYPE_CHECKING:  #28 (line in Coconut source)
    @_coconut_tco  #28 (line in Coconut source)
    def extract(w: T.Any) -> T.Any:  #28 (line in Coconut source)
        """
    extract :: Comonad w => w a -> a
    -- the value in focus
    """  #28 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    @_coconut_tco  #28 (line in Coconut source)
    @_coconut_match_params('0 w', {"w": 'T.Any', "return": 'T.Any'})  #32 (line in Coconut source)
    def extract(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #28 (line in Coconut source)
        """
    extract :: Comonad w => w a -> a
    -- the value in focus
    """  #28 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #28 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #28 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #28 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #28 (line in Coconut source)
        if TYPE_CHECKING:  #28 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #28 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #28 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #28 (line in Coconut source)
        if not _coconut_match_check_0:  #34 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #34 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #34 (line in Coconut source)
            if TYPE_CHECKING:  #34 (line in Coconut source)
                w = _coconut_sentinel  #34 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("w" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("w")  #34 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_0  #34 (line in Coconut source)
                if not _coconut_match_kwargs:  #34 (line in Coconut source)
                    _coconut_match_check_0 = True  #34 (line in Coconut source)
            if _coconut_match_check_0:  #34 (line in Coconut source)
                if _coconut_match_set_name_w is not _coconut_sentinel:  #34 (line in Coconut source)
                    w = _coconut_match_set_name_w  #34 (line in Coconut source)
            if _coconut_match_check_0 and not ((defines)(w, "__extract__")):  #34 (line in Coconut source)
                _coconut_match_check_0 = False  #34 (line in Coconut source)

            if _coconut_match_check_0:  #34 (line in Coconut source)

                    if TYPE_CHECKING:  #34 (line in Coconut source)
                        assert (defines)(w, "__extract__")  #34 (line in Coconut source)
                    return _coconut_tail_call_of(method(w, "__extract__"))()  #34 (line in Coconut source)

        if not _coconut_match_check_0:  #35 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #35 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #35 (line in Coconut source)
            if TYPE_CHECKING:  #35 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #35 (line in Coconut source)
                w = _coconut_sentinel  #35 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("w" in _coconut_match_kwargs)):  #35 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("w")  #35 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_1  #35 (line in Coconut source)
                if not _coconut_match_kwargs:  #35 (line in Coconut source)
                    _coconut_match_check_0 = True  #35 (line in Coconut source)
            if _coconut_match_check_0:  #35 (line in Coconut source)
                if _coconut_match_set_name_w is not _coconut_sentinel:  #35 (line in Coconut source)
                    w = _coconut_match_set_name_w  #35 (line in Coconut source)

            if _coconut_match_check_0:  #35 (line in Coconut source)

                    raise TypeError("no Comonad instance for {_coconut_format_0}".format(_coconut_format_0=(type(w).__name__)))  #36 (line in Coconut source)



        if _coconut_match_check_0 is False:  #28 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def extract:', _coconut_match_args)  #28 (line in Coconut source)




if TYPE_CHECKING:  #39 (line in Coconut source)
    @_coconut_tco  #39 (line in Coconut source)
    def duplicate(w: T.Any) -> T.Any:  #39 (line in Coconut source)
        """
    duplicate :: Comonad w => w a -> w (w a)
    -- w with, at each position, w refocused there
    """  #39 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    @_coconut_tco  #39 (line in Coconut source)
    @_coconut_match_params('0 w', {"w": 'T.Any', "return": 'T.Any'})  #43 (line in Coconut source)
    def duplicate(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #39 (line in Coconut source)
        """
    duplicate :: Comonad w => w a -> w (w a)
    -- w with, at each position, w refocused there
    """  #39 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #39 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #39 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #39 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #39 (line in Coconut source)
        if TYPE_CHECKING:  #39 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #39 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #39 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #39 (line in Coconut source)
        if not _coconut_match_check_1:  #45 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #45 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #45 (line in Coconut source)
            if TYPE_CHECKING:  #45 (line in Coconut source)
                w = _coconut_sentinel  #45 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("w" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("w")  #45 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_2  #45 (line in Coconut source)
                if not _coconut_match_kwargs:  #45 (line in Coconut source)
                    _coconut_match_check_1 = True  #45 (line in Coconut source)
            if _coconut_match_check_1:  #45 (line in Coconut source)
                if _coconut_match_set_name_w is not _coconut_sentinel:  #45 (line in Coconut source)
                    w = _coconut_match_set_name_w  #45 (line in Coconut source)
            if _coconut_match_check_1 and not ((defines)(w, "__duplicate__")):  #45 (line in Coconut source)
                _coconut_match_check_1 = False  #45 (line in Coconut source)

            if _coconut_match_check_1:  #45 (line in Coconut source)

                    if TYPE_CHECKING:  #45 (line in Coconut source)
                        assert (defines)(w, "__duplicate__")  #45 (line in Coconut source)
                    return _coconut_tail_call_of(method(w, "__duplicate__"))()  #45 (line in Coconut source)

        if not _coconut_match_check_1:  #46 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #46 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #46 (line in Coconut source)
            if TYPE_CHECKING:  #46 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #46 (line in Coconut source)
                w = _coconut_sentinel  #46 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("w" in _coconut_match_kwargs)):  #46 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("w")  #46 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_3  #46 (line in Coconut source)
                if not _coconut_match_kwargs:  #46 (line in Coconut source)
                    _coconut_match_check_1 = True  #46 (line in Coconut source)
            if _coconut_match_check_1:  #46 (line in Coconut source)
                if _coconut_match_set_name_w is not _coconut_sentinel:  #46 (line in Coconut source)
                    w = _coconut_match_set_name_w  #46 (line in Coconut source)
            if _coconut_match_check_1 and not ((defines)(w, "__extend__")):  #46 (line in Coconut source)
                _coconut_match_check_1 = False  #46 (line in Coconut source)

            if _coconut_match_check_1:  #46 (line in Coconut source)

                    if TYPE_CHECKING:  #46 (line in Coconut source)
                        assert (defines)(w, "__extend__")  #46 (line in Coconut source)
                    return _coconut_tail_call_of(method(w, "__extend__"))(ident)  #46 (line in Coconut source)

        if not _coconut_match_check_1:  #47 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #47 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #47 (line in Coconut source)
            if TYPE_CHECKING:  #47 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #47 (line in Coconut source)
                w = _coconut_sentinel  #47 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("w" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("w")  #47 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_4  #47 (line in Coconut source)
                if not _coconut_match_kwargs:  #47 (line in Coconut source)
                    _coconut_match_check_1 = True  #47 (line in Coconut source)
            if _coconut_match_check_1:  #47 (line in Coconut source)
                if _coconut_match_set_name_w is not _coconut_sentinel:  #47 (line in Coconut source)
                    w = _coconut_match_set_name_w  #47 (line in Coconut source)

            if _coconut_match_check_1:  #47 (line in Coconut source)

                    raise TypeError("no Comonad instance for {_coconut_format_0}".format(_coconut_format_0=(type(w).__name__)))  #48 (line in Coconut source)



        if _coconut_match_check_1 is False:  #39 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def duplicate:', _coconut_match_args)  #39 (line in Coconut source)




if TYPE_CHECKING:  #51 (line in Coconut source)
    @_coconut_tco  #51 (line in Coconut source)
    def extend(func: _coconut.typing.Callable[[T.Any], T.Any], w: T.Any) -> T.Any:  #51 (line in Coconut source)
        """
    extend :: Comonad w => (w a -> b) -> w a -> w b
    -- func applied at every position, to w refocused there
    """  #51 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    @_coconut_tco  #51 (line in Coconut source)
    @_coconut_match_params('0 func, w', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "w": 'T.Any', "return": 'T.Any'})  #55 (line in Coconut source)
    def extend(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #51 (line in Coconut source)
        """
    extend :: Comonad w => (w a -> b) -> w a -> w b
    -- func applied at every position, to w refocused there
    """  #51 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #51 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #51 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #51 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #51 (line in Coconut source)
        if TYPE_CHECKING:  #51 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #51 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #51 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #51 (line in Coconut source)
        if not _coconut_match_check_2:  #57 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #57 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #57 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #57 (line in Coconut source)
            if TYPE_CHECKING:  #57 (line in Coconut source)
                func = _coconut_sentinel  #57 (line in Coconut source)
                w = _coconut_sentinel  #57 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("w" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #57 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("w")  #57 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_5  #57 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_6  #57 (line in Coconut source)
                if not _coconut_match_kwargs:  #57 (line in Coconut source)
                    _coconut_match_check_2 = True  #57 (line in Coconut source)
            if _coconut_match_check_2:  #57 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #57 (line in Coconut source)
                    func = _coconut_match_set_name_func  #57 (line in Coconut source)
                if _coconut_match_set_name_w is not _coconut_sentinel:  #57 (line in Coconut source)
                    w = _coconut_match_set_name_w  #57 (line in Coconut source)
            if _coconut_match_check_2 and not ((defines)(w, "__extend__")):  #57 (line in Coconut source)
                _coconut_match_check_2 = False  #57 (line in Coconut source)

            if _coconut_match_check_2:  #57 (line in Coconut source)

                    if TYPE_CHECKING:  #57 (line in Coconut source)
                        assert (defines)(w, "__extend__")  #57 (line in Coconut source)
                    return _coconut_tail_call_of(method(w, "__extend__"))(func)  #57 (line in Coconut source)

        if not _coconut_match_check_2:  #58 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #58 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #58 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #58 (line in Coconut source)
            if TYPE_CHECKING:  #58 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #58 (line in Coconut source)
                func = _coconut_sentinel  #58 (line in Coconut source)
                w = _coconut_sentinel  #58 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("w" in _coconut_match_kwargs)):  #58 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #58 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("w")  #58 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_7  #58 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_8  #58 (line in Coconut source)
                if not _coconut_match_kwargs:  #58 (line in Coconut source)
                    _coconut_match_check_2 = True  #58 (line in Coconut source)
            if _coconut_match_check_2:  #58 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #58 (line in Coconut source)
                    func = _coconut_match_set_name_func  #58 (line in Coconut source)
                if _coconut_match_set_name_w is not _coconut_sentinel:  #58 (line in Coconut source)
                    w = _coconut_match_set_name_w  #58 (line in Coconut source)

            if _coconut_match_check_2:  #58 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(func, duplicate(w))  #58 (line in Coconut source)



        if _coconut_match_check_2 is False:  #51 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def extend:', _coconut_match_args)  #51 (line in Coconut source)




@_coconut_tco  #61 (line in Coconut source)
def extendFlipped(w: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #61 (line in Coconut source)
    """
    (=>>) :: Comonad w => w a -> (w a -> b) -> w b
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(extend)(func, w)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extendFlipped)  #61 (line in Coconut source)


def cokleisli(f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> (_coconut.typing.Callable[[T.Any], T.Any]):  #68 (line in Coconut source)
    """
    (=>=) :: Comonad w => (w a -> b) -> (w b -> c) -> w a -> c
    -- composition of co-Kleisli arrows, left to right
    """  #72 (line in Coconut source)
    return lambda w: g(extend(f, w))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cokleisli)  #68 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def cokleisliFrom(g: _coconut.typing.Callable[[T.Any], T.Any], f: _coconut.typing.Callable[[T.Any], T.Any]) -> (_coconut.typing.Callable[[T.Any], T.Any]):  #76 (line in Coconut source)
    """
    (=<=) :: Comonad w => (w b -> c) -> (w a -> b) -> w a -> c
    -- composition of co-Kleisli arrows, right to left
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(cokleisli)(f, g)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cokleisliFrom)  #76 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def liftW(func: _coconut.typing.Callable[[T.Any], T.Any], w: T.Any) -> T.Any:  #84 (line in Coconut source)
    """
    liftW :: Comonad w => (a -> b) -> w a -> w b
    -- fmap, defined from extend
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(extend)(_coconut_forward_compose(extract, func), w)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftW)  #84 (line in Coconut source)


_coconut_op_U3d_U3e_U3e = extendFlipped  #96 (line in Coconut source)
_coconut_op_U3d_U3e_U3d = cokleisli  #97 (line in Coconut source)
_coconut_op_U3d_U3c_U3d = cokleisliFrom  #98 (line in Coconut source)
_coconut_op_U3c_U3c_U3c_U3d = extend  #99 (line in Coconut source)


__all__ = ["extract", "duplicate", "extend", "extendFlipped", "cokleisli", "cokleisliFrom", "liftW", "_coconut_op_U3d_U3e_U3e", "_coconut_op_U3d_U3e_U3d", "_coconut_op_U3d_U3c_U3d", "_coconut_op_U3c_U3c_U3c_U3d"]  #102 (line in Coconut source)
