#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd8de584b

# Compiled with Coconut version 3.4.0-post_dev75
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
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
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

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

        _coconut_case_like_0 = like  #35 (line in Coconut source)
        if (defines)(_coconut_case_like_0, "__tabulateP__"):  #37 (line in Coconut source)
            return method(_coconut_case_like_0, "__tabulateP__")(func)  #38 (line in Coconut source)
        _coconut_case_like_1 = _coconut_sentinel  #39 (line in Coconut source)
        if _is_like(_coconut_case_like_1, Star):  #39 (line in Coconut source)
            return Star(func)  #39 (line in Coconut source)
        _coconut_case_like_2 = _coconut_sentinel  #40 (line in Coconut source)
        if _is_like(_coconut_case_like_2, Kleisli):  #40 (line in Coconut source)
            return Kleisli(func)  #40 (line in Coconut source)
        _coconut_case_like_3 = _coconut_sentinel  #41 (line in Coconut source)
        if _is_like(_coconut_case_like_3, Forget):  #41 (line in Coconut source)
            return Forget(_coconut_base_compose(func, (((lambda _coconut_obj: _coconut_obj.getConst) if TYPE_CHECKING else _coconut.operator.attrgetter("getConst")), 0, False)))  #41 (line in Coconut source)
        _coconut_case_like_4 = _coconut_sentinel  #42 (line in Coconut source)
        if callable(_coconut_case_like_4) and not (isinstance)(_coconut_case_like_4, type) and not (defines)(_coconut_case_like_4, "__dimap__"):  #45 (line in Coconut source)
            return _coconut_base_compose(func, (((lambda _coconut_obj: _coconut_obj.runIdentity) if TYPE_CHECKING else _coconut.operator.attrgetter("runIdentity")), 0, False))  #49 (line in Coconut source)
        _coconut_case_like_5 = _coconut_sentinel  #50 (line in Coconut source)
        return noInstance("Representable", _coconut_case_like_5)  #50 (line in Coconut source)


else:  #28 (line in Coconut source)
    @_coconut_tco  #28 (line in Coconut source)
    @_coconut_match_params('0 like, func', {"like": 'T.Any', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'})  #28 (line in Coconut source)
    def tabulate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #28 (line in Coconut source)
        """
    tabulate :: Representable p => (d -> Rep p c) -> p d c
    -- the profunctor that sieve gives the function back from (for a type of
    --  your own, the __tabulateP__(self, func) method)
    """  #28 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #28 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #28 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #28 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #28 (line in Coconut source)
        if not _coconut_match_check_0:  #35 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #35 (line in Coconut source)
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
                if (defines)(like, "__tabulateP__"):  #37 (line in Coconut source)

                    return _coconut_tail_call_of(method(like, "__tabulateP__"))(func)  #38 (line in Coconut source)
                else:  #37 (line in Coconut source)
                    _coconut_match_check_0 = False  #35 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #39 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #39 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_2  #39 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_3  #39 (line in Coconut source)
                if not _coconut_match_kwargs:  #39 (line in Coconut source)
                    _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                like = _coconut_match_set_name_like  #39 (line in Coconut source)
                func = _coconut_match_set_name_func  #39 (line in Coconut source)
                if _is_like(like, Star):  #39 (line in Coconut source)

                    return _coconut_tail_call_of(Star)(func)  #39 (line in Coconut source)
                else:  #39 (line in Coconut source)
                    _coconut_match_check_0 = False  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #40 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #40 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #40 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_4  #40 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_5  #40 (line in Coconut source)
                if not _coconut_match_kwargs:  #40 (line in Coconut source)
                    _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                like = _coconut_match_set_name_like  #40 (line in Coconut source)
                func = _coconut_match_set_name_func  #40 (line in Coconut source)
                if _is_like(like, Kleisli):  #40 (line in Coconut source)

                    return _coconut_tail_call_of(Kleisli)(func)  #40 (line in Coconut source)
                else:  #40 (line in Coconut source)
                    _coconut_match_check_0 = False  #40 (line in Coconut source)

        if not _coconut_match_check_0:  #41 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #41 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #41 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #41 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_6  #41 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_7  #41 (line in Coconut source)
                if not _coconut_match_kwargs:  #41 (line in Coconut source)
                    _coconut_match_check_0 = True  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)
                like = _coconut_match_set_name_like  #41 (line in Coconut source)
                func = _coconut_match_set_name_func  #41 (line in Coconut source)
                if _is_like(like, Forget):  #41 (line in Coconut source)

                    return _coconut_tail_call_of(Forget)(_coconut_base_compose(func, (((lambda _coconut_obj: _coconut_obj.getConst) if TYPE_CHECKING else _coconut.operator.attrgetter("getConst")), 0, False)))  #41 (line in Coconut source)
                else:  #41 (line in Coconut source)
                    _coconut_match_check_0 = False  #41 (line in Coconut source)

        if not _coconut_match_check_0:  #42 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #42 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #42 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #42 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_8  #42 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_9  #42 (line in Coconut source)
                if not _coconut_match_kwargs:  #42 (line in Coconut source)
                    _coconut_match_check_0 = True  #42 (line in Coconut source)
            if _coconut_match_check_0:  #42 (line in Coconut source)
                like = _coconut_match_set_name_like  #42 (line in Coconut source)
                func = _coconut_match_set_name_func  #42 (line in Coconut source)
                if callable(like) and not (isinstance)(like, type) and not (defines)(like, "__dimap__"):  #45 (line in Coconut source)

                    return _coconut_base_compose(func, (((lambda _coconut_obj: _coconut_obj.runIdentity) if TYPE_CHECKING else _coconut.operator.attrgetter("runIdentity")), 0, False))  #49 (line in Coconut source)
                else:  #45 (line in Coconut source)
                    _coconut_match_check_0 = False  #42 (line in Coconut source)

        if not _coconut_match_check_0:  #50 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #50 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("like" not in _coconut_match_kwargs):  #50 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_args[0]  #50 (line in Coconut source)
                if not _coconut_match_kwargs:  #50 (line in Coconut source)
                    _coconut_match_check_0 = True  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)
                like = _coconut_match_set_name_like  #50 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Representable", like)  #50 (line in Coconut source)



        if _coconut_match_check_0 is False:  #28 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def tabulate', _coconut_match_args, _coconut_match_kwargs)  #28 (line in Coconut source)




if TYPE_CHECKING:  #53 (line in Coconut source)
    @_coconut_tco  #53 (line in Coconut source)
    def cotabulate(like: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #53 (line in Coconut source)
        """
    cotabulate :: Corepresentable p => (Corep p d -> c) -> p d c
    -- the profunctor that cosieve gives the function back from (for a type of
    --  your own, the __cotabulate__(self, func) method)
    """  #53 (line in Coconut source)

        _coconut_case_like_6 = like  #60 (line in Coconut source)
        if (defines)(_coconut_case_like_6, "__cotabulate__"):  #62 (line in Coconut source)
            return method(_coconut_case_like_6, "__cotabulate__")(func)  #63 (line in Coconut source)
        _coconut_case_like_7 = _coconut_sentinel  #64 (line in Coconut source)
        if _is_like(_coconut_case_like_7, Costar):  #64 (line in Coconut source)
            return Costar(func)  #64 (line in Coconut source)
        _coconut_case_like_8 = _coconut_sentinel  #65 (line in Coconut source)
        if _is_like(_coconut_case_like_8, Cokleisli):  #65 (line in Coconut source)
            return Cokleisli(func)  #65 (line in Coconut source)
        _coconut_case_like_9 = _coconut_sentinel  #66 (line in Coconut source)
        if _is_like(_coconut_case_like_9, Tagged):  #66 (line in Coconut source)
            return Tagged(func(Proxy()))  #66 (line in Coconut source)
        _coconut_case_like_10 = _coconut_sentinel  #67 (line in Coconut source)
        if callable(_coconut_case_like_10) and not (isinstance)(_coconut_case_like_10, type) and not (defines)(_coconut_case_like_10, "__dimap__"):  #70 (line in Coconut source)
            return _coconut_base_compose(Identity, (func, 0, False))  #74 (line in Coconut source)
        _coconut_case_like_11 = _coconut_sentinel  #75 (line in Coconut source)
        return noInstance("Corepresentable", _coconut_case_like_11)  #75 (line in Coconut source)


else:  #53 (line in Coconut source)
    @_coconut_tco  #53 (line in Coconut source)
    @_coconut_match_params('0 like, func', {"like": 'T.Any', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'})  #53 (line in Coconut source)
    def cotabulate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #53 (line in Coconut source)
        """
    cotabulate :: Corepresentable p => (Corep p d -> c) -> p d c
    -- the profunctor that cosieve gives the function back from (for a type of
    --  your own, the __cotabulate__(self, func) method)
    """  #53 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #53 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #53 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #53 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #53 (line in Coconut source)
        if not _coconut_match_check_1:  #60 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #60 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #60 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #60 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_10  #60 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_11  #60 (line in Coconut source)
                if not _coconut_match_kwargs:  #60 (line in Coconut source)
                    _coconut_match_check_1 = True  #60 (line in Coconut source)
            if _coconut_match_check_1:  #60 (line in Coconut source)
                like = _coconut_match_set_name_like  #60 (line in Coconut source)
                func = _coconut_match_set_name_func  #60 (line in Coconut source)
                if (defines)(like, "__cotabulate__"):  #62 (line in Coconut source)

                    return _coconut_tail_call_of(method(like, "__cotabulate__"))(func)  #63 (line in Coconut source)
                else:  #62 (line in Coconut source)
                    _coconut_match_check_1 = False  #60 (line in Coconut source)

        if not _coconut_match_check_1:  #64 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #64 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #64 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #64 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_12  #64 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_13  #64 (line in Coconut source)
                if not _coconut_match_kwargs:  #64 (line in Coconut source)
                    _coconut_match_check_1 = True  #64 (line in Coconut source)
            if _coconut_match_check_1:  #64 (line in Coconut source)
                like = _coconut_match_set_name_like  #64 (line in Coconut source)
                func = _coconut_match_set_name_func  #64 (line in Coconut source)
                if _is_like(like, Costar):  #64 (line in Coconut source)

                    return _coconut_tail_call_of(Costar)(func)  #64 (line in Coconut source)
                else:  #64 (line in Coconut source)
                    _coconut_match_check_1 = False  #64 (line in Coconut source)

        if not _coconut_match_check_1:  #65 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #65 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #65 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #65 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_14  #65 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_15  #65 (line in Coconut source)
                if not _coconut_match_kwargs:  #65 (line in Coconut source)
                    _coconut_match_check_1 = True  #65 (line in Coconut source)
            if _coconut_match_check_1:  #65 (line in Coconut source)
                like = _coconut_match_set_name_like  #65 (line in Coconut source)
                func = _coconut_match_set_name_func  #65 (line in Coconut source)
                if _is_like(like, Cokleisli):  #65 (line in Coconut source)

                    return _coconut_tail_call_of(Cokleisli)(func)  #65 (line in Coconut source)
                else:  #65 (line in Coconut source)
                    _coconut_match_check_1 = False  #65 (line in Coconut source)

        if not _coconut_match_check_1:  #66 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #66 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #66 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #66 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_16  #66 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_17  #66 (line in Coconut source)
                if not _coconut_match_kwargs:  #66 (line in Coconut source)
                    _coconut_match_check_1 = True  #66 (line in Coconut source)
            if _coconut_match_check_1:  #66 (line in Coconut source)
                like = _coconut_match_set_name_like  #66 (line in Coconut source)
                func = _coconut_match_set_name_func  #66 (line in Coconut source)
                if _is_like(like, Tagged):  #66 (line in Coconut source)

                    return _coconut_tail_call_of(Tagged)(func(Proxy()))  #66 (line in Coconut source)
                else:  #66 (line in Coconut source)
                    _coconut_match_check_1 = False  #66 (line in Coconut source)

        if not _coconut_match_check_1:  #67 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #67 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #67 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #67 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_18  #67 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_19  #67 (line in Coconut source)
                if not _coconut_match_kwargs:  #67 (line in Coconut source)
                    _coconut_match_check_1 = True  #67 (line in Coconut source)
            if _coconut_match_check_1:  #67 (line in Coconut source)
                like = _coconut_match_set_name_like  #67 (line in Coconut source)
                func = _coconut_match_set_name_func  #67 (line in Coconut source)
                if callable(like) and not (isinstance)(like, type) and not (defines)(like, "__dimap__"):  #70 (line in Coconut source)

                    return _coconut_base_compose(Identity, (func, 0, False))  #74 (line in Coconut source)
                else:  #70 (line in Coconut source)
                    _coconut_match_check_1 = False  #67 (line in Coconut source)

        if not _coconut_match_check_1:  #75 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #75 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("like" not in _coconut_match_kwargs):  #75 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_args[0]  #75 (line in Coconut source)
                if not _coconut_match_kwargs:  #75 (line in Coconut source)
                    _coconut_match_check_1 = True  #75 (line in Coconut source)
            if _coconut_match_check_1:  #75 (line in Coconut source)
                like = _coconut_match_set_name_like  #75 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Corepresentable", like)  #75 (line in Coconut source)



        if _coconut_match_check_1 is False:  #53 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cotabulate', _coconut_match_args, _coconut_match_kwargs)  #53 (line in Coconut source)




def tabulated(like: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #78 (line in Coconut source)
    """
    tabulated :: (Representable p, Representable q) => Iso (d -> Rep p c) (d' -> Rep q c') (p d c) (q d' c')
    -- as an optic of Control.Lens
    """  #82 (line in Coconut source)
    return _coconut_lambda_partial(dimap, _coconut_partial(tabulate, like), _coconut_lambda_partial(fmap, lambda p: _coconut_partial(sieve, p)))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tabulated)  #78 (line in Coconut source)


def cotabulated(like: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #86 (line in Coconut source)
    """
    cotabulated :: (Corepresentable p, Corepresentable q) => Iso (Corep p d -> c) (Corep q d' -> c') (p d c) (q d' c')
    """  #89 (line in Coconut source)
    return _coconut_lambda_partial(dimap, _coconut_partial(cotabulate, like), _coconut_lambda_partial(fmap, lambda p: _coconut_partial(cosieve, p)))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cotabulated)  #86 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def firstRep(p: T.Any) -> T.Any:  #93 (line in Coconut source)
    """
    firstRep :: Representable p => p a b -> p (a, c) (b, c)
    """  #96 (line in Coconut source)
    if TYPE_CHECKING:  #97 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(fmap(lambda y: (y, z), sieve(p, x))) for [x, z] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #97 (line in Coconut source)
    else:  #97 (line in Coconut source)
        @_coconut_tco  #97 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #97 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)
            if TYPE_CHECKING:  #97 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #97 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_sentinel  #97 (line in Coconut source)
                x = _coconut_sentinel  #97 (line in Coconut source)
                z = _coconut_sentinel  #97 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #97 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #97 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, z))', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_args[0]  #97 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 2)):  #97 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, z))', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_20[0]  #97 (line in Coconut source)
            _coconut_match_set_name_z = _coconut_match_temp_20[1]  #97 (line in Coconut source)
            if _coconut_match_kwargs:  #97 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, z))', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)
            x = _coconut_match_set_name_x  #97 (line in Coconut source)
            z = _coconut_match_set_name_z  #97 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #97 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, z))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #97 (line in Coconut source)
            return _coconut_tail_call_of(fmap)(lambda y: (y, z), sieve(p, x))  #97 (line in Coconut source)

    return _coconut_tail_call_of(tabulate)(p, (((lambda _coconut_lambda_arg_0: ([(fmap(lambda y: (y, z), sieve(p, x))) for [x, z] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(firstRep)  #93 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def secondRep(p: T.Any) -> T.Any:  #100 (line in Coconut source)
    """
    secondRep :: Representable p => p a b -> p (c, a) (c, b)
    """  #103 (line in Coconut source)
    if TYPE_CHECKING:  #104 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(fmap(lambda y: (z, y), sieve(p, x))) for [z, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #104 (line in Coconut source)
    else:  #104 (line in Coconut source)
        @_coconut_tco  #104 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #104 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)
            if TYPE_CHECKING:  #104 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_sentinel  #104 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #104 (line in Coconut source)
                z = _coconut_sentinel  #104 (line in Coconut source)
                x = _coconut_sentinel  #104 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #104 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((z, x))', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_match_args[0]  #104 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 2)):  #104 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((z, x))', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)
            _coconut_match_set_name_z = _coconut_match_temp_21[0]  #104 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_21[1]  #104 (line in Coconut source)
            if _coconut_match_kwargs:  #104 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((z, x))', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)
            z = _coconut_match_set_name_z  #104 (line in Coconut source)
            x = _coconut_match_set_name_x  #104 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #104 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((z, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #104 (line in Coconut source)
            return _coconut_tail_call_of(fmap)(lambda y: (z, y), sieve(p, x))  #104 (line in Coconut source)

    return _coconut_tail_call_of(tabulate)(p, (((lambda _coconut_lambda_arg_0: ([(fmap(lambda y: (z, y), sieve(p, x))) for [z, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(secondRep)  #100 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def unfirstCorep(p: T.Any) -> T.Any:  #107 (line in Coconut source)
    """
    unfirstCorep :: Corepresentable p => p (a, d) (b, d) -> p a b
    -- (the d is a thunk, as in Control.Arrow's loop)
    """  #111 (line in Coconut source)
    if TYPE_CHECKING:  #112 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(cosieve(p, fmap(lambda x: (x, rec), xs))) for [xs, rec] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #112 (line in Coconut source)
    else:  #112 (line in Coconut source)
        @_coconut_tco  #112 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #112 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #112 (line in Coconut source)
            if TYPE_CHECKING:  #112 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #112 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_sentinel  #112 (line in Coconut source)
                xs = _coconut_sentinel  #112 (line in Coconut source)
                rec = _coconut_sentinel  #112 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #112 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #112 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #112 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((xs, rec))', _coconut_match_args, _coconut_match_kwargs)  #112 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_args[0]  #112 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_22) == 2)):  #112 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((xs, rec))', _coconut_match_args, _coconut_match_kwargs)  #112 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_match_temp_22[0]  #112 (line in Coconut source)
            _coconut_match_set_name_rec = _coconut_match_temp_22[1]  #112 (line in Coconut source)
            if _coconut_match_kwargs:  #112 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((xs, rec))', _coconut_match_args, _coconut_match_kwargs)  #112 (line in Coconut source)
            xs = _coconut_match_set_name_xs  #112 (line in Coconut source)
            rec = _coconut_match_set_name_rec  #112 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #112 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((xs, rec))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #112 (line in Coconut source)
            return _coconut_tail_call_of(cosieve)(p, fmap(lambda x: (x, rec), xs))  #112 (line in Coconut source)

    return _coconut_tail_call_of(cotabulate)(p, loop(((lambda _coconut_lambda_arg_0: ([(cosieve(p, fmap(lambda x: (x, rec), xs))) for [xs, rec] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfirstCorep)  #107 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def unsecondCorep(p: T.Any) -> T.Any:  #115 (line in Coconut source)
    """
    unsecondCorep :: Corepresentable p => p (d, a) (d, b) -> p a b
    """  #118 (line in Coconut source)
    if TYPE_CHECKING:  #119 (line in Coconut source)
        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(cosieve(p, fmap(lambda x: (rec, x), xs))[::-1]) for [xs, rec] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #119 (line in Coconut source)
    else:  #119 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #119 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #119 (line in Coconut source)
            if TYPE_CHECKING:  #119 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #119 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_sentinel  #119 (line in Coconut source)
                xs = _coconut_sentinel  #119 (line in Coconut source)
                rec = _coconut_sentinel  #119 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #119 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #119 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #119 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((xs, rec))', _coconut_match_args, _coconut_match_kwargs)  #119 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_match_args[0]  #119 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_23) == 2)):  #119 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((xs, rec))', _coconut_match_args, _coconut_match_kwargs)  #119 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_match_temp_23[0]  #119 (line in Coconut source)
            _coconut_match_set_name_rec = _coconut_match_temp_23[1]  #119 (line in Coconut source)
            if _coconut_match_kwargs:  #119 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((xs, rec))', _coconut_match_args, _coconut_match_kwargs)  #119 (line in Coconut source)
            xs = _coconut_match_set_name_xs  #119 (line in Coconut source)
            rec = _coconut_match_set_name_rec  #119 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #119 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((xs, rec))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #119 (line in Coconut source)
            return cosieve(p, fmap(lambda x: (rec, x), xs))[::-1]  #119 (line in Coconut source)

    return _coconut_tail_call_of(cotabulate)(p, loop(((lambda _coconut_lambda_arg_0: ([(cosieve(p, fmap(lambda x: (rec, x), xs))[::-1]) for [xs, rec] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsecondCorep)  #115 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def closedCorep(p: T.Any) -> T.Any:  #122 (line in Coconut source)
    """
    closedCorep :: Corepresentable p => p a b -> p (x -> a) (x -> b)
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(cotabulate)(p, lambda fs: lambda x: cosieve(p, fmap(lambda f: f(x), fs)))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closedCorep)  #122 (line in Coconut source)


class Prep(_coconut.NamedTuple("Prep", [("input", 'T.Any'), ("inner", 'T.Any')]), Monadic[T.Any]):  #129 (line in Coconut source)
    """
    data Prep p a = forall x. Prep x (p x a)
    -- the left adjoint of Star: prepAdj and unprepAdj go between functions
    --  from Prep p to g and from p to Star g
    """  #134 (line in Coconut source)

    __slots__ = ()  #129 (line in Coconut source)
    _coconut_is_data = True  #129 (line in Coconut source)
    __match_args__ = ('input', 'inner')  #129 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #129 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #129 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #129 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #129 (line in Coconut source)
    def __eq__(self, other):  #129 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #129 (line in Coconut source)
    def __hash__(self):  #129 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #129 (line in Coconut source)
    if not TYPE_CHECKING:  #129 (line in Coconut source)
        input: T.Any  #129 (line in Coconut source)
        inner: T.Any  #129 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #129 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #129 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #129 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #129 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #129 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (input, inner,) = _coconut.data_field_getters(2)  #129 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #129 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Prep:  #136 (line in Coconut source)
        return Prep(  #136 (line in Coconut source)
            self.input, rmap(func, self.inner))  #137 (line in Coconut source)

    # (every Representable profunctor is the same as a Star)


    @staticmethod  #142 (line in Coconut source)
    def __pure__(x: T.Any) -> Prep:  #143 (line in Coconut source)
        return Prep((), Star(const(pure(x))))  #143 (line in Coconut source)


    def __ap__(self, other: Prep) -> Prep:  #145 (line in Coconut source)
        if TYPE_CHECKING:  #146 (line in Coconut source)
            _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(ap(sieve(self.inner, x), sieve(other.inner, y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #148 (line in Coconut source)
        else:  #146 (line in Coconut source)
            @_coconut_tco  #146 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #146 (line in Coconut source)
            def _coconut_lambda_4(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #146 (line in Coconut source)
                if TYPE_CHECKING:  #146 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #146 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #146 (line in Coconut source)
                    x = _coconut_sentinel  #146 (line in Coconut source)
                    y = _coconut_sentinel  #146 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #146 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #146 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #146 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #146 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #146 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #146 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #146 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_24) == 2)):  #146 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #146 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_24[0]  #146 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_24[1]  #146 (line in Coconut source)
                if _coconut_match_kwargs:  #146 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #146 (line in Coconut source)
                x = _coconut_match_set_name_x  #146 (line in Coconut source)
                y = _coconut_match_set_name_y  #146 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #146 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #146 (line in Coconut source)
                return _coconut_tail_call_of(ap)(sieve(self.inner, x), sieve(other.inner, y))  #148 (line in Coconut source)

        return Prep(  #146 (line in Coconut source)
            (self.input, other.input),  #147 (line in Coconut source)
            Star(((lambda _coconut_lambda_arg_0: ([(ap(sieve(self.inner, x), sieve(other.inner, y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)))  #148 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[T.Any], Prep]) -> Prep:  #151 (line in Coconut source)
        return Prep(  #152 (line in Coconut source)
            self.input,  #153 (line in Coconut source)
            Star(  #154 (line in Coconut source)
                lambda x: bind(  #155 (line in Coconut source)
                    sieve(self.inner, x), lambda y: _prep_result((asTypeOf)(func(y), self)))))  #156 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('input', 'inner'))  #152 (line in Coconut source)

@_coconut_tco  #162 (line in Coconut source)
def _prep_result(m: Prep) -> T.Any:  #162 (line in Coconut source)
    return _coconut_tail_call_of(sieve)(m.inner, m.input)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prep_result)  #162 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def prepAdj(nat: _coconut.typing.Callable[[Prep], T.Any], p: T.Any) -> Star:  #165 (line in Coconut source)
    """
    prepAdj :: (forall a. Prep p a -> g a) -> p :-> Star g
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(Star)(lambda x: nat(Prep(x, p)))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prepAdj)  #165 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def unprepAdj(nat: _coconut.typing.Callable[[T.Any], Star], m: Prep) -> T.Any:  #172 (line in Coconut source)
    """
    unprepAdj :: (p :-> Star g) -> Prep p a -> g a
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(nat(m.inner).runStar)(m.input)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unprepAdj)  #172 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def prepUnit(p: T.Any) -> Star:  #179 (line in Coconut source)
    """
    prepUnit :: p :-> Star (Prep p)
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(Star)(lambda x: Prep(x, p))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prepUnit)  #179 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def prepCounit(m: Prep) -> T.Any:  #186 (line in Coconut source)
    """
    prepCounit :: Prep (Star f) a -> f a
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(m.inner.runStar)(m.input)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prepCounit)  #186 (line in Coconut source)


class Coprep(_coconut.NamedTuple("Coprep", [("runCoprep", '_coconut.typing.Callable[[T.Any], T.Any]')]), Wrapper):  #193 (line in Coconut source)
    """
    newtype Coprep p a = Coprep {runCoprep :: forall r. p a r -> r}
    """  #196 (line in Coconut source)

    __slots__ = ()  #193 (line in Coconut source)
    _coconut_is_data = True  #193 (line in Coconut source)
    __match_args__ = ('runCoprep',)  #193 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #193 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #193 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #193 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #193 (line in Coconut source)
    def __eq__(self, other):  #193 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #193 (line in Coconut source)
    def __hash__(self):  #193 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #193 (line in Coconut source)
    if not TYPE_CHECKING:  #193 (line in Coconut source)
        runCoprep: _coconut.typing.Callable[[T.Any], T.Any]  #193 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #193 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #193 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #193 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #193 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #193 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runCoprep,) = _coconut.data_field_getters(1)  #193 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #193 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Coprep:  #198 (line in Coconut source)
        return Coprep(  #198 (line in Coconut source)
            lambda p: self.runCoprep(lmap(func, p)))  #199 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runCoprep',))  #198 (line in Coconut source)

runCoprep = ((lambda _coconut_obj: _coconut_obj.runCoprep) if TYPE_CHECKING else _coconut.operator.attrgetter("runCoprep"))  #203 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def coprepAdj(nat: _coconut.typing.Callable[[T.Any], Coprep], p: T.Any) -> Costar:  #206 (line in Coconut source)
    """
    coprepAdj :: (forall a. f a -> Coprep p a) -> p :-> Costar f
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(Costar)(lambda xs: nat(xs).runCoprep(p))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coprepAdj)  #206 (line in Coconut source)


def uncoprepAdj(nat: _coconut.typing.Callable[[T.Any], Costar], xs: T.Any) -> Coprep:  #213 (line in Coconut source)
    """
    uncoprepAdj :: (p :-> Costar f) -> f a -> Coprep p a
    """  #216 (line in Coconut source)
    return Coprep(lambda p: nat(p).runCostar(xs))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncoprepAdj)  #213 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def coprepUnit(p: T.Any) -> Costar:  #220 (line in Coconut source)
    """
    coprepUnit :: p :-> Costar (Coprep p)
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of(Costar)(lambda m: m.runCoprep(p))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coprepUnit)  #220 (line in Coconut source)


def coprepCounit(xs: T.Any) -> Coprep:  #227 (line in Coconut source)
    """
    coprepCounit :: f a -> Coprep (Costar f) a
    """  #230 (line in Coconut source)
    return Coprep(lambda p: p.runCostar(xs))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coprepCounit)  #227 (line in Coconut source)


__all__ = [  #234 (line in Coconut source)
    "tabulate",  #235 (line in Coconut source)
    "tabulated",  #236 (line in Coconut source)
    "firstRep",  #237 (line in Coconut source)
    "secondRep",  #238 (line in Coconut source)
    "cotabulate",  #239 (line in Coconut source)
    "cotabulated",  #240 (line in Coconut source)
    "unfirstCorep",  #241 (line in Coconut source)
    "unsecondCorep",  #242 (line in Coconut source)
    "closedCorep",  #243 (line in Coconut source)
    "Prep",  #244 (line in Coconut source)
    "prepAdj",  #245 (line in Coconut source)
    "unprepAdj",  #246 (line in Coconut source)
    "prepUnit",  #247 (line in Coconut source)
    "prepCounit",  #248 (line in Coconut source)
    "Coprep",  #249 (line in Coconut source)
    "runCoprep",  #250 (line in Coconut source)
    "coprepAdj",  #251 (line in Coconut source)
    "uncoprepAdj",  #252 (line in Coconut source)
    "coprepUnit",  #253 (line in Coconut source)
    "coprepCounit"]  #254 (line in Coconut source)
