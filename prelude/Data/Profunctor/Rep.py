#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x29f4a3f1

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        if (defines)(_coconut_case_like_0, "__tabulateP__"):  #38 (line in Coconut source)
            return method(_coconut_case_like_0, "__tabulateP__")(func)  #39 (line in Coconut source)
        _coconut_case_like_1 = _coconut_sentinel  #40 (line in Coconut source)
        if _is_like(_coconut_case_like_1, Star):  #40 (line in Coconut source)
            return Star(func)  #40 (line in Coconut source)
        _coconut_case_like_2 = _coconut_sentinel  #41 (line in Coconut source)
        if _is_like(_coconut_case_like_2, Kleisli):  #41 (line in Coconut source)
            return Kleisli(func)  #41 (line in Coconut source)
        _coconut_case_like_3 = _coconut_sentinel  #42 (line in Coconut source)
        if _is_like(_coconut_case_like_3, Forget):  #42 (line in Coconut source)
            return Forget(_coconut_base_compose(func, (((lambda _coconut_obj: _coconut_obj.getConst) if TYPE_CHECKING else _coconut.operator.attrgetter("getConst")), 0, False)))  #42 (line in Coconut source)
        _coconut_case_like_4 = _coconut_sentinel  #43 (line in Coconut source)
        if callable(_coconut_case_like_4) and not (_coconut.isinstance)(  #46 (line in Coconut source)
            _coconut_case_like_4, type) and not (defines)(_coconut_case_like_4, "__dimap__"):  #47 (line in Coconut source)
            return _coconut_base_compose(func, (((lambda _coconut_obj: _coconut_obj.runIdentity) if TYPE_CHECKING else _coconut.operator.attrgetter("runIdentity")), 0, False))  #50 (line in Coconut source)
        _coconut_case_like_5 = _coconut_sentinel  #51 (line in Coconut source)
        return noInstance("Representable", _coconut_case_like_5)  #51 (line in Coconut source)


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
                if (defines)(like, "__tabulateP__"):  #38 (line in Coconut source)

                    return _coconut_tail_call_of(method(like, "__tabulateP__"))(func)  #39 (line in Coconut source)
                else:  #38 (line in Coconut source)
                    _coconut_match_check_0 = False  #35 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #40 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #40 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #40 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_2  #40 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_3  #40 (line in Coconut source)
                if not _coconut_match_kwargs:  #40 (line in Coconut source)
                    _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                like = _coconut_match_set_name_like  #40 (line in Coconut source)
                func = _coconut_match_set_name_func  #40 (line in Coconut source)
                if _is_like(like, Star):  #40 (line in Coconut source)

                    return _coconut_tail_call_of(Star)(func)  #40 (line in Coconut source)
                else:  #40 (line in Coconut source)
                    _coconut_match_check_0 = False  #40 (line in Coconut source)

        if not _coconut_match_check_0:  #41 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #41 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #41 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #41 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_4  #41 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_5  #41 (line in Coconut source)
                if not _coconut_match_kwargs:  #41 (line in Coconut source)
                    _coconut_match_check_0 = True  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)
                like = _coconut_match_set_name_like  #41 (line in Coconut source)
                func = _coconut_match_set_name_func  #41 (line in Coconut source)
                if _is_like(like, Kleisli):  #41 (line in Coconut source)

                    return _coconut_tail_call_of(Kleisli)(func)  #41 (line in Coconut source)
                else:  #41 (line in Coconut source)
                    _coconut_match_check_0 = False  #41 (line in Coconut source)

        if not _coconut_match_check_0:  #42 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #42 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #42 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #42 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_6  #42 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_7  #42 (line in Coconut source)
                if not _coconut_match_kwargs:  #42 (line in Coconut source)
                    _coconut_match_check_0 = True  #42 (line in Coconut source)
            if _coconut_match_check_0:  #42 (line in Coconut source)
                like = _coconut_match_set_name_like  #42 (line in Coconut source)
                func = _coconut_match_set_name_func  #42 (line in Coconut source)
                if _is_like(like, Forget):  #42 (line in Coconut source)

                    return _coconut_tail_call_of(Forget)(_coconut_base_compose(func, (((lambda _coconut_obj: _coconut_obj.getConst) if TYPE_CHECKING else _coconut.operator.attrgetter("getConst")), 0, False)))  #42 (line in Coconut source)
                else:  #42 (line in Coconut source)
                    _coconut_match_check_0 = False  #42 (line in Coconut source)

        if not _coconut_match_check_0:  #43 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #43 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #43 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #43 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_8  #43 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_9  #43 (line in Coconut source)
                if not _coconut_match_kwargs:  #43 (line in Coconut source)
                    _coconut_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)
                like = _coconut_match_set_name_like  #43 (line in Coconut source)
                func = _coconut_match_set_name_func  #43 (line in Coconut source)
                if callable(like) and not (_coconut.isinstance)(like, type) and not (defines)(like, "__dimap__"):  #46 (line in Coconut source)

                    return _coconut_base_compose(func, (((lambda _coconut_obj: _coconut_obj.runIdentity) if TYPE_CHECKING else _coconut.operator.attrgetter("runIdentity")), 0, False))  #50 (line in Coconut source)
                else:  #46 (line in Coconut source)
                    _coconut_match_check_0 = False  #43 (line in Coconut source)

        if not _coconut_match_check_0:  #51 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #51 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("like" not in _coconut_match_kwargs):  #51 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_args[0]  #51 (line in Coconut source)
                if not _coconut_match_kwargs:  #51 (line in Coconut source)
                    _coconut_match_check_0 = True  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)
                like = _coconut_match_set_name_like  #51 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Representable", like)  #51 (line in Coconut source)



        if _coconut_match_check_0 is False:  #28 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def tabulate', _coconut_match_args, _coconut_match_kwargs)  #28 (line in Coconut source)




if TYPE_CHECKING:  #54 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    def cotabulate(like: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #54 (line in Coconut source)
        """
    cotabulate :: Corepresentable p => (Corep p d -> c) -> p d c
    -- the profunctor that cosieve gives the function back from (for a type of
    --  your own, the __cotabulate__(self, func) method)
    """  #54 (line in Coconut source)

        _coconut_case_like_6 = like  #61 (line in Coconut source)
        if (defines)(_coconut_case_like_6, "__cotabulate__"):  #64 (line in Coconut source)
            return method(_coconut_case_like_6, "__cotabulate__")(func)  #65 (line in Coconut source)
        _coconut_case_like_7 = _coconut_sentinel  #66 (line in Coconut source)
        if _is_like(_coconut_case_like_7, Costar):  #66 (line in Coconut source)
            return Costar(func)  #66 (line in Coconut source)
        _coconut_case_like_8 = _coconut_sentinel  #67 (line in Coconut source)
        if _is_like(_coconut_case_like_8, Cokleisli):  #67 (line in Coconut source)
            return Cokleisli(func)  #67 (line in Coconut source)
        _coconut_case_like_9 = _coconut_sentinel  #68 (line in Coconut source)
        if _is_like(_coconut_case_like_9, Tagged):  #68 (line in Coconut source)
            return Tagged(func(Proxy()))  #68 (line in Coconut source)
        _coconut_case_like_10 = _coconut_sentinel  #69 (line in Coconut source)
        if callable(_coconut_case_like_10) and not (_coconut.isinstance)(  #72 (line in Coconut source)
            _coconut_case_like_10, type) and not (defines)(_coconut_case_like_10, "__dimap__"):  #73 (line in Coconut source)
            return _coconut_base_compose(Identity, (func, 0, False))  #76 (line in Coconut source)
        _coconut_case_like_11 = _coconut_sentinel  #77 (line in Coconut source)
        return noInstance("Corepresentable", _coconut_case_like_11)  #77 (line in Coconut source)


else:  #54 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    @_coconut_match_params('0 like, func', {"like": 'T.Any', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'})  #54 (line in Coconut source)
    def cotabulate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #54 (line in Coconut source)
        """
    cotabulate :: Corepresentable p => (Corep p d -> c) -> p d c
    -- the profunctor that cosieve gives the function back from (for a type of
    --  your own, the __cotabulate__(self, func) method)
    """  #54 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #54 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #54 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #54 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #54 (line in Coconut source)
        if not _coconut_match_check_1:  #61 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #61 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #61 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #61 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_10  #61 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_11  #61 (line in Coconut source)
                if not _coconut_match_kwargs:  #61 (line in Coconut source)
                    _coconut_match_check_1 = True  #61 (line in Coconut source)
            if _coconut_match_check_1:  #61 (line in Coconut source)
                like = _coconut_match_set_name_like  #61 (line in Coconut source)
                func = _coconut_match_set_name_func  #61 (line in Coconut source)
                if (defines)(like, "__cotabulate__"):  #64 (line in Coconut source)

                    return _coconut_tail_call_of(method(like, "__cotabulate__"))(func)  #65 (line in Coconut source)
                else:  #64 (line in Coconut source)
                    _coconut_match_check_1 = False  #61 (line in Coconut source)

        if not _coconut_match_check_1:  #66 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #66 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #66 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #66 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_12  #66 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_13  #66 (line in Coconut source)
                if not _coconut_match_kwargs:  #66 (line in Coconut source)
                    _coconut_match_check_1 = True  #66 (line in Coconut source)
            if _coconut_match_check_1:  #66 (line in Coconut source)
                like = _coconut_match_set_name_like  #66 (line in Coconut source)
                func = _coconut_match_set_name_func  #66 (line in Coconut source)
                if _is_like(like, Costar):  #66 (line in Coconut source)

                    return _coconut_tail_call_of(Costar)(func)  #66 (line in Coconut source)
                else:  #66 (line in Coconut source)
                    _coconut_match_check_1 = False  #66 (line in Coconut source)

        if not _coconut_match_check_1:  #67 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #67 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #67 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #67 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_14  #67 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_15  #67 (line in Coconut source)
                if not _coconut_match_kwargs:  #67 (line in Coconut source)
                    _coconut_match_check_1 = True  #67 (line in Coconut source)
            if _coconut_match_check_1:  #67 (line in Coconut source)
                like = _coconut_match_set_name_like  #67 (line in Coconut source)
                func = _coconut_match_set_name_func  #67 (line in Coconut source)
                if _is_like(like, Cokleisli):  #67 (line in Coconut source)

                    return _coconut_tail_call_of(Cokleisli)(func)  #67 (line in Coconut source)
                else:  #67 (line in Coconut source)
                    _coconut_match_check_1 = False  #67 (line in Coconut source)

        if not _coconut_match_check_1:  #68 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #68 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #68 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #68 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #68 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_16  #68 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_17  #68 (line in Coconut source)
                if not _coconut_match_kwargs:  #68 (line in Coconut source)
                    _coconut_match_check_1 = True  #68 (line in Coconut source)
            if _coconut_match_check_1:  #68 (line in Coconut source)
                like = _coconut_match_set_name_like  #68 (line in Coconut source)
                func = _coconut_match_set_name_func  #68 (line in Coconut source)
                if _is_like(like, Tagged):  #68 (line in Coconut source)

                    return _coconut_tail_call_of(Tagged)(func(Proxy()))  #68 (line in Coconut source)
                else:  #68 (line in Coconut source)
                    _coconut_match_check_1 = False  #68 (line in Coconut source)

        if not _coconut_match_check_1:  #69 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #69 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #69 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #69 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #69 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_18  #69 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_19  #69 (line in Coconut source)
                if not _coconut_match_kwargs:  #69 (line in Coconut source)
                    _coconut_match_check_1 = True  #69 (line in Coconut source)
            if _coconut_match_check_1:  #69 (line in Coconut source)
                like = _coconut_match_set_name_like  #69 (line in Coconut source)
                func = _coconut_match_set_name_func  #69 (line in Coconut source)
                if callable(like) and not (_coconut.isinstance)(like, type) and not (defines)(like, "__dimap__"):  #72 (line in Coconut source)

                    return _coconut_base_compose(Identity, (func, 0, False))  #76 (line in Coconut source)
                else:  #72 (line in Coconut source)
                    _coconut_match_check_1 = False  #69 (line in Coconut source)

        if not _coconut_match_check_1:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #77 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("like" not in _coconut_match_kwargs):  #77 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_args[0]  #77 (line in Coconut source)
                if not _coconut_match_kwargs:  #77 (line in Coconut source)
                    _coconut_match_check_1 = True  #77 (line in Coconut source)
            if _coconut_match_check_1:  #77 (line in Coconut source)
                like = _coconut_match_set_name_like  #77 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Corepresentable", like)  #77 (line in Coconut source)



        if _coconut_match_check_1 is False:  #54 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cotabulate', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)




def tabulated(like: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #80 (line in Coconut source)
    """
    tabulated :: (Representable p, Representable q) => Iso (d -> Rep p c) (d' -> Rep q c') (p d c) (q d' c')
    -- as an optic of Control.Lens
    """  #84 (line in Coconut source)
    return _coconut_lambda_partial(dimap, _coconut_partial(tabulate, like), _coconut_lambda_partial(fmap, lambda p: _coconut_partial(sieve, p)))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tabulated)  #80 (line in Coconut source)


def cotabulated(like: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #88 (line in Coconut source)
    """
    cotabulated :: (Corepresentable p, Corepresentable q) => Iso (Corep p d -> c) (Corep q d' -> c') (p d c) (q d' c')
    """  #91 (line in Coconut source)
    return _coconut_lambda_partial(dimap, _coconut_partial(cotabulate, like), _coconut_lambda_partial(fmap, lambda p: _coconut_partial(cosieve, p)))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cotabulated)  #88 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def firstRep(p: T.Any) -> T.Any:  #95 (line in Coconut source)
    """
    firstRep :: Representable p => p a b -> p (a, c) (b, c)
    """  #98 (line in Coconut source)
    if TYPE_CHECKING:  #99 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(fmap(lambda y: (y, z), sieve(p, x))) for [x, z] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #99 (line in Coconut source)
    else:  #99 (line in Coconut source)
        @_coconut_tco  #99 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #99 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #99 (line in Coconut source)
            if TYPE_CHECKING:  #99 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #99 (line in Coconut source)
                _coconut_match_set_name_z = _coconut.unmatched  #99 (line in Coconut source)
                x = _coconut.unmatched  #99 (line in Coconut source)
                z = _coconut.unmatched  #99 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #99 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #99 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #99 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, z))', _coconut_match_args, _coconut_match_kwargs)  #99 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_args[0]  #99 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_20, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_20) == 2)):  #99 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, z))', _coconut_match_args, _coconut_match_kwargs)  #99 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_20[0]  #99 (line in Coconut source)
            _coconut_match_set_name_z = _coconut_match_temp_20[1]  #99 (line in Coconut source)
            if _coconut_match_kwargs:  #99 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, z))', _coconut_match_args, _coconut_match_kwargs)  #99 (line in Coconut source)
            x = _coconut_match_set_name_x  #99 (line in Coconut source)
            z = _coconut_match_set_name_z  #99 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #99 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, z))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #99 (line in Coconut source)
            return _coconut_tail_call_of(fmap)(lambda y: (y, z), sieve(p, x))  #99 (line in Coconut source)

    return _coconut_tail_call_of(tabulate)(p, (((lambda _coconut_lambda_arg_0: ([(fmap(lambda y: (y, z), sieve(p, x))) for [x, z] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(firstRep)  #95 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def secondRep(p: T.Any) -> T.Any:  #102 (line in Coconut source)
    """
    secondRep :: Representable p => p a b -> p (c, a) (c, b)
    """  #105 (line in Coconut source)
    if TYPE_CHECKING:  #106 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(fmap(lambda y: (z, y), sieve(p, x))) for [z, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #106 (line in Coconut source)
    else:  #106 (line in Coconut source)
        @_coconut_tco  #106 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #106 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #106 (line in Coconut source)
            if TYPE_CHECKING:  #106 (line in Coconut source)
                _coconut_match_set_name_z = _coconut.unmatched  #106 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #106 (line in Coconut source)
                z = _coconut.unmatched  #106 (line in Coconut source)
                x = _coconut.unmatched  #106 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #106 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #106 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #106 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((z, x))', _coconut_match_args, _coconut_match_kwargs)  #106 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_match_args[0]  #106 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 2)):  #106 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((z, x))', _coconut_match_args, _coconut_match_kwargs)  #106 (line in Coconut source)
            _coconut_match_set_name_z = _coconut_match_temp_21[0]  #106 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_21[1]  #106 (line in Coconut source)
            if _coconut_match_kwargs:  #106 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((z, x))', _coconut_match_args, _coconut_match_kwargs)  #106 (line in Coconut source)
            z = _coconut_match_set_name_z  #106 (line in Coconut source)
            x = _coconut_match_set_name_x  #106 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #106 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((z, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #106 (line in Coconut source)
            return _coconut_tail_call_of(fmap)(lambda y: (z, y), sieve(p, x))  #106 (line in Coconut source)

    return _coconut_tail_call_of(tabulate)(p, (((lambda _coconut_lambda_arg_0: ([(fmap(lambda y: (z, y), sieve(p, x))) for [z, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(secondRep)  #102 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def unfirstCorep(p: T.Any) -> T.Any:  #109 (line in Coconut source)
    """
    unfirstCorep :: Corepresentable p => p (a, d) (b, d) -> p a b
    -- (the d is a thunk, as in Control.Arrow's loop)
    """  #113 (line in Coconut source)
    if TYPE_CHECKING:  #114 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(cosieve(p, fmap(lambda x: (x, rec), xs))) for [xs, rec] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #114 (line in Coconut source)
    else:  #114 (line in Coconut source)
        @_coconut_tco  #114 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #114 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #114 (line in Coconut source)
            if TYPE_CHECKING:  #114 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut.unmatched  #114 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut.unmatched  #114 (line in Coconut source)
                xs = _coconut.unmatched  #114 (line in Coconut source)
                rec = _coconut.unmatched  #114 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #114 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #114 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #114 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((xs, rec))', _coconut_match_args, _coconut_match_kwargs)  #114 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_args[0]  #114 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_22, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_22) == 2)):  #114 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((xs, rec))', _coconut_match_args, _coconut_match_kwargs)  #114 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_match_temp_22[0]  #114 (line in Coconut source)
            _coconut_match_set_name_rec = _coconut_match_temp_22[1]  #114 (line in Coconut source)
            if _coconut_match_kwargs:  #114 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((xs, rec))', _coconut_match_args, _coconut_match_kwargs)  #114 (line in Coconut source)
            xs = _coconut_match_set_name_xs  #114 (line in Coconut source)
            rec = _coconut_match_set_name_rec  #114 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #114 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((xs, rec))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #114 (line in Coconut source)
            return _coconut_tail_call_of(cosieve)(p, fmap(lambda x: (x, rec), xs))  #114 (line in Coconut source)

    return _coconut_tail_call_of(cotabulate)(p, loop(((lambda _coconut_lambda_arg_0: ([(cosieve(p, fmap(lambda x: (x, rec), xs))) for [xs, rec] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfirstCorep)  #109 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def unsecondCorep(p: T.Any) -> T.Any:  #117 (line in Coconut source)
    """
    unsecondCorep :: Corepresentable p => p (d, a) (d, b) -> p a b
    """  #120 (line in Coconut source)
    if TYPE_CHECKING:  #121 (line in Coconut source)
        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(cosieve(p, fmap(lambda x: (rec, x), xs))[::-1]) for [xs, rec] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #121 (line in Coconut source)
    else:  #121 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #121 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #121 (line in Coconut source)
            if TYPE_CHECKING:  #121 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut.unmatched  #121 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut.unmatched  #121 (line in Coconut source)
                xs = _coconut.unmatched  #121 (line in Coconut source)
                rec = _coconut.unmatched  #121 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #121 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #121 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #121 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((xs, rec))', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_match_args[0]  #121 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_23, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_23) == 2)):  #121 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((xs, rec))', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_match_temp_23[0]  #121 (line in Coconut source)
            _coconut_match_set_name_rec = _coconut_match_temp_23[1]  #121 (line in Coconut source)
            if _coconut_match_kwargs:  #121 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((xs, rec))', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)
            xs = _coconut_match_set_name_xs  #121 (line in Coconut source)
            rec = _coconut_match_set_name_rec  #121 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #121 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((xs, rec))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #121 (line in Coconut source)
            return cosieve(p, fmap(lambda x: (rec, x), xs))[::-1]  #121 (line in Coconut source)

    return _coconut_tail_call_of(cotabulate)(p, loop(((lambda _coconut_lambda_arg_0: ([(cosieve(p, fmap(lambda x: (rec, x), xs))[::-1]) for [xs, rec] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsecondCorep)  #117 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def closedCorep(p: T.Any) -> T.Any:  #124 (line in Coconut source)
    """
    closedCorep :: Corepresentable p => p a b -> p (x -> a) (x -> b)
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(cotabulate)(p, lambda fs: lambda x: cosieve(p, fmap(lambda f: f(x), fs)))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closedCorep)  #124 (line in Coconut source)


class Prep(_coconut.NamedTuple("Prep", [("input", 'T.Any'), ("inner", 'T.Any')]), Monadic[T.Any]):  #131 (line in Coconut source)
    """
    data Prep p a = forall x. Prep x (p x a)
    -- the left adjoint of Star: prepAdj and unprepAdj go between functions
    --  from Prep p to g and from p to Star g
    """  #136 (line in Coconut source)

    __slots__ = ()  #131 (line in Coconut source)
    _coconut_is_data = True  #131 (line in Coconut source)
    __match_args__ = ('input', 'inner')  #131 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #131 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #131 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #131 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #131 (line in Coconut source)
    def __eq__(self, other):  #131 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #131 (line in Coconut source)
    def __hash__(self):  #131 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #131 (line in Coconut source)
    if not TYPE_CHECKING:  #131 (line in Coconut source)
        input: T.Any  #131 (line in Coconut source)
        inner: T.Any  #131 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #131 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #131 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #131 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #131 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #131 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (input, inner,) = _coconut.data_field_getters(2)  #131 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #131 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #131 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #131 (line in Coconut source)
        __iter_getitem__ = None  #131 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Prep:  #138 (line in Coconut source)
        return Prep(  #138 (line in Coconut source)
            self.input, rmap(func, self.inner))  #139 (line in Coconut source)

    # (every Representable profunctor is the same as a Star)


    @staticmethod  #144 (line in Coconut source)
    def __pure__(x: T.Any) -> Prep:  #145 (line in Coconut source)
        return Prep((), Star(const(pure(x))))  #145 (line in Coconut source)


    def __ap__(self, other: Prep) -> Prep:  #147 (line in Coconut source)
        if TYPE_CHECKING:  #148 (line in Coconut source)
            _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(ap(sieve(self.inner, x), sieve(other.inner, y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #150 (line in Coconut source)
        else:  #148 (line in Coconut source)
            @_coconut_tco  #148 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #148 (line in Coconut source)
            def _coconut_lambda_4(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #148 (line in Coconut source)
                if TYPE_CHECKING:  #148 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #148 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #148 (line in Coconut source)
                    x = _coconut.unmatched  #150 (line in Coconut source)
                    y = _coconut.unmatched  #150 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #148 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #148 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #148 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #148 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #148 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #148 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #148 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_24, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_24) == 2)):  #148 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #148 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_24[0]  #148 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_24[1]  #148 (line in Coconut source)
                if _coconut_match_kwargs:  #148 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #148 (line in Coconut source)
                x = _coconut_match_set_name_x  #148 (line in Coconut source)
                y = _coconut_match_set_name_y  #148 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #148 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #148 (line in Coconut source)
                return _coconut_tail_call_of(ap)(sieve(self.inner, x), sieve(other.inner, y))  #150 (line in Coconut source)

        return Prep(  #148 (line in Coconut source)
            (self.input, other.input),  #149 (line in Coconut source)
            Star(((lambda _coconut_lambda_arg_0: ([(ap(sieve(self.inner, x), sieve(other.inner, y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)))  #150 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[T.Any], Prep]) -> Prep:  #153 (line in Coconut source)
        return Prep(  #154 (line in Coconut source)
            self.input,  #155 (line in Coconut source)
            Star(  #156 (line in Coconut source)
                lambda x: bind(  #157 (line in Coconut source)
                    sieve(self.inner, x), lambda y: _prep_result((asTypeOf)(func(y), self)))))  #158 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('input', 'inner'))  #154 (line in Coconut source)

@_coconut_tco  #164 (line in Coconut source)
def _prep_result(m: Prep) -> T.Any:  #164 (line in Coconut source)
    return _coconut_tail_call_of(sieve)(m.inner, m.input)  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prep_result)  #164 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def prepAdj(nat: _coconut.typing.Callable[[Prep], T.Any], p: T.Any) -> Star:  #167 (line in Coconut source)
    """
    prepAdj :: (forall a. Prep p a -> g a) -> p :-> Star g
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(Star)(lambda x: nat(Prep(x, p)))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prepAdj)  #167 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def unprepAdj(nat: _coconut.typing.Callable[[T.Any], Star], m: Prep) -> T.Any:  #174 (line in Coconut source)
    """
    unprepAdj :: (p :-> Star g) -> Prep p a -> g a
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(nat(m.inner).runStar)(m.input)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unprepAdj)  #174 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def prepUnit(p: T.Any) -> Star:  #181 (line in Coconut source)
    """
    prepUnit :: p :-> Star (Prep p)
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(Star)(lambda x: Prep(x, p))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prepUnit)  #181 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def prepCounit(m: Prep) -> T.Any:  #188 (line in Coconut source)
    """
    prepCounit :: Prep (Star f) a -> f a
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(m.inner.runStar)(m.input)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prepCounit)  #188 (line in Coconut source)


class Coprep(_coconut.NamedTuple("Coprep", [("runCoprep", '_coconut.typing.Callable[[T.Any], T.Any]')]), Wrapper):  #195 (line in Coconut source)
    """
    newtype Coprep p a = Coprep {runCoprep :: forall r. p a r -> r}
    """  #198 (line in Coconut source)

    __slots__ = ()  #195 (line in Coconut source)
    _coconut_is_data = True  #195 (line in Coconut source)
    __match_args__ = ('runCoprep',)  #195 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #195 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #195 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #195 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #195 (line in Coconut source)
    def __eq__(self, other):  #195 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #195 (line in Coconut source)
    def __hash__(self):  #195 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #195 (line in Coconut source)
    if not TYPE_CHECKING:  #195 (line in Coconut source)
        runCoprep: _coconut.typing.Callable[[T.Any], T.Any]  #195 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #195 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #195 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #195 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #195 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #195 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runCoprep,) = _coconut.data_field_getters(1)  #195 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #195 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #195 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #195 (line in Coconut source)
        __iter_getitem__ = None  #195 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Coprep:  #200 (line in Coconut source)
        return Coprep(  #200 (line in Coconut source)
            lambda p: self.runCoprep(lmap(func, p)))  #201 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runCoprep',))  #200 (line in Coconut source)

runCoprep = ((lambda _coconut_obj: _coconut_obj.runCoprep) if TYPE_CHECKING else _coconut.operator.attrgetter("runCoprep"))  #205 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def coprepAdj(nat: _coconut.typing.Callable[[T.Any], Coprep], p: T.Any) -> Costar:  #208 (line in Coconut source)
    """
    coprepAdj :: (forall a. f a -> Coprep p a) -> p :-> Costar f
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(Costar)(lambda xs: nat(xs).runCoprep(p))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coprepAdj)  #208 (line in Coconut source)


def uncoprepAdj(nat: _coconut.typing.Callable[[T.Any], Costar], xs: T.Any) -> Coprep:  #215 (line in Coconut source)
    """
    uncoprepAdj :: (p :-> Costar f) -> f a -> Coprep p a
    """  #218 (line in Coconut source)
    return Coprep(lambda p: nat(p).runCostar(xs))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncoprepAdj)  #215 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def coprepUnit(p: T.Any) -> Costar:  #222 (line in Coconut source)
    """
    coprepUnit :: p :-> Costar (Coprep p)
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(Costar)(lambda m: m.runCoprep(p))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coprepUnit)  #222 (line in Coconut source)


def coprepCounit(xs: T.Any) -> Coprep:  #229 (line in Coconut source)
    """
    coprepCounit :: f a -> Coprep (Costar f) a
    """  #232 (line in Coconut source)
    return Coprep(lambda p: p.runCostar(xs))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coprepCounit)  #229 (line in Coconut source)


__all__ = [  #236 (line in Coconut source)
    "tabulate",  #237 (line in Coconut source)
    "tabulated",  #238 (line in Coconut source)
    "firstRep",  #239 (line in Coconut source)
    "secondRep",  #240 (line in Coconut source)
    "cotabulate",  #241 (line in Coconut source)
    "cotabulated",  #242 (line in Coconut source)
    "unfirstCorep",  #243 (line in Coconut source)
    "unsecondCorep",  #244 (line in Coconut source)
    "closedCorep",  #245 (line in Coconut source)
    "Prep",  #246 (line in Coconut source)
    "prepAdj",  #247 (line in Coconut source)
    "unprepAdj",  #248 (line in Coconut source)
    "prepUnit",  #249 (line in Coconut source)
    "prepCounit",  #250 (line in Coconut source)
    "Coprep",  #251 (line in Coconut source)
    "runCoprep",  #252 (line in Coconut source)
    "coprepAdj",  #253 (line in Coconut source)
    "uncoprepAdj",  #254 (line in Coconut source)
    "coprepUnit",  #255 (line in Coconut source)
    "coprepCounit"]  #256 (line in Coconut source)
