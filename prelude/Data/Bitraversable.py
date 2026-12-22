#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x418f24a7

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../prelude-source/Data/Bitraversable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Bitraversable: traversals over both arguments of a Bifunctor.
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

from prelude.base.instances import defines  #7 (line in Coconut source)
from prelude.base.instances import method  #7 (line in Coconut source)
from prelude.base.types import Left  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #9 (line in Coconut source)
from prelude.base.classes import fmap  #10 (line in Coconut source)
from prelude.base.classes import liftA2  #10 (line in Coconut source)
from prelude.base.classes import pure  #10 (line in Coconut source)
from prelude.base.foldable import mapAccumR  #11 (line in Coconut source)
from prelude.Control.Monad.State import State  #12 (line in Coconut source)
from prelude.Control.Monad.State import runState  #12 (line in Coconut source)
from prelude.Control.Monad.Trans.State import StateT  #13 (line in Coconut source)
from prelude.Control.Monad.Trans.State import runStateT  #13 (line in Coconut source)
from prelude.Data.Bifoldable import _bitoList  #14 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #15 (line in Coconut source)
from prelude.Data.Functor.Const import getConst  #15 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #16 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #16 (line in Coconut source)


if TYPE_CHECKING:  #19 (line in Coconut source)
    @_coconut_tco  #19 (line in Coconut source)
    def bitraverse(f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #19 (line in Coconut source)
        """
    bitraverse :: Applicative f => (a -> f c) -> (b -> f d) -> t a b -> f (t c d)
    """  #19 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    @_coconut_tco  #19 (line in Coconut source)
    @_coconut_match_params('0 f, g, x', {"f": '_coconut.typing.Callable[[T.Any], T.Any]', "g": '_coconut.typing.Callable[[T.Any], T.Any]', "x": 'T.Any', "return": 'T.Any'})  #22 (line in Coconut source)
    def bitraverse(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #19 (line in Coconut source)
        """
    bitraverse :: Applicative f => (a -> f c) -> (b -> f d) -> t a b -> f (t c d)
    """  #19 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #19 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #19 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #19 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #19 (line in Coconut source)
        if TYPE_CHECKING:  #19 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #19 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #19 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #19 (line in Coconut source)
        if not _coconut_match_check_0:  #24 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #24 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #24 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #24 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #24 (line in Coconut source)
            if TYPE_CHECKING:  #24 (line in Coconut source)
                f = _coconut_sentinel  #24 (line in Coconut source)
                g = _coconut_sentinel  #24 (line in Coconut source)
                x = _coconut_sentinel  #24 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #24 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #24 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #24 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #24 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_0  #24 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_1  #24 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #24 (line in Coconut source)
                if not _coconut_match_kwargs:  #24 (line in Coconut source)
                    _coconut_match_check_0 = True  #24 (line in Coconut source)
            if _coconut_match_check_0:  #24 (line in Coconut source)
                if _coconut_match_set_name_f is not _coconut_sentinel:  #24 (line in Coconut source)
                    f = _coconut_match_set_name_f  #24 (line in Coconut source)
                if _coconut_match_set_name_g is not _coconut_sentinel:  #24 (line in Coconut source)
                    g = _coconut_match_set_name_g  #24 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #24 (line in Coconut source)
                    x = _coconut_match_set_name_x  #24 (line in Coconut source)
            if _coconut_match_check_0 and not ((defines)(x, "__bitraverse__")):  #24 (line in Coconut source)
                _coconut_match_check_0 = False  #24 (line in Coconut source)

            if _coconut_match_check_0:  #24 (line in Coconut source)

                    if TYPE_CHECKING:  #24 (line in Coconut source)
                        assert (defines)(x, "__bitraverse__")  #24 (line in Coconut source)
                    return _coconut_tail_call_of(method(x, "__bitraverse__"))(f, g)  #24 (line in Coconut source)

        if not _coconut_match_check_0:  #25 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 3)) and (_coconut.isinstance(_coconut_match_args[2], Left)):  #25 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #25 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #25 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #25 (line in Coconut source)
                if TYPE_CHECKING:  #25 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #25 (line in Coconut source)
                    f = _coconut_sentinel  #25 (line in Coconut source)
                    a = _coconut_sentinel  #25 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("f" not in _coconut_match_kwargs):  #25 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_args[0]  #25 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[2]  #25 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Left):  #25 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Left, 'Left', 1)  #25 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #25 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_4[0]  #25 (line in Coconut source)
                            if not _coconut_match_kwargs:  #25 (line in Coconut source)
                                _coconut_match_check_0 = True  #25 (line in Coconut source)
                if _coconut_match_check_0:  #25 (line in Coconut source)
                    if _coconut_match_set_name_f is not _coconut_sentinel:  #25 (line in Coconut source)
                        f = _coconut_match_set_name_f  #25 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #25 (line in Coconut source)
                        a = _coconut_match_set_name_a  #25 (line in Coconut source)

            if _coconut_match_check_0:  #25 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(Left, f(a))  #25 (line in Coconut source)

        if not _coconut_match_check_0:  #26 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 3)) and (_coconut.isinstance(_coconut_match_args[2], Right)):  #26 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #26 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #26 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #26 (line in Coconut source)
                if TYPE_CHECKING:  #26 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #26 (line in Coconut source)
                    g = _coconut_sentinel  #26 (line in Coconut source)
                    b = _coconut_sentinel  #26 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("g" not in _coconut_match_kwargs):  #26 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_args[1]  #26 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[2]  #26 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, Right):  #26 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Right, 'Right', 1)  #26 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #26 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_6[0]  #26 (line in Coconut source)
                            if not _coconut_match_kwargs:  #26 (line in Coconut source)
                                _coconut_match_check_0 = True  #26 (line in Coconut source)
                if _coconut_match_check_0:  #26 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #26 (line in Coconut source)
                        g = _coconut_match_set_name_g  #26 (line in Coconut source)
                    if _coconut_match_set_name_b is not _coconut_sentinel:  #26 (line in Coconut source)
                        b = _coconut_match_set_name_b  #26 (line in Coconut source)

            if _coconut_match_check_0:  #26 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(Right, g(b))  #26 (line in Coconut source)

        if not _coconut_match_check_0:  #27 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #27 (line in Coconut source)
            _coconut_match_temp_7 = False  #27 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #27 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #27 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #27 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #27 (line in Coconut source)
            _coconut_match_set_name_q = _coconut_sentinel  #27 (line in Coconut source)
            _coconut_match_set_name_init = _coconut_sentinel  #27 (line in Coconut source)
            if TYPE_CHECKING:  #27 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #27 (line in Coconut source)
                f = _coconut_sentinel  #27 (line in Coconut source)
                g = _coconut_sentinel  #27 (line in Coconut source)
                x = _coconut_sentinel  #27 (line in Coconut source)
                p = _coconut_sentinel  #27 (line in Coconut source)
                q = _coconut_sentinel  #27 (line in Coconut source)
                init = _coconut_sentinel  #27 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #27 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #27 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #27 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #27 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Iterable):  #27 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_8  #27 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_9  #27 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10  #27 (line in Coconut source)
                    _coconut_match_temp_7 = not (_coconut.isinstance(_coconut_match_temp_10, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence)) or _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)  #27 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut.list(_coconut_match_temp_10)  #27 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_11) >= 2:  #27 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_11[-2]  #27 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_11[-1]  #27 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_11[:-2]  #27 (line in Coconut source)
                        _coconut_match_set_name_init = _coconut_match_temp_12  #27 (line in Coconut source)
                        if not _coconut_match_kwargs:  #27 (line in Coconut source)
                            _coconut_match_check_0 = True  #27 (line in Coconut source)
            if _coconut_match_check_0:  #27 (line in Coconut source)
                if _coconut_match_set_name_f is not _coconut_sentinel:  #27 (line in Coconut source)
                    f = _coconut_match_set_name_f  #27 (line in Coconut source)
                if _coconut_match_set_name_g is not _coconut_sentinel:  #27 (line in Coconut source)
                    g = _coconut_match_set_name_g  #27 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #27 (line in Coconut source)
                    x = _coconut_match_set_name_x  #27 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #27 (line in Coconut source)
                    p = _coconut_match_set_name_p  #27 (line in Coconut source)
                if _coconut_match_set_name_q is not _coconut_sentinel:  #27 (line in Coconut source)
                    q = _coconut_match_set_name_q  #27 (line in Coconut source)
                if _coconut_match_set_name_init is not _coconut_sentinel:  #27 (line in Coconut source)
                    init = _coconut_match_set_name_init  #27 (line in Coconut source)
            if _coconut_match_check_0 and not (_is_plain_tuple(x)):  #27 (line in Coconut source)
                _coconut_match_check_0 = False  #27 (line in Coconut source)
            if _coconut_match_check_0 and (_coconut_match_temp_7):  #27 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def bitraverse:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #27 (line in Coconut source)

            if _coconut_match_check_0:  #27 (line in Coconut source)

                    if TYPE_CHECKING:  #27 (line in Coconut source)
                        assert _is_plain_tuple(x)  #27 (line in Coconut source)
                    return _coconut_tail_call_of(liftA2)(lambda c, d: (*init, c, d), f(p), g(q))  #27 (line in Coconut source)

        if not _coconut_match_check_0:  #28 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #28 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #28 (line in Coconut source)
            if TYPE_CHECKING:  #28 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #28 (line in Coconut source)
                x = _coconut_sentinel  #28 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #28 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #28 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_13  #28 (line in Coconut source)
                if not _coconut_match_kwargs:  #28 (line in Coconut source)
                    _coconut_match_check_0 = True  #28 (line in Coconut source)
            if _coconut_match_check_0:  #28 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #28 (line in Coconut source)
                    x = _coconut_match_set_name_x  #28 (line in Coconut source)

            if _coconut_match_check_0:  #28 (line in Coconut source)

                    raise TypeError("{_coconut_format_0} is not Bitraversable".format(_coconut_format_0=(type(x).__name__)))  #29 (line in Coconut source)



        if _coconut_match_check_0 is False:  #19 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def bitraverse:', _coconut_match_args)  #19 (line in Coconut source)




@_coconut_tco  #32 (line in Coconut source)
def bisequenceA(x: T.Any) -> T.Any:  #32 (line in Coconut source)
    """
    bisequenceA :: Applicative f => t (f a) (f b) -> f (t a b)
    """  #35 (line in Coconut source)
    return _coconut_tail_call_of(bitraverse)(ident, ident, x)  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bisequenceA)  #32 (line in Coconut source)


bisequence = bisequenceA  #39 (line in Coconut source)
bimapM = bitraverse  #40 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def bifor(x: T.Any, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #43 (line in Coconut source)
    """
    bifor :: Applicative f => t a b -> (a -> f c) -> (b -> f d) -> f (t c d)
    """  #46 (line in Coconut source)
    return _coconut_tail_call_of(bitraverse)(f, g, x)  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bifor)  #43 (line in Coconut source)


biforM = bifor  #50 (line in Coconut source)


if TYPE_CHECKING:  #53 (line in Coconut source)
    _Step: _coconut.typing.TypeAlias = '_coconut.typing.Callable[[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]'  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    _Step = _coconut_type_alias('_Step', '_coconut.typing.Callable[[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]', _coconut.globals())  #53 (line in Coconut source)



def bimapAccumL(f: _Step, g: _Step, init: T.Any, x: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #56 (line in Coconut source)
    """
    bimapAccumL :: Bitraversable t => (a -> b -> (a, c)) -> (a -> d -> (a, e)) -> a -> t b d -> (a, t c e)
    -- maps over both arguments while passing an accumulator from left to
    --  right: a traversal in State
    """  #61 (line in Coconut source)
    _coconut_where_step_0 = (lambda h: (lambda a: State(lambda s: h(s, a)[::-1])))  #63 (line in Coconut source)
    _coconut_where_y_0, _coconut_where_acc_0 = (_coconut_complex_partial(runState, {1: init}, 2, ()))(bitraverse(_coconut_where_step_0(f), _coconut_where_step_0(g), x))  #64 (line in Coconut source)


    return (_coconut_where_acc_0, _coconut_where_y_0)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bimapAccumL)  #56 (line in Coconut source)


def bimapAccumR(f: _Step, g: _Step, init: T.Any, x: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #67 (line in Coconut source)
    """
    bimapAccumR :: Bitraversable t => (a -> b -> (a, c)) -> (a -> d -> (a, e)) -> a -> t b d -> (a, t c e)
    """  #70 (line in Coconut source)
    _coconut_where_acc_1, _coconut_where_results_0 = mapAccumR(lambda s, e: (f if (isinstance)(e, Left) else g)(s, e.x), init, _bitoList(x))  #73 (line in Coconut source)
    _coconut_where_put_back_0 = lambda rest, _coconut_where___0: (rest[1:], rest[0])  #74 (line in Coconut source)
    _coconut_where___0, _coconut_where_y_1 = bimapAccumL(_coconut_where_put_back_0, _coconut_where_put_back_0, _coconut_where_results_0, x)  #75 (line in Coconut source)


    return (_coconut_where_acc_1, _coconut_where_y_1)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bimapAccumR)  #67 (line in Coconut source)


def bimapAccumM(f: _coconut.typing.Callable[[T.Any, T.Any], T.Any], g: _coconut.typing.Callable[[T.Any, T.Any], T.Any], init: T.Any, x: T.Any) -> T.Any:  #78 (line in Coconut source)
    """
    bimapAccumM :: (Monad m, Bitraversable t) => (a -> b -> m (a, c)) -> (a -> d -> m (a, e)) -> a -> t b d -> m (a, t c e)
    """  #81 (line in Coconut source)
    _coconut_where_step_1 = (lambda h: (lambda a: StateT(lambda s: (fmap)(_coconut.operator.itemgetter((_coconut.slice(None, None, -1))), h(s, a)))))  #83 (line in Coconut source)


    return (fmap)(_coconut.operator.itemgetter((_coconut.slice(None, None, -1))), (_coconut_complex_partial(runStateT, {1: init}, 2, ()))(bitraverse(_coconut_where_step_1(f), _coconut_where_step_1(g), x)))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bimapAccumM)  #78 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def biforAccumM(init: T.Any, x: T.Any, f: _coconut.typing.Callable[[T.Any, T.Any], T.Any], g: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #86 (line in Coconut source)
    """
    biforAccumM :: (Monad m, Bitraversable t) => a -> t b d -> (a -> b -> m (a, c)) -> (a -> d -> m (a, e)) -> m (a, t c e)
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(bimapAccumM)(f, g, init, x)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biforAccumM)  #86 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def bimapDefault(f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #93 (line in Coconut source)
    """
    bimapDefault :: Bitraversable t => (a -> b) -> (c -> d) -> t a c -> t b d
    -- a __bimap__ for types that define __bitraverse__
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of((runIdentity))(bitraverse(_coconut_base_compose(f, (Identity, 0, False)), _coconut_base_compose(g, (Identity, 0, False)), x))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bimapDefault)  #93 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def bifoldMapDefault(f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #101 (line in Coconut source)
    """
    bifoldMapDefault :: (Bitraversable t, Monoid m) => (a -> m) -> (b -> m) -> t a b -> m
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of((getConst))(bitraverse(_coconut_base_compose(f, (Const, 0, False)), _coconut_base_compose(g, (Const, 0, False)), x))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bifoldMapDefault)  #101 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def firstA(f: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #108 (line in Coconut source)
    """
    firstA :: (Bitraversable t, Applicative f) => (a -> f c) -> t a b -> f (t c b)
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(bitraverse)(f, pure, x)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(firstA)  #108 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def secondA(g: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #115 (line in Coconut source)
    """
    secondA :: (Bitraversable t, Applicative f) => (b -> f c) -> t a b -> f (t a c)
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(bitraverse)(pure, g, x)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(secondA)  #115 (line in Coconut source)


__all__ = ["bitraverse", "bisequenceA", "bisequence", "bimapM", "bifor", "biforM", "bimapAccumL", "bimapAccumR", "bimapAccumM", "biforAccumM", "bimapDefault", "bifoldMapDefault", "firstA", "secondA"]  #122 (line in Coconut source)
