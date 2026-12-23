#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7d610336

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../prelude-source/Data/Profunctor/Rep.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Profunctor.Rep (the profunctors package): profunctors that are the same
as a function to a Functor of their output (Representable), or from one of
their input (Corepresentable).

What a function returns can't be seen from its arguments in tabulate and
cotabulate, so they take something to be like first: any value of the
profunctor, or its type, as in tabulate(Star, x => [x, x]).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #11 (line in Coconut source)

from prelude.base.classes import Monadic  #13 (line in Coconut source)
from prelude.base.classes import ap  #13 (line in Coconut source)
from prelude.base.classes import asTypeOf  #13 (line in Coconut source)
from prelude.base.classes import bind  #13 (line in Coconut source)
from prelude.base.classes import fmap  #13 (line in Coconut source)
from prelude.base.classes import pure  #13 (line in Coconut source)
from prelude.base.instances import defines  #14 (line in Coconut source)
from prelude.base.instances import method  #14 (line in Coconut source)
from prelude.base.instances import noInstance  #14 (line in Coconut source)
from prelude.base.newtype import Wrapper  #15 (line in Coconut source)
from prelude.Control.Arrow import Kleisli  #16 (line in Coconut source)
from prelude.Control.Arrow import loop  #16 (line in Coconut source)
from prelude.Control.Comonad import Cokleisli  #17 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #18 (line in Coconut source)
from prelude.Data.Profunctor import Costar  #19 (line in Coconut source)
from prelude.Data.Profunctor import Forget  #19 (line in Coconut source)
from prelude.Data.Profunctor import Star  #19 (line in Coconut source)
from prelude.Data.Profunctor import dimap  #19 (line in Coconut source)
from prelude.Data.Profunctor import lmap  #19 (line in Coconut source)
from prelude.Data.Profunctor import rmap  #19 (line in Coconut source)
from prelude.Data.Profunctor.Sieve import cosieve  #20 (line in Coconut source)
from prelude.Data.Profunctor.Sieve import sieve  #20 (line in Coconut source)
from prelude.Data.Proxy import Proxy  #21 (line in Coconut source)
from prelude.Data.Tagged import Tagged  #22 (line in Coconut source)


def _is_like(like: T.Any, cls: type) -> bool:  #25 (line in Coconut source)
    return like is cls or (isinstance)(like, cls)  #25 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_like)  #25 (line in Coconut source)


if TYPE_CHECKING:  #28 (line in Coconut source)
    @_coconut_tco  #28 (line in Coconut source)
    def tabulate(like: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #28 (line in Coconut source)
        """
    tabulate :: Representable p => (d -> Rep p c) -> p d c
    -- the profunctor that sieve gives the function back from (for a type of
    --  your own, the __tabulateP__(self, func) method)
    """  #28 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    @_coconut_tco  #28 (line in Coconut source)
    @_coconut_match_params('0 like, func', {"like": 'T.Any', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'})  #33 (line in Coconut source)
    def tabulate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #28 (line in Coconut source)
        """
    tabulate :: Representable p => (d -> Rep p c) -> p d c
    -- the profunctor that sieve gives the function back from (for a type of
    --  your own, the __tabulateP__(self, func) method)
    """  #28 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #28 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #28 (line in Coconut source)

        if TYPE_CHECKING:  #28 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #28 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #28 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #28 (line in Coconut source)
        if not _coconut_match_check_0:  #35 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #35 (line in Coconut source)
            if TYPE_CHECKING:  #35 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_sentinel  #35 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #35 (line in Coconut source)
                like = _coconut_sentinel  #35 (line in Coconut source)
                func = _coconut_sentinel  #35 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #35 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #35 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #35 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_0  #35 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_1  #35 (line in Coconut source)
                if not _coconut_match_kwargs:  #35 (line in Coconut source)
                    _coconut_match_check_0 = True  #35 (line in Coconut source)
            if _coconut_match_check_0:  #35 (line in Coconut source)
                like = _coconut_match_set_name_like  #35 (line in Coconut source)
                func = _coconut_match_set_name_func  #35 (line in Coconut source)
                if (defines)(like, "__tabulateP__"):  #35 (line in Coconut source)

                    return _coconut_tail_call_of(method(like, "__tabulateP__"))(func)  #35 (line in Coconut source)
                else:  #35 (line in Coconut source)
                    _coconut_match_check_0 = False  #35 (line in Coconut source)

        if not _coconut_match_check_0:  #36 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #36 (line in Coconut source)
            if TYPE_CHECKING:  #36 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #36 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_sentinel  #36 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #36 (line in Coconut source)
                like = _coconut_sentinel  #36 (line in Coconut source)
                func = _coconut_sentinel  #36 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #36 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #36 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #36 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_2  #36 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_3  #36 (line in Coconut source)
                if not _coconut_match_kwargs:  #36 (line in Coconut source)
                    _coconut_match_check_0 = True  #36 (line in Coconut source)
            if _coconut_match_check_0:  #36 (line in Coconut source)
                like = _coconut_match_set_name_like  #36 (line in Coconut source)
                func = _coconut_match_set_name_func  #36 (line in Coconut source)
                if _is_like(like, Star):  #36 (line in Coconut source)

                    return _coconut_tail_call_of(Star)(func)  #36 (line in Coconut source)
                else:  #36 (line in Coconut source)
                    _coconut_match_check_0 = False  #36 (line in Coconut source)

        if not _coconut_match_check_0:  #37 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #37 (line in Coconut source)
            if TYPE_CHECKING:  #37 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #37 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_sentinel  #37 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #37 (line in Coconut source)
                like = _coconut_sentinel  #37 (line in Coconut source)
                func = _coconut_sentinel  #37 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #37 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #37 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #37 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_4  #37 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_5  #37 (line in Coconut source)
                if not _coconut_match_kwargs:  #37 (line in Coconut source)
                    _coconut_match_check_0 = True  #37 (line in Coconut source)
            if _coconut_match_check_0:  #37 (line in Coconut source)
                like = _coconut_match_set_name_like  #37 (line in Coconut source)
                func = _coconut_match_set_name_func  #37 (line in Coconut source)
                if _is_like(like, Kleisli):  #37 (line in Coconut source)

                    return _coconut_tail_call_of(Kleisli)(func)  #37 (line in Coconut source)
                else:  #37 (line in Coconut source)
                    _coconut_match_check_0 = False  #37 (line in Coconut source)

        if not _coconut_match_check_0:  #38 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
            if TYPE_CHECKING:  #38 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #38 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_sentinel  #38 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #38 (line in Coconut source)
                like = _coconut_sentinel  #38 (line in Coconut source)
                func = _coconut_sentinel  #38 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #38 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #38 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_6  #38 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_7  #38 (line in Coconut source)
                if not _coconut_match_kwargs:  #38 (line in Coconut source)
                    _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                like = _coconut_match_set_name_like  #38 (line in Coconut source)
                func = _coconut_match_set_name_func  #38 (line in Coconut source)
                if _is_like(like, Forget):  #38 (line in Coconut source)

                    return _coconut_tail_call_of(Forget)(_coconut_base_compose(func, (((lambda _coconut_obj: _coconut_obj.getConst) if TYPE_CHECKING else _coconut.operator.attrgetter("getConst")), 0, False)))  #38 (line in Coconut source)
                else:  #38 (line in Coconut source)
                    _coconut_match_check_0 = False  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
            if TYPE_CHECKING:  #39 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #39 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_sentinel  #39 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #39 (line in Coconut source)
                like = _coconut_sentinel  #39 (line in Coconut source)
                func = _coconut_sentinel  #39 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #39 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #39 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_8  #39 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_9  #39 (line in Coconut source)
                if not _coconut_match_kwargs:  #39 (line in Coconut source)
                    _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                like = _coconut_match_set_name_like  #39 (line in Coconut source)
                func = _coconut_match_set_name_func  #39 (line in Coconut source)
                if callable(like) and not (isinstance)(like, type) and not (defines)(like, "__dimap__"):  #39 (line in Coconut source)

                    return _coconut_base_compose(func, (((lambda _coconut_obj: _coconut_obj.runIdentity) if TYPE_CHECKING else _coconut.operator.attrgetter("runIdentity")), 0, False))  #40 (line in Coconut source)
                else:  #39 (line in Coconut source)
                    _coconut_match_check_0 = False  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #41 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #41 (line in Coconut source)
            if TYPE_CHECKING:  #41 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #41 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_sentinel  #41 (line in Coconut source)
                like = _coconut_sentinel  #41 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("like" not in _coconut_match_kwargs):  #41 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_args[0]  #41 (line in Coconut source)
                if not _coconut_match_kwargs:  #41 (line in Coconut source)
                    _coconut_match_check_0 = True  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)
                like = _coconut_match_set_name_like  #41 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Representable", like)  #41 (line in Coconut source)



        if _coconut_match_check_0 is False:  #28 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def tabulate:', _coconut_match_args, _coconut_match_kwargs)  #28 (line in Coconut source)




if TYPE_CHECKING:  #44 (line in Coconut source)
    @_coconut_tco  #44 (line in Coconut source)
    def cotabulate(like: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #44 (line in Coconut source)
        """
    cotabulate :: Corepresentable p => (Corep p d -> c) -> p d c
    -- the profunctor that cosieve gives the function back from (for a type of
    --  your own, the __cotabulate__(self, func) method)
    """  #44 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    @_coconut_tco  #44 (line in Coconut source)
    @_coconut_match_params('0 like, func', {"like": 'T.Any', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'})  #49 (line in Coconut source)
    def cotabulate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #44 (line in Coconut source)
        """
    cotabulate :: Corepresentable p => (Corep p d -> c) -> p d c
    -- the profunctor that cosieve gives the function back from (for a type of
    --  your own, the __cotabulate__(self, func) method)
    """  #44 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #44 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #44 (line in Coconut source)

        if TYPE_CHECKING:  #44 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #44 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #44 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #44 (line in Coconut source)
        if not _coconut_match_check_1:  #51 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #51 (line in Coconut source)
            if TYPE_CHECKING:  #51 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_sentinel  #51 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #51 (line in Coconut source)
                like = _coconut_sentinel  #51 (line in Coconut source)
                func = _coconut_sentinel  #51 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #51 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #51 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_10  #51 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_11  #51 (line in Coconut source)
                if not _coconut_match_kwargs:  #51 (line in Coconut source)
                    _coconut_match_check_1 = True  #51 (line in Coconut source)
            if _coconut_match_check_1:  #51 (line in Coconut source)
                like = _coconut_match_set_name_like  #51 (line in Coconut source)
                func = _coconut_match_set_name_func  #51 (line in Coconut source)
                if (defines)(like, "__cotabulate__"):  #51 (line in Coconut source)

                    return _coconut_tail_call_of(method(like, "__cotabulate__"))(func)  #51 (line in Coconut source)
                else:  #51 (line in Coconut source)
                    _coconut_match_check_1 = False  #51 (line in Coconut source)

        if not _coconut_match_check_1:  #52 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #52 (line in Coconut source)
            if TYPE_CHECKING:  #52 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #52 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_sentinel  #52 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #52 (line in Coconut source)
                like = _coconut_sentinel  #52 (line in Coconut source)
                func = _coconut_sentinel  #52 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #52 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #52 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #52 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_12  #52 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_13  #52 (line in Coconut source)
                if not _coconut_match_kwargs:  #52 (line in Coconut source)
                    _coconut_match_check_1 = True  #52 (line in Coconut source)
            if _coconut_match_check_1:  #52 (line in Coconut source)
                like = _coconut_match_set_name_like  #52 (line in Coconut source)
                func = _coconut_match_set_name_func  #52 (line in Coconut source)
                if _is_like(like, Costar):  #52 (line in Coconut source)

                    return _coconut_tail_call_of(Costar)(func)  #52 (line in Coconut source)
                else:  #52 (line in Coconut source)
                    _coconut_match_check_1 = False  #52 (line in Coconut source)

        if not _coconut_match_check_1:  #53 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #53 (line in Coconut source)
            if TYPE_CHECKING:  #53 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #53 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_sentinel  #53 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #53 (line in Coconut source)
                like = _coconut_sentinel  #53 (line in Coconut source)
                func = _coconut_sentinel  #53 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #53 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #53 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_14  #53 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_15  #53 (line in Coconut source)
                if not _coconut_match_kwargs:  #53 (line in Coconut source)
                    _coconut_match_check_1 = True  #53 (line in Coconut source)
            if _coconut_match_check_1:  #53 (line in Coconut source)
                like = _coconut_match_set_name_like  #53 (line in Coconut source)
                func = _coconut_match_set_name_func  #53 (line in Coconut source)
                if _is_like(like, Cokleisli):  #53 (line in Coconut source)

                    return _coconut_tail_call_of(Cokleisli)(func)  #53 (line in Coconut source)
                else:  #53 (line in Coconut source)
                    _coconut_match_check_1 = False  #53 (line in Coconut source)

        if not _coconut_match_check_1:  #54 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #54 (line in Coconut source)
            if TYPE_CHECKING:  #54 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #54 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_sentinel  #54 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #54 (line in Coconut source)
                like = _coconut_sentinel  #54 (line in Coconut source)
                func = _coconut_sentinel  #54 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #54 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #54 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_16  #54 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_17  #54 (line in Coconut source)
                if not _coconut_match_kwargs:  #54 (line in Coconut source)
                    _coconut_match_check_1 = True  #54 (line in Coconut source)
            if _coconut_match_check_1:  #54 (line in Coconut source)
                like = _coconut_match_set_name_like  #54 (line in Coconut source)
                func = _coconut_match_set_name_func  #54 (line in Coconut source)
                if _is_like(like, Tagged):  #54 (line in Coconut source)

                    return _coconut_tail_call_of(Tagged)(func(Proxy()))  #54 (line in Coconut source)
                else:  #54 (line in Coconut source)
                    _coconut_match_check_1 = False  #54 (line in Coconut source)

        if not _coconut_match_check_1:  #55 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #55 (line in Coconut source)
            if TYPE_CHECKING:  #55 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #55 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_sentinel  #55 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #55 (line in Coconut source)
                like = _coconut_sentinel  #55 (line in Coconut source)
                func = _coconut_sentinel  #55 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #55 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #55 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_18  #55 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_19  #55 (line in Coconut source)
                if not _coconut_match_kwargs:  #55 (line in Coconut source)
                    _coconut_match_check_1 = True  #55 (line in Coconut source)
            if _coconut_match_check_1:  #55 (line in Coconut source)
                like = _coconut_match_set_name_like  #55 (line in Coconut source)
                func = _coconut_match_set_name_func  #55 (line in Coconut source)
                if callable(like) and not (isinstance)(like, type) and not (defines)(like, "__dimap__"):  #55 (line in Coconut source)

                    return _coconut_base_compose(Identity, (func, 0, False))  #56 (line in Coconut source)
                else:  #55 (line in Coconut source)
                    _coconut_match_check_1 = False  #55 (line in Coconut source)

        if not _coconut_match_check_1:  #57 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #57 (line in Coconut source)
            if TYPE_CHECKING:  #57 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #57 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_sentinel  #57 (line in Coconut source)
                like = _coconut_sentinel  #57 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("like" not in _coconut_match_kwargs):  #57 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_args[0]  #57 (line in Coconut source)
                if not _coconut_match_kwargs:  #57 (line in Coconut source)
                    _coconut_match_check_1 = True  #57 (line in Coconut source)
            if _coconut_match_check_1:  #57 (line in Coconut source)
                like = _coconut_match_set_name_like  #57 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Corepresentable", like)  #57 (line in Coconut source)



        if _coconut_match_check_1 is False:  #44 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cotabulate:', _coconut_match_args, _coconut_match_kwargs)  #44 (line in Coconut source)




def tabulated(like: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #60 (line in Coconut source)
    """
    tabulated :: (Representable p, Representable q) => Iso (d -> Rep p c) (d' -> Rep q c') (p d c) (q d' c')
    -- as an optic of Control.Lens
    """  #64 (line in Coconut source)
    return _coconut_lambda_partial(dimap, _coconut_partial(tabulate, like), _coconut_lambda_partial(fmap, lambda p: _coconut_partial(sieve, p)))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tabulated)  #60 (line in Coconut source)


def cotabulated(like: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #68 (line in Coconut source)
    """
    cotabulated :: (Corepresentable p, Corepresentable q) => Iso (Corep p d -> c) (Corep q d' -> c') (p d c) (q d' c')
    """  #71 (line in Coconut source)
    return _coconut_lambda_partial(dimap, _coconut_partial(cotabulate, like), _coconut_lambda_partial(fmap, lambda p: _coconut_partial(cosieve, p)))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cotabulated)  #68 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def firstRep(p: T.Any) -> T.Any:  #75 (line in Coconut source)
    """
    firstRep :: Representable p => p a b -> p (a, c) (b, c)
    """  #78 (line in Coconut source)
    if TYPE_CHECKING:  #79 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(fmap(lambda y: (y, z), sieve(p, x))) for [x, z] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #79 (line in Coconut source)
    else:  #79 (line in Coconut source)
        @_coconut_tco  #79 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #79 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #79 (line in Coconut source)
            _coconut_match_check_2 = False  #79 (line in Coconut source)
            if TYPE_CHECKING:  #79 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #79 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_sentinel  #79 (line in Coconut source)
                x = _coconut_sentinel  #79 (line in Coconut source)
                z = _coconut_sentinel  #79 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #79 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #79 (line in Coconut source)
            if _coconut_match_args_len == 1:  #79 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #79 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 2):  #79 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20[0]  #79 (line in Coconut source)
                    _coconut_match_set_name_z = _coconut_match_temp_20[1]  #79 (line in Coconut source)
                    if not _coconut_match_kwargs:  #79 (line in Coconut source)
                        _coconut_match_check_2 = True  #79 (line in Coconut source)
            if _coconut_match_check_2:  #79 (line in Coconut source)
                x = _coconut_match_set_name_x  #79 (line in Coconut source)
                z = _coconut_match_set_name_z  #79 (line in Coconut source)
            if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #79 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'tabulate(p, (def ((x, z)) => fmap(y => (y, z), sieve(p, x))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #79 (line in Coconut source)
            if _coconut_match_check_2 is False:  #79 (line in Coconut source)
                raise _coconut_FunctionMatchError('tabulate(p, (def ((x, z)) => fmap(y => (y, z), sieve(p, x))))', _coconut_match_args, _coconut_match_kwargs)  #79 (line in Coconut source)
            return _coconut_tail_call_of(fmap)(lambda y: (y, z), sieve(p, x))  #79 (line in Coconut source)

    return _coconut_tail_call_of(tabulate)(p, (((lambda _coconut_lambda_arg_0: ([(fmap(lambda y: (y, z), sieve(p, x))) for [x, z] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(firstRep)  #75 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def secondRep(p: T.Any) -> T.Any:  #82 (line in Coconut source)
    """
    secondRep :: Representable p => p a b -> p (c, a) (c, b)
    """  #85 (line in Coconut source)
    if TYPE_CHECKING:  #86 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(fmap(lambda y: (z, y), sieve(p, x))) for [z, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #86 (line in Coconut source)
    else:  #86 (line in Coconut source)
        @_coconut_tco  #86 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #86 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #86 (line in Coconut source)
            _coconut_match_check_3 = False  #86 (line in Coconut source)
            if TYPE_CHECKING:  #86 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_sentinel  #86 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #86 (line in Coconut source)
                z = _coconut_sentinel  #86 (line in Coconut source)
                x = _coconut_sentinel  #86 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #86 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #86 (line in Coconut source)
            if _coconut_match_args_len == 1:  #86 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #86 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 2):  #86 (line in Coconut source)
                    _coconut_match_set_name_z = _coconut_match_temp_21[0]  #86 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_21[1]  #86 (line in Coconut source)
                    if not _coconut_match_kwargs:  #86 (line in Coconut source)
                        _coconut_match_check_3 = True  #86 (line in Coconut source)
            if _coconut_match_check_3:  #86 (line in Coconut source)
                z = _coconut_match_set_name_z  #86 (line in Coconut source)
                x = _coconut_match_set_name_x  #86 (line in Coconut source)
            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #86 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'tabulate(p, (def ((z, x)) => fmap(y => (z, y), sieve(p, x))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #86 (line in Coconut source)
            if _coconut_match_check_3 is False:  #86 (line in Coconut source)
                raise _coconut_FunctionMatchError('tabulate(p, (def ((z, x)) => fmap(y => (z, y), sieve(p, x))))', _coconut_match_args, _coconut_match_kwargs)  #86 (line in Coconut source)
            return _coconut_tail_call_of(fmap)(lambda y: (z, y), sieve(p, x))  #86 (line in Coconut source)

    return _coconut_tail_call_of(tabulate)(p, (((lambda _coconut_lambda_arg_0: ([(fmap(lambda y: (z, y), sieve(p, x))) for [z, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(secondRep)  #82 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def unfirstCorep(p: T.Any) -> T.Any:  #89 (line in Coconut source)
    """
    unfirstCorep :: Corepresentable p => p (a, d) (b, d) -> p a b
    -- (the d is a thunk, as in Control.Arrow's loop)
    """  #93 (line in Coconut source)
    if TYPE_CHECKING:  #94 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(cosieve(p, fmap(lambda x: (x, rec), xs))) for [xs, rec] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #94 (line in Coconut source)
    else:  #94 (line in Coconut source)
        @_coconut_tco  #94 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #94 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #94 (line in Coconut source)
            _coconut_match_check_4 = False  #94 (line in Coconut source)
            if TYPE_CHECKING:  #94 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #94 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_sentinel  #94 (line in Coconut source)
                xs = _coconut_sentinel  #94 (line in Coconut source)
                rec = _coconut_sentinel  #94 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #94 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #94 (line in Coconut source)
            if _coconut_match_args_len == 1:  #94 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #94 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_22) == 2):  #94 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_22[0]  #94 (line in Coconut source)
                    _coconut_match_set_name_rec = _coconut_match_temp_22[1]  #94 (line in Coconut source)
                    if not _coconut_match_kwargs:  #94 (line in Coconut source)
                        _coconut_match_check_4 = True  #94 (line in Coconut source)
            if _coconut_match_check_4:  #94 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #94 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #94 (line in Coconut source)
            if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #94 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'cotabulate(p, loop(def ((xs, rec)) => cosieve(p, fmap(x => (x, rec), xs))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #94 (line in Coconut source)
            if _coconut_match_check_4 is False:  #94 (line in Coconut source)
                raise _coconut_FunctionMatchError('cotabulate(p, loop(def ((xs, rec)) => cosieve(p, fmap(x => (x, rec), xs))))', _coconut_match_args, _coconut_match_kwargs)  #94 (line in Coconut source)
            return _coconut_tail_call_of(cosieve)(p, fmap(lambda x: (x, rec), xs))  #94 (line in Coconut source)

    return _coconut_tail_call_of(cotabulate)(p, loop(((lambda _coconut_lambda_arg_0: ([(cosieve(p, fmap(lambda x: (x, rec), xs))) for [xs, rec] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfirstCorep)  #89 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def unsecondCorep(p: T.Any) -> T.Any:  #97 (line in Coconut source)
    """
    unsecondCorep :: Corepresentable p => p (d, a) (d, b) -> p a b
    """  #100 (line in Coconut source)
    if TYPE_CHECKING:  #101 (line in Coconut source)
        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(cosieve(p, fmap(lambda x: (rec, x), xs))[::-1]) for [xs, rec] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #101 (line in Coconut source)
    else:  #101 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #101 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #101 (line in Coconut source)
            _coconut_match_check_5 = False  #101 (line in Coconut source)
            if TYPE_CHECKING:  #101 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #101 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_sentinel  #101 (line in Coconut source)
                xs = _coconut_sentinel  #101 (line in Coconut source)
                rec = _coconut_sentinel  #101 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #101 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #101 (line in Coconut source)
            if _coconut_match_args_len == 1:  #101 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #101 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_23) == 2):  #101 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_23[0]  #101 (line in Coconut source)
                    _coconut_match_set_name_rec = _coconut_match_temp_23[1]  #101 (line in Coconut source)
                    if not _coconut_match_kwargs:  #101 (line in Coconut source)
                        _coconut_match_check_5 = True  #101 (line in Coconut source)
            if _coconut_match_check_5:  #101 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #101 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #101 (line in Coconut source)
            if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #101 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'cotabulate(p, loop(def ((xs, rec)) => cosieve(p, fmap(x => (rec, x), xs))[::-1]))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #101 (line in Coconut source)
            if _coconut_match_check_5 is False:  #101 (line in Coconut source)
                raise _coconut_FunctionMatchError('cotabulate(p, loop(def ((xs, rec)) => cosieve(p, fmap(x => (rec, x), xs))[::-1]))', _coconut_match_args, _coconut_match_kwargs)  #101 (line in Coconut source)
            return cosieve(p, fmap(lambda x: (rec, x), xs))[::-1]  #101 (line in Coconut source)

    return _coconut_tail_call_of(cotabulate)(p, loop(((lambda _coconut_lambda_arg_0: ([(cosieve(p, fmap(lambda x: (rec, x), xs))[::-1]) for [xs, rec] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsecondCorep)  #97 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def closedCorep(p: T.Any) -> T.Any:  #104 (line in Coconut source)
    """
    closedCorep :: Corepresentable p => p a b -> p (x -> a) (x -> b)
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(cotabulate)(p, lambda fs: lambda x: cosieve(p, fmap(lambda f: f(x), fs)))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closedCorep)  #104 (line in Coconut source)


class Prep(_coconut.typing.NamedTuple("Prep", [("input", 'T.Any'), ("inner", 'T.Any')]), Monadic[T.Any]):  #111 (line in Coconut source)
    """
    data Prep p a = forall x. Prep x (p x a)
    -- the left adjoint of Star: prepAdj and unprepAdj go between functions
    --  from Prep p to g and from p to Star g
    """  #116 (line in Coconut source)

    __slots__ = ()  #111 (line in Coconut source)
    _coconut_is_data = True  #111 (line in Coconut source)
    __match_args__ = ('input', 'inner')  #111 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #111 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #111 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #111 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #111 (line in Coconut source)
    def __eq__(self, other):  #111 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #111 (line in Coconut source)
    def __hash__(self):  #111 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        input: T.Any  #111 (line in Coconut source)
        inner: T.Any  #111 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #111 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #111 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #111 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #111 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #111 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (input, inner,) = _coconut.data_field_getters(2)  #111 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #111 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Prep:  #118 (line in Coconut source)
        return Prep(self.input, rmap(func, self.inner))  #118 (line in Coconut source)

# (every Representable profunctor is the same as a Star)


    @staticmethod  #122 (line in Coconut source)
    def __pure__(x: T.Any) -> Prep:  #123 (line in Coconut source)
        return Prep((), Star(const(pure(x))))  #123 (line in Coconut source)


    def __ap__(self, other: Prep) -> Prep:  #125 (line in Coconut source)
        if TYPE_CHECKING:  #126 (line in Coconut source)
            _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(ap(sieve(self.inner, x), sieve(other.inner, y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #126 (line in Coconut source)
        else:  #126 (line in Coconut source)
            @_coconut_tco  #126 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #126 (line in Coconut source)
            def _coconut_lambda_4(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #126 (line in Coconut source)
                _coconut_match_check_6 = False  #126 (line in Coconut source)
                if TYPE_CHECKING:  #126 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #126 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #126 (line in Coconut source)
                    x = _coconut_sentinel  #126 (line in Coconut source)
                    y = _coconut_sentinel  #126 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #126 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #126 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #126 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #126 (line in Coconut source)
                if _coconut_match_args_len == 1:  #126 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #126 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_24) == 2):  #126 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_24[0]  #126 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_24[1]  #126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #126 (line in Coconut source)
                            _coconut_match_check_6 = True  #126 (line in Coconut source)
                if _coconut_match_check_6:  #126 (line in Coconut source)
                    x = _coconut_match_set_name_x  #126 (line in Coconut source)
                    y = _coconut_match_set_name_y  #126 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #126 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'Prep((self.input, other.input), Star(def ((x, y)) => ap(sieve(self.inner, x), sieve(other.inner, y))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #126 (line in Coconut source)
                if _coconut_match_check_6 is False:  #126 (line in Coconut source)
                    raise _coconut_FunctionMatchError('Prep((self.input, other.input), Star(def ((x, y)) => ap(sieve(self.inner, x), sieve(other.inner, y))))', _coconut_match_args, _coconut_match_kwargs)  #126 (line in Coconut source)
                return _coconut_tail_call_of(ap)(sieve(self.inner, x), sieve(other.inner, y))  #126 (line in Coconut source)

        return Prep((self.input, other.input), Star(((lambda _coconut_lambda_arg_0: ([(ap(sieve(self.inner, x), sieve(other.inner, y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)))  #126 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[T.Any], Prep]) -> Prep:  #128 (line in Coconut source)
        return Prep(self.input, Star(lambda x: bind(sieve(self.inner, x), lambda y: _prep_result((asTypeOf)(func(y), self)))))  #129 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('input', 'inner'))  #129 (line in Coconut source)

@_coconut_tco  #132 (line in Coconut source)
def _prep_result(m: Prep) -> T.Any:  #132 (line in Coconut source)
    return _coconut_tail_call_of(sieve)(m.inner, m.input)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prep_result)  #132 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def prepAdj(nat: _coconut.typing.Callable[[Prep], T.Any], p: T.Any) -> Star:  #135 (line in Coconut source)
    """
    prepAdj :: (forall a. Prep p a -> g a) -> p :-> Star g
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(Star)(lambda x: nat(Prep(x, p)))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prepAdj)  #135 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def unprepAdj(nat: _coconut.typing.Callable[[T.Any], Star], m: Prep) -> T.Any:  #142 (line in Coconut source)
    """
    unprepAdj :: (p :-> Star g) -> Prep p a -> g a
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(nat(m.inner).runStar)(m.input)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unprepAdj)  #142 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def prepUnit(p: T.Any) -> Star:  #149 (line in Coconut source)
    """
    prepUnit :: p :-> Star (Prep p)
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(Star)(lambda x: Prep(x, p))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prepUnit)  #149 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def prepCounit(m: Prep) -> T.Any:  #156 (line in Coconut source)
    """
    prepCounit :: Prep (Star f) a -> f a
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(m.inner.runStar)(m.input)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prepCounit)  #156 (line in Coconut source)


class Coprep(_coconut.typing.NamedTuple("Coprep", [("runCoprep", '_coconut.typing.Callable[[T.Any], T.Any]')]), Wrapper):  #163 (line in Coconut source)
    """
    newtype Coprep p a = Coprep {runCoprep :: forall r. p a r -> r}
    """  #166 (line in Coconut source)

    __slots__ = ()  #163 (line in Coconut source)
    _coconut_is_data = True  #163 (line in Coconut source)
    __match_args__ = ('runCoprep',)  #163 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #163 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #163 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #163 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #163 (line in Coconut source)
    def __eq__(self, other):  #163 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #163 (line in Coconut source)
    def __hash__(self):  #163 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #163 (line in Coconut source)
    if not TYPE_CHECKING:  #163 (line in Coconut source)
        runCoprep: _coconut.typing.Callable[[T.Any], T.Any]  #163 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #163 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #163 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #163 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #163 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #163 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runCoprep,) = _coconut.data_field_getters(1)  #163 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #163 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Coprep:  #168 (line in Coconut source)
        return Coprep(lambda p: self.runCoprep(lmap(func, p)))  #168 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runCoprep',))  #168 (line in Coconut source)

runCoprep = ((lambda _coconut_obj: _coconut_obj.runCoprep) if TYPE_CHECKING else _coconut.operator.attrgetter("runCoprep"))  #171 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def coprepAdj(nat: _coconut.typing.Callable[[T.Any], Coprep], p: T.Any) -> Costar:  #174 (line in Coconut source)
    """
    coprepAdj :: (forall a. f a -> Coprep p a) -> p :-> Costar f
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(Costar)(lambda xs: nat(xs).runCoprep(p))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coprepAdj)  #174 (line in Coconut source)


def uncoprepAdj(nat: _coconut.typing.Callable[[T.Any], Costar], xs: T.Any) -> Coprep:  #181 (line in Coconut source)
    """
    uncoprepAdj :: (p :-> Costar f) -> f a -> Coprep p a
    """  #184 (line in Coconut source)
    return Coprep(lambda p: nat(p).runCostar(xs))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncoprepAdj)  #181 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def coprepUnit(p: T.Any) -> Costar:  #188 (line in Coconut source)
    """
    coprepUnit :: p :-> Costar (Coprep p)
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(Costar)(lambda m: m.runCoprep(p))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coprepUnit)  #188 (line in Coconut source)


def coprepCounit(xs: T.Any) -> Coprep:  #195 (line in Coconut source)
    """
    coprepCounit :: f a -> Coprep (Costar f) a
    """  #198 (line in Coconut source)
    return Coprep(lambda p: p.runCostar(xs))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coprepCounit)  #195 (line in Coconut source)


__all__ = [  #202 (line in Coconut source)
    "tabulate",  #203 (line in Coconut source)
    "tabulated",  #204 (line in Coconut source)
    "firstRep",  #205 (line in Coconut source)
    "secondRep",  #206 (line in Coconut source)
    "cotabulate",  #207 (line in Coconut source)
    "cotabulated",  #208 (line in Coconut source)
    "unfirstCorep",  #209 (line in Coconut source)
    "unsecondCorep",  #210 (line in Coconut source)
    "closedCorep",  #211 (line in Coconut source)
    "Prep",  #212 (line in Coconut source)
    "prepAdj",  #213 (line in Coconut source)
    "unprepAdj",  #214 (line in Coconut source)
    "prepUnit",  #215 (line in Coconut source)
    "prepCounit",  #216 (line in Coconut source)
    "Coprep",  #217 (line in Coconut source)
    "runCoprep",  #218 (line in Coconut source)
    "coprepAdj",  #219 (line in Coconut source)
    "uncoprepAdj",  #220 (line in Coconut source)
    "coprepUnit",  #221 (line in Coconut source)
    "coprepCounit"]  #222 (line in Coconut source)
