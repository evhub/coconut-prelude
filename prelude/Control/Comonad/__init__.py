#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x45027a79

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

A ComonadApply can also zip two structures together, with (<@>), liftW2,
and liftW3.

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



if TYPE_CHECKING:  #25 (line in Coconut source)
    import typing as T  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    try:  #25 (line in Coconut source)
        T = _coconut.typing  #25 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #25 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #25 (line in Coconut source)

from prelude.base.instances import defines  #27 (line in Coconut source)
from prelude.base.instances import method  #27 (line in Coconut source)
from prelude.base.classes import fmap  #28 (line in Coconut source)
from prelude.base.classes import ap  #28 (line in Coconut source)
from prelude.base.classes import asTypeOf  #28 (line in Coconut source)
from prelude.base.classes import Monadic  #28 (line in Coconut source)
from prelude.base.newtype import Wrapper  #29 (line in Coconut source)


if TYPE_CHECKING:  #32 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    def extract(w: T.Any) -> T.Any:  #32 (line in Coconut source)
        """
    extract :: Comonad w => w a -> a
    -- the value in focus
    """  #32 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    @_coconut_match_params('0 w', {"w": 'T.Any', "return": 'T.Any'})  #36 (line in Coconut source)
    def extract(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #32 (line in Coconut source)
        """
    extract :: Comonad w => w a -> a
    -- the value in focus
    """  #32 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #32 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #32 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #32 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #32 (line in Coconut source)
        if TYPE_CHECKING:  #32 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #32 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #32 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #32 (line in Coconut source)
        if not _coconut_match_check_0:  #38 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #38 (line in Coconut source)
            if TYPE_CHECKING:  #38 (line in Coconut source)
                w = _coconut_sentinel  #38 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("w" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("w")  #38 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_0  #38 (line in Coconut source)
                if not _coconut_match_kwargs:  #38 (line in Coconut source)
                    _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                if _coconut_match_set_name_w is not _coconut_sentinel:  #38 (line in Coconut source)
                    w = _coconut_match_set_name_w  #38 (line in Coconut source)
            if _coconut_match_check_0 and not ((defines)(w, "__extract__")):  #38 (line in Coconut source)
                _coconut_match_check_0 = False  #38 (line in Coconut source)

            if _coconut_match_check_0:  #38 (line in Coconut source)

                    if TYPE_CHECKING:  #38 (line in Coconut source)
                        assert (defines)(w, "__extract__")  #38 (line in Coconut source)
                    return _coconut_tail_call_of(method(w, "__extract__"))()  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #39 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #39 (line in Coconut source)
            if TYPE_CHECKING:  #39 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #39 (line in Coconut source)
                w = _coconut_sentinel  #39 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("w" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("w")  #39 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_1  #39 (line in Coconut source)
                if not _coconut_match_kwargs:  #39 (line in Coconut source)
                    _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                if _coconut_match_set_name_w is not _coconut_sentinel:  #39 (line in Coconut source)
                    w = _coconut_match_set_name_w  #39 (line in Coconut source)

            if _coconut_match_check_0:  #39 (line in Coconut source)

                    raise TypeError("no Comonad instance for {_coconut_format_0}".format(_coconut_format_0=(type(w).__name__)))  #40 (line in Coconut source)



        if _coconut_match_check_0 is False:  #32 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def extract:', _coconut_match_args)  #32 (line in Coconut source)




if TYPE_CHECKING:  #43 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    def duplicate(w: T.Any) -> T.Any:  #43 (line in Coconut source)
        """
    duplicate :: Comonad w => w a -> w (w a)
    -- w with, at each position, w refocused there
    """  #43 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    @_coconut_match_params('0 w', {"w": 'T.Any', "return": 'T.Any'})  #47 (line in Coconut source)
    def duplicate(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #43 (line in Coconut source)
        """
    duplicate :: Comonad w => w a -> w (w a)
    -- w with, at each position, w refocused there
    """  #43 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #43 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #43 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #43 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #43 (line in Coconut source)
        if TYPE_CHECKING:  #43 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #43 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #43 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #43 (line in Coconut source)
        if not _coconut_match_check_1:  #49 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #49 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #49 (line in Coconut source)
            if TYPE_CHECKING:  #49 (line in Coconut source)
                w = _coconut_sentinel  #49 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("w" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("w")  #49 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_2  #49 (line in Coconut source)
                if not _coconut_match_kwargs:  #49 (line in Coconut source)
                    _coconut_match_check_1 = True  #49 (line in Coconut source)
            if _coconut_match_check_1:  #49 (line in Coconut source)
                if _coconut_match_set_name_w is not _coconut_sentinel:  #49 (line in Coconut source)
                    w = _coconut_match_set_name_w  #49 (line in Coconut source)
            if _coconut_match_check_1 and not ((defines)(w, "__duplicate__")):  #49 (line in Coconut source)
                _coconut_match_check_1 = False  #49 (line in Coconut source)

            if _coconut_match_check_1:  #49 (line in Coconut source)

                    if TYPE_CHECKING:  #49 (line in Coconut source)
                        assert (defines)(w, "__duplicate__")  #49 (line in Coconut source)
                    return _coconut_tail_call_of(method(w, "__duplicate__"))()  #49 (line in Coconut source)

        if not _coconut_match_check_1:  #50 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #50 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #50 (line in Coconut source)
            if TYPE_CHECKING:  #50 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #50 (line in Coconut source)
                w = _coconut_sentinel  #50 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("w" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("w")  #50 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_3  #50 (line in Coconut source)
                if not _coconut_match_kwargs:  #50 (line in Coconut source)
                    _coconut_match_check_1 = True  #50 (line in Coconut source)
            if _coconut_match_check_1:  #50 (line in Coconut source)
                if _coconut_match_set_name_w is not _coconut_sentinel:  #50 (line in Coconut source)
                    w = _coconut_match_set_name_w  #50 (line in Coconut source)
            if _coconut_match_check_1 and not ((defines)(w, "__extend__")):  #50 (line in Coconut source)
                _coconut_match_check_1 = False  #50 (line in Coconut source)

            if _coconut_match_check_1:  #50 (line in Coconut source)

                    if TYPE_CHECKING:  #50 (line in Coconut source)
                        assert (defines)(w, "__extend__")  #50 (line in Coconut source)
                    return _coconut_tail_call_of(method(w, "__extend__"))(ident)  #50 (line in Coconut source)

        if not _coconut_match_check_1:  #51 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #51 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #51 (line in Coconut source)
            if TYPE_CHECKING:  #51 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #51 (line in Coconut source)
                w = _coconut_sentinel  #51 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("w" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("w")  #51 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_4  #51 (line in Coconut source)
                if not _coconut_match_kwargs:  #51 (line in Coconut source)
                    _coconut_match_check_1 = True  #51 (line in Coconut source)
            if _coconut_match_check_1:  #51 (line in Coconut source)
                if _coconut_match_set_name_w is not _coconut_sentinel:  #51 (line in Coconut source)
                    w = _coconut_match_set_name_w  #51 (line in Coconut source)

            if _coconut_match_check_1:  #51 (line in Coconut source)

                    raise TypeError("no Comonad instance for {_coconut_format_0}".format(_coconut_format_0=(type(w).__name__)))  #52 (line in Coconut source)



        if _coconut_match_check_1 is False:  #43 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def duplicate:', _coconut_match_args)  #43 (line in Coconut source)




if TYPE_CHECKING:  #55 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    def extend(func: _coconut.typing.Callable[[T.Any], T.Any], w: T.Any) -> T.Any:  #55 (line in Coconut source)
        """
    extend :: Comonad w => (w a -> b) -> w a -> w b
    -- func applied at every position, to w refocused there
    """  #55 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    @_coconut_match_params('0 func, w', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "w": 'T.Any', "return": 'T.Any'})  #59 (line in Coconut source)
    def extend(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #55 (line in Coconut source)
        """
    extend :: Comonad w => (w a -> b) -> w a -> w b
    -- func applied at every position, to w refocused there
    """  #55 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #55 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #55 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #55 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #55 (line in Coconut source)
        if TYPE_CHECKING:  #55 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #55 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #55 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #55 (line in Coconut source)
        if not _coconut_match_check_2:  #61 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #61 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #61 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #61 (line in Coconut source)
            if TYPE_CHECKING:  #61 (line in Coconut source)
                func = _coconut_sentinel  #61 (line in Coconut source)
                w = _coconut_sentinel  #61 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("w" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #61 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("w")  #61 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_5  #61 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_6  #61 (line in Coconut source)
                if not _coconut_match_kwargs:  #61 (line in Coconut source)
                    _coconut_match_check_2 = True  #61 (line in Coconut source)
            if _coconut_match_check_2:  #61 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #61 (line in Coconut source)
                    func = _coconut_match_set_name_func  #61 (line in Coconut source)
                if _coconut_match_set_name_w is not _coconut_sentinel:  #61 (line in Coconut source)
                    w = _coconut_match_set_name_w  #61 (line in Coconut source)
            if _coconut_match_check_2 and not ((defines)(w, "__extend__")):  #61 (line in Coconut source)
                _coconut_match_check_2 = False  #61 (line in Coconut source)

            if _coconut_match_check_2:  #61 (line in Coconut source)

                    if TYPE_CHECKING:  #61 (line in Coconut source)
                        assert (defines)(w, "__extend__")  #61 (line in Coconut source)
                    return _coconut_tail_call_of(method(w, "__extend__"))(func)  #61 (line in Coconut source)

        if not _coconut_match_check_2:  #62 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #62 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #62 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #62 (line in Coconut source)
            if TYPE_CHECKING:  #62 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #62 (line in Coconut source)
                func = _coconut_sentinel  #62 (line in Coconut source)
                w = _coconut_sentinel  #62 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("w" in _coconut_match_kwargs)):  #62 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #62 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("w")  #62 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_7  #62 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_8  #62 (line in Coconut source)
                if not _coconut_match_kwargs:  #62 (line in Coconut source)
                    _coconut_match_check_2 = True  #62 (line in Coconut source)
            if _coconut_match_check_2:  #62 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #62 (line in Coconut source)
                    func = _coconut_match_set_name_func  #62 (line in Coconut source)
                if _coconut_match_set_name_w is not _coconut_sentinel:  #62 (line in Coconut source)
                    w = _coconut_match_set_name_w  #62 (line in Coconut source)

            if _coconut_match_check_2:  #62 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(func, duplicate(w))  #62 (line in Coconut source)



        if _coconut_match_check_2 is False:  #55 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def extend:', _coconut_match_args)  #55 (line in Coconut source)




@_coconut_tco  #65 (line in Coconut source)
def extendFlipped(w: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #65 (line in Coconut source)
    """
    (=>>) :: Comonad w => w a -> (w a -> b) -> w b
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(extend)(func, w)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extendFlipped)  #65 (line in Coconut source)


def cokleisli(f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> (_coconut.typing.Callable[[T.Any], T.Any]):  #72 (line in Coconut source)
    """
    (=>=) :: Comonad w => (w a -> b) -> (w b -> c) -> w a -> c
    -- composition of co-Kleisli arrows, left to right
    """  #76 (line in Coconut source)
    return lambda w: g(extend(f, w))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cokleisli)  #72 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def cokleisliFrom(g: _coconut.typing.Callable[[T.Any], T.Any], f: _coconut.typing.Callable[[T.Any], T.Any]) -> (_coconut.typing.Callable[[T.Any], T.Any]):  #80 (line in Coconut source)
    """
    (=<=) :: Comonad w => (w b -> c) -> (w a -> b) -> w a -> c
    -- composition of co-Kleisli arrows, right to left
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(cokleisli)(f, g)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cokleisliFrom)  #80 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def liftW(func: _coconut.typing.Callable[[T.Any], T.Any], w: T.Any) -> T.Any:  #88 (line in Coconut source)
    """
    liftW :: Comonad w => (a -> b) -> w a -> w b
    -- fmap, defined from extend
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(extend)(_coconut_forward_compose(extract, func), w)  #93 (line in Coconut source)


# ComonadApply:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftW)  #88 (line in Coconut source)


if TYPE_CHECKING:  #99 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    def capply(wf: T.Any, w: T.Any) -> T.Any:  #99 (line in Coconut source)
        """
    (<@>) :: ComonadApply w => w (a -> b) -> w a -> w b
    -- zips two structures together: (<*>), except for the types (such as
    --  Env, Store, and Traced) that have a __capply__(self, other) method
    """  #99 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #99 (line in Coconut source)
else:  #99 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    @_coconut_match_params('0 wf, w', {"wf": 'T.Any', "w": 'T.Any', "return": 'T.Any'})  #104 (line in Coconut source)
    def capply(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #99 (line in Coconut source)
        """
    (<@>) :: ComonadApply w => w (a -> b) -> w a -> w b
    -- zips two structures together: (<*>), except for the types (such as
    --  Env, Store, and Traced) that have a __capply__(self, other) method
    """  #99 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #99 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #99 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #99 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #99 (line in Coconut source)
        if TYPE_CHECKING:  #99 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #99 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #99 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #99 (line in Coconut source)
        if not _coconut_match_check_3:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #106 (line in Coconut source)
            _coconut_match_set_name_wf = _coconut_sentinel  #106 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #106 (line in Coconut source)
            if TYPE_CHECKING:  #106 (line in Coconut source)
                wf = _coconut_sentinel  #106 (line in Coconut source)
                w = _coconut_sentinel  #106 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("wf" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("w" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("wf")  #106 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("w")  #106 (line in Coconut source)
                _coconut_match_set_name_wf = _coconut_match_temp_9  #106 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_10  #106 (line in Coconut source)
                if not _coconut_match_kwargs:  #106 (line in Coconut source)
                    _coconut_match_check_3 = True  #106 (line in Coconut source)
            if _coconut_match_check_3:  #106 (line in Coconut source)
                if _coconut_match_set_name_wf is not _coconut_sentinel:  #106 (line in Coconut source)
                    wf = _coconut_match_set_name_wf  #106 (line in Coconut source)
                if _coconut_match_set_name_w is not _coconut_sentinel:  #106 (line in Coconut source)
                    w = _coconut_match_set_name_w  #106 (line in Coconut source)
            if _coconut_match_check_3 and not ((defines)(wf, "__capply__")):  #106 (line in Coconut source)
                _coconut_match_check_3 = False  #106 (line in Coconut source)

            if _coconut_match_check_3:  #106 (line in Coconut source)

                    if TYPE_CHECKING:  #106 (line in Coconut source)
                        assert (defines)(wf, "__capply__")  #106 (line in Coconut source)
                    return _coconut_tail_call_of(method(wf, "__capply__"))(w)  #106 (line in Coconut source)

        if not _coconut_match_check_3:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #107 (line in Coconut source)
            _coconut_match_set_name_wf = _coconut_sentinel  #107 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #107 (line in Coconut source)
            if TYPE_CHECKING:  #107 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #107 (line in Coconut source)
                wf = _coconut_sentinel  #107 (line in Coconut source)
                w = _coconut_sentinel  #107 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("wf" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("w" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("wf")  #107 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("w")  #107 (line in Coconut source)
                _coconut_match_set_name_wf = _coconut_match_temp_11  #107 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_12  #107 (line in Coconut source)
                if not _coconut_match_kwargs:  #107 (line in Coconut source)
                    _coconut_match_check_3 = True  #107 (line in Coconut source)
            if _coconut_match_check_3:  #107 (line in Coconut source)
                if _coconut_match_set_name_wf is not _coconut_sentinel:  #107 (line in Coconut source)
                    wf = _coconut_match_set_name_wf  #107 (line in Coconut source)
                if _coconut_match_set_name_w is not _coconut_sentinel:  #107 (line in Coconut source)
                    w = _coconut_match_set_name_w  #107 (line in Coconut source)

            if _coconut_match_check_3:  #107 (line in Coconut source)

                    return _coconut_tail_call_of(ap)(wf, w)  #107 (line in Coconut source)



        if _coconut_match_check_3 is False:  #99 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def capply:', _coconut_match_args)  #99 (line in Coconut source)




@_coconut_tco  #110 (line in Coconut source)
def capplyFlipped(w: T.Any, wf: T.Any) -> T.Any:  #110 (line in Coconut source)
    """
    (<@@>) :: ComonadApply w => w a -> w (a -> b) -> w b
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(liftW2)(lambda x, f: f(x), w, wf)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(capplyFlipped)  #110 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def capplyRight(w1: T.Any, w2: T.Any) -> T.Any:  #117 (line in Coconut source)
    """
    (@>) :: ComonadApply w => w a -> w b -> w b
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(liftW2)(lambda _, y: y, w1, w2)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(capplyRight)  #117 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def capplyLeft(w1: T.Any, w2: T.Any) -> T.Any:  #124 (line in Coconut source)
    """
    (<@) :: ComonadApply w => w a -> w b -> w a
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(liftW2)(lambda x, _: x, w1, w2)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(capplyLeft)  #124 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def liftW2(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], w1: T.Any, w2: T.Any) -> T.Any:  #131 (line in Coconut source)
    """
    liftW2 :: ComonadApply w => (a -> b -> c) -> w a -> w b -> w c
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(capply)(fmap(lambda x: _coconut_partial(func, x), w1), w2)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftW2)  #131 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def liftW3(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], w1: T.Any, w2: T.Any, w3: T.Any) -> T.Any:  #138 (line in Coconut source)
    """
    liftW3 :: ComonadApply w => (a -> b -> c -> d) -> w a -> w b -> w c -> w d
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(capply)(liftW2(lambda x, y: _coconut_partial(func, x, y), w1, w2), w3)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftW3)  #138 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def wfix(w: T.Any) -> T.Any:  #145 (line in Coconut source)
    """
    wfix :: Comonad w => w (w a -> a) -> a
    -- the value in focus, when each position holds a function that
    --  computes its value from everyone's values, as in a spreadsheet.
    --  Python is strict, so this only works for the comonads whose values
    --  are computed when they're looked at (Store, Traced, and lazy
    --  Cofrees): wfix(store(cell, "A1"))
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(extract(w))(extend(wfix, w))  #154 (line in Coconut source)


# Cokleisli arrows:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wfix)  #145 (line in Coconut source)


class Cokleisli(_coconut.typing.NamedTuple("Cokleisli", [("runCokleisli", '_coconut.typing.Callable[[T.Any], T.Any]')]), Monadic[T.Any], Wrapper):  #160 (line in Coconut source)
    """
    newtype Cokleisli w a b = Cokleisli {runCokleisli :: w a -> b}
    -- the arrows of a comonad (for Control.Arrow's functions), and a
    --  Monad in b
    """  #165 (line in Coconut source)

    __slots__ = ()  #160 (line in Coconut source)
    _coconut_is_data = True  #160 (line in Coconut source)
    __match_args__ = ('runCokleisli',)  #160 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #160 (line in Coconut source)
    def __eq__(self, other):  #160 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #160 (line in Coconut source)
    def __hash__(self):  #160 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #160 (line in Coconut source)
    if not TYPE_CHECKING:  #160 (line in Coconut source)
        runCokleisli: _coconut.typing.Callable[[T.Any], T.Any]  #160 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #160 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #160 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #160 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #160 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #160 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runCokleisli,) = _coconut.data_field_getters(1)  #160 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #160 (line in Coconut source)

    @staticmethod  #167 (line in Coconut source)
    def __arr__(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Cokleisli:  #168 (line in Coconut source)
        return Cokleisli(_coconut_base_compose(extract, (func, 0, False)))  #168 (line in Coconut source)


    def __andThen__(self, other: Cokleisli) -> Cokleisli:  #170 (line in Coconut source)
        return Cokleisli(cokleisli(self.runCokleisli, other.runCokleisli))  #170 (line in Coconut source)


    def __first__(self) -> Cokleisli:  #172 (line in Coconut source)
        return Cokleisli(lambda w: (self.runCokleisli(fmap(_coconut.operator.itemgetter((0)), w)), extract(w)[1]))  #173 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> Cokleisli:  #175 (line in Coconut source)
        return Cokleisli(_coconut_base_compose(self.runCokleisli, (func, 0, False)))  #175 (line in Coconut source)


    @staticmethod  #177 (line in Coconut source)
    def __pure__(x: T.Any) -> Cokleisli:  #178 (line in Coconut source)
        return Cokleisli(const(x))  #178 (line in Coconut source)


    def __bind__(self, func: T.Any) -> Cokleisli:  #180 (line in Coconut source)
        return Cokleisli(lambda w: ((asTypeOf)(func(self.runCokleisli(w)), self)).runCokleisli(w))  #181 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runCokleisli',))  #181 (line in Coconut source)

runCokleisli = ((lambda _coconut_obj: _coconut_obj.runCokleisli) if TYPE_CHECKING else _coconut.operator.attrgetter("runCokleisli"))  #184 (line in Coconut source)


_coconut_op_U3c_U40_U3e = capply  #191 (line in Coconut source)
_coconut_op_U3c_U40_U40_U3e = capplyFlipped  #192 (line in Coconut source)
_coconut_op_U40_U3e = capplyRight  #193 (line in Coconut source)
_coconut_op_U3c_U40 = capplyLeft  #194 (line in Coconut source)


_coconut_op_U3d_U3e_U3e = extendFlipped  #201 (line in Coconut source)
_coconut_op_U3d_U3e_U3d = cokleisli  #202 (line in Coconut source)
_coconut_op_U3d_U3c_U3d = cokleisliFrom  #203 (line in Coconut source)
_coconut_op_U3c_U3c_U3c_U3d = extend  #204 (line in Coconut source)


__all__ = ["extract", "duplicate", "extend", "extendFlipped", "cokleisli", "cokleisliFrom", "liftW", "_coconut_op_U3d_U3e_U3e", "_coconut_op_U3d_U3e_U3d", "_coconut_op_U3d_U3c_U3d", "_coconut_op_U3c_U3c_U3c_U3d", "capply", "capplyFlipped", "capplyRight", "capplyLeft", "liftW2", "liftW3", "wfix", "Cokleisli", "runCokleisli", "_coconut_op_U3c_U40_U3e", "_coconut_op_U3c_U40_U40_U3e", "_coconut_op_U40_U3e", "_coconut_op_U3c_U40"]  #207 (line in Coconut source)
