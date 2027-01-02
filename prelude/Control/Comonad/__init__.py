#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xab30abf6

# Compiled with Coconut version 3.4.0-post_dev144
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #25 (line in Coconut source)
    import typing as T  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    try:  #25 (line in Coconut source)
        T = _coconut.typing  #25 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #25 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #25 (line in Coconut source)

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

        _coconut_case_w_0 = w  #38 (line in Coconut source)
        if (defines)(_coconut_case_w_0, "__extract__"):  #38 (line in Coconut source)
            return method(_coconut_case_w_0, "__extract__")()  #38 (line in Coconut source)
        _coconut_case_w_1 = _coconut_sentinel  #39 (line in Coconut source)
        raise TypeError(f"no Comonad instance for {type(_coconut_case_w_1).__name__}")  #40 (line in Coconut source)


else:  #32 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    @_coconut_match_params('0 w', {"w": 'T.Any', "return": 'T.Any'})  #32 (line in Coconut source)
    def extract(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #32 (line in Coconut source)
        """
    extract :: Comonad w => w a -> a
    -- the value in focus
    """  #32 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #32 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #32 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #32 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #32 (line in Coconut source)
        if not _coconut_match_check_0:  #38 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("w" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("w")  #38 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_0  #38 (line in Coconut source)
                if not _coconut_match_kwargs:  #38 (line in Coconut source)
                    _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                w = _coconut_match_set_name_w  #38 (line in Coconut source)
                if (defines)(w, "__extract__"):  #38 (line in Coconut source)

                    return _coconut_tail_call_of(method(w, "__extract__"))()  #38 (line in Coconut source)
                else:  #38 (line in Coconut source)
                    _coconut_match_check_0 = False  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #39 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("w" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("w")  #39 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_1  #39 (line in Coconut source)
                if not _coconut_match_kwargs:  #39 (line in Coconut source)
                    _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                w = _coconut_match_set_name_w  #39 (line in Coconut source)

                raise TypeError(f"no Comonad instance for {type(w).__name__}")  #40 (line in Coconut source)



        if _coconut_match_check_0 is False:  #32 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def extract', _coconut_match_args, _coconut_match_kwargs)  #32 (line in Coconut source)




if TYPE_CHECKING:  #43 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    def duplicate(w: T.Any) -> T.Any:  #43 (line in Coconut source)
        """
    duplicate :: Comonad w => w a -> w (w a)
    -- w with, at each position, w refocused there
    """  #43 (line in Coconut source)

        _coconut_case_w_2 = w  #49 (line in Coconut source)
        if (defines)(_coconut_case_w_2, "__duplicate__"):  #49 (line in Coconut source)
            return method(_coconut_case_w_2, "__duplicate__")()  #49 (line in Coconut source)
        _coconut_case_w_3 = _coconut_sentinel  #50 (line in Coconut source)
        if (defines)(_coconut_case_w_3, "__extend__"):  #50 (line in Coconut source)
            return method(_coconut_case_w_3, "__extend__")(ident)  #50 (line in Coconut source)
        _coconut_case_w_4 = _coconut_sentinel  #51 (line in Coconut source)
        raise TypeError(f"no Comonad instance for {type(_coconut_case_w_4).__name__}")  #52 (line in Coconut source)


else:  #43 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    @_coconut_match_params('0 w', {"w": 'T.Any', "return": 'T.Any'})  #43 (line in Coconut source)
    def duplicate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #43 (line in Coconut source)
        """
    duplicate :: Comonad w => w a -> w (w a)
    -- w with, at each position, w refocused there
    """  #43 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #43 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #43 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #43 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #43 (line in Coconut source)
        if not _coconut_match_check_1:  #49 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #49 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("w" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("w")  #49 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_2  #49 (line in Coconut source)
                if not _coconut_match_kwargs:  #49 (line in Coconut source)
                    _coconut_match_check_1 = True  #49 (line in Coconut source)
            if _coconut_match_check_1:  #49 (line in Coconut source)
                w = _coconut_match_set_name_w  #49 (line in Coconut source)
                if (defines)(w, "__duplicate__"):  #49 (line in Coconut source)

                    return _coconut_tail_call_of(method(w, "__duplicate__"))()  #49 (line in Coconut source)
                else:  #49 (line in Coconut source)
                    _coconut_match_check_1 = False  #49 (line in Coconut source)

        if not _coconut_match_check_1:  #50 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #50 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("w" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("w")  #50 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_3  #50 (line in Coconut source)
                if not _coconut_match_kwargs:  #50 (line in Coconut source)
                    _coconut_match_check_1 = True  #50 (line in Coconut source)
            if _coconut_match_check_1:  #50 (line in Coconut source)
                w = _coconut_match_set_name_w  #50 (line in Coconut source)
                if (defines)(w, "__extend__"):  #50 (line in Coconut source)

                    return _coconut_tail_call_of(method(w, "__extend__"))(ident)  #50 (line in Coconut source)
                else:  #50 (line in Coconut source)
                    _coconut_match_check_1 = False  #50 (line in Coconut source)

        if not _coconut_match_check_1:  #51 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #51 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("w" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("w")  #51 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_4  #51 (line in Coconut source)
                if not _coconut_match_kwargs:  #51 (line in Coconut source)
                    _coconut_match_check_1 = True  #51 (line in Coconut source)
            if _coconut_match_check_1:  #51 (line in Coconut source)
                w = _coconut_match_set_name_w  #51 (line in Coconut source)

                raise TypeError(f"no Comonad instance for {type(w).__name__}")  #52 (line in Coconut source)



        if _coconut_match_check_1 is False:  #43 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def duplicate', _coconut_match_args, _coconut_match_kwargs)  #43 (line in Coconut source)




if TYPE_CHECKING:  #55 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    def extend(func: _coconut.typing.Callable[[T.Any], T.Any], w: T.Any) -> T.Any:  #55 (line in Coconut source)
        """
    extend :: Comonad w => (w a -> b) -> w a -> w b
    -- func applied at every position, to w refocused there
    """  #55 (line in Coconut source)

        _coconut_case_w_5 = w  #61 (line in Coconut source)
        if (defines)(_coconut_case_w_5, "__extend__"):  #61 (line in Coconut source)
            return method(_coconut_case_w_5, "__extend__")(func)  #61 (line in Coconut source)
        _coconut_case_w_6 = _coconut_sentinel  #62 (line in Coconut source)
        return fmap(func, duplicate(_coconut_case_w_6))  #62 (line in Coconut source)


else:  #55 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    @_coconut_match_params('0 func, w', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "w": 'T.Any', "return": 'T.Any'})  #55 (line in Coconut source)
    def extend(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #55 (line in Coconut source)
        """
    extend :: Comonad w => (w a -> b) -> w a -> w b
    -- func applied at every position, to w refocused there
    """  #55 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #55 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #55 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #55 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #55 (line in Coconut source)
        if not _coconut_match_check_2:  #61 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #61 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("w" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #61 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("w")  #61 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_5  #61 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_6  #61 (line in Coconut source)
                if not _coconut_match_kwargs:  #61 (line in Coconut source)
                    _coconut_match_check_2 = True  #61 (line in Coconut source)
            if _coconut_match_check_2:  #61 (line in Coconut source)
                func = _coconut_match_set_name_func  #61 (line in Coconut source)
                w = _coconut_match_set_name_w  #61 (line in Coconut source)
                if (defines)(w, "__extend__"):  #61 (line in Coconut source)

                    return _coconut_tail_call_of(method(w, "__extend__"))(func)  #61 (line in Coconut source)
                else:  #61 (line in Coconut source)
                    _coconut_match_check_2 = False  #61 (line in Coconut source)

        if not _coconut_match_check_2:  #62 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #62 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("w" in _coconut_match_kwargs)):  #62 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #62 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("w")  #62 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_7  #62 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_8  #62 (line in Coconut source)
                if not _coconut_match_kwargs:  #62 (line in Coconut source)
                    _coconut_match_check_2 = True  #62 (line in Coconut source)
            if _coconut_match_check_2:  #62 (line in Coconut source)
                func = _coconut_match_set_name_func  #62 (line in Coconut source)
                w = _coconut_match_set_name_w  #62 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(func, duplicate(w))  #62 (line in Coconut source)



        if _coconut_match_check_2 is False:  #55 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def extend', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)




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

        _coconut_case_wf_0 = wf  #106 (line in Coconut source)
        _coconut_case_w_7 = w  #106 (line in Coconut source)
        if (defines)(_coconut_case_wf_0, "__capply__"):  #106 (line in Coconut source)
            return method(_coconut_case_wf_0, "__capply__")(_coconut_case_w_7)  #106 (line in Coconut source)
        _coconut_case_wf_1 = _coconut_sentinel  #107 (line in Coconut source)
        return ap(_coconut_case_wf_1, w)  #107 (line in Coconut source)


else:  #99 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    @_coconut_match_params('0 wf, w', {"wf": 'T.Any', "w": 'T.Any', "return": 'T.Any'})  #99 (line in Coconut source)
    def capply(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #99 (line in Coconut source)
        """
    (<@>) :: ComonadApply w => w (a -> b) -> w a -> w b
    -- zips two structures together: (<*>), except for the types (such as
    --  Env, Store, and Traced) that have a __capply__(self, other) method
    """  #99 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #99 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #99 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #99 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #99 (line in Coconut source)
        if not _coconut_match_check_3:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #106 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("wf" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("w" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("wf")  #106 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("w")  #106 (line in Coconut source)
                _coconut_match_set_name_wf = _coconut_match_temp_9  #106 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_10  #106 (line in Coconut source)
                if not _coconut_match_kwargs:  #106 (line in Coconut source)
                    _coconut_match_check_3 = True  #106 (line in Coconut source)
            if _coconut_match_check_3:  #106 (line in Coconut source)
                wf = _coconut_match_set_name_wf  #106 (line in Coconut source)
                w = _coconut_match_set_name_w  #106 (line in Coconut source)
                if (defines)(wf, "__capply__"):  #106 (line in Coconut source)

                    return _coconut_tail_call_of(method(wf, "__capply__"))(w)  #106 (line in Coconut source)
                else:  #106 (line in Coconut source)
                    _coconut_match_check_3 = False  #106 (line in Coconut source)

        if not _coconut_match_check_3:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #107 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("wf" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("w" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("wf")  #107 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("w")  #107 (line in Coconut source)
                _coconut_match_set_name_wf = _coconut_match_temp_11  #107 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_12  #107 (line in Coconut source)
                if not _coconut_match_kwargs:  #107 (line in Coconut source)
                    _coconut_match_check_3 = True  #107 (line in Coconut source)
            if _coconut_match_check_3:  #107 (line in Coconut source)
                wf = _coconut_match_set_name_wf  #107 (line in Coconut source)
                w = _coconut_match_set_name_w  #107 (line in Coconut source)

                return _coconut_tail_call_of(ap)(wf, w)  #107 (line in Coconut source)



        if _coconut_match_check_3 is False:  #99 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def capply', _coconut_match_args, _coconut_match_kwargs)  #99 (line in Coconut source)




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
def liftW3(  #138 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any],  #139 (line in Coconut source)
    w1: T.Any,  #140 (line in Coconut source)
    w2: T.Any,  #141 (line in Coconut source)
    w3: T.Any  #142 (line in Coconut source)
    ) -> T.Any:  #143 (line in Coconut source)
    """
    liftW3 :: ComonadApply w => (a -> b -> c -> d) -> w a -> w b -> w c -> w d
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(capply)(liftW2(lambda x, y: _coconut_partial(func, x, y), w1, w2), w3)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftW3)  #138 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def wfix(w: T.Any) -> T.Any:  #150 (line in Coconut source)
    """
    wfix :: Comonad w => w (w a -> a) -> a
    -- the value in focus, when each position holds a function that
    --  computes its value from everyone's values, as in a spreadsheet.
    --  Python is strict, so this only works for the comonads whose values
    --  are computed when they're looked at (Store, Traced, and lazy
    --  Cofrees): wfix(store(cell, "A1"))
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(extract(w))(extend(wfix, w))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wfix)  #150 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def kfix(w: T.Any) -> T.Any:  #162 (line in Coconut source)
    """
    kfix :: ComonadApply w => w (w a -> a) -> w a
    -- wfix at every position: the whole spreadsheet
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(extend)(wfix, w)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kfix)  #162 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def cfix(func: _coconut.typing.Callable[[T.Any], T.Any], like: T.Any) -> T.Any:  #170 (line in Coconut source)
    """
    cfix :: Comonad w => (w a -> a) -> w a
    -- kfix, with the same function at every position of a w that's like
    --  another one
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(kfix)(fmap(const(func), like))  #176 (line in Coconut source)


# Cokleisli arrows:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cfix)  #170 (line in Coconut source)


class Cokleisli(_coconut.NamedTuple("Cokleisli", [("runCokleisli", '_coconut.typing.Callable[[T.Any], T.Any]')]), Monadic[T.Any], Wrapper):  #182 (line in Coconut source)
    """
    newtype Cokleisli w a b = Cokleisli {runCokleisli :: w a -> b}
    -- the arrows of a comonad (for Control.Arrow's functions), and a
    --  Monad in b
    """  #187 (line in Coconut source)

    __slots__ = ()  #182 (line in Coconut source)
    _coconut_is_data = True  #182 (line in Coconut source)
    __match_args__ = ('runCokleisli',)  #182 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #182 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #182 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #182 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #182 (line in Coconut source)
    def __eq__(self, other):  #182 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #182 (line in Coconut source)
    def __hash__(self):  #182 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #182 (line in Coconut source)
    if not TYPE_CHECKING:  #182 (line in Coconut source)
        runCokleisli: _coconut.typing.Callable[[T.Any], T.Any]  #182 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #182 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #182 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #182 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #182 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #182 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runCokleisli,) = _coconut.data_field_getters(1)  #182 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #182 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #182 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #182 (line in Coconut source)
        __iter_getitem__ = None  #182 (line in Coconut source)

    @staticmethod  #189 (line in Coconut source)
    def __arr__(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Cokleisli:  #190 (line in Coconut source)
        return Cokleisli(_coconut_base_compose(extract, (func, 0, False)))  #190 (line in Coconut source)


    def __andThen__(self, other: Cokleisli) -> Cokleisli:  #192 (line in Coconut source)
        return Cokleisli(  #192 (line in Coconut source)
            cokleisli(self.runCokleisli, other.runCokleisli))  #193 (line in Coconut source)


    def __first__(self) -> Cokleisli:  #196 (line in Coconut source)
        return Cokleisli(lambda w: (self.runCokleisli(fmap(_coconut.operator.itemgetter((0)), w)), extract(w)[1]))  #197 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> Cokleisli:  #199 (line in Coconut source)
        return Cokleisli(_coconut_base_compose(self.runCokleisli, (func, 0, False)))  #199 (line in Coconut source)


    @staticmethod  #201 (line in Coconut source)
    def __pure__(x: T.Any) -> Cokleisli:  #202 (line in Coconut source)
        return Cokleisli(const(x))  #202 (line in Coconut source)


    def __bind__(self, func: T.Any) -> Cokleisli:  #204 (line in Coconut source)
        return Cokleisli(lambda w: ((asTypeOf)(func(self.runCokleisli(w)), self)).runCokleisli(w))  #205 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runCokleisli',))  #205 (line in Coconut source)

runCokleisli = ((lambda _coconut_obj: _coconut_obj.runCokleisli) if TYPE_CHECKING else _coconut.operator.attrgetter("runCokleisli"))  #208 (line in Coconut source)


_coconut_op_U3c_U40_U3e = capply  #215 (line in Coconut source)
_coconut_op_U3c_U40_U40_U3e = capplyFlipped  #216 (line in Coconut source)
_coconut_op_U40_U3e = capplyRight  #217 (line in Coconut source)
_coconut_op_U3c_U40 = capplyLeft  #218 (line in Coconut source)


_coconut_op_U3d_U3e_U3e = extendFlipped  #225 (line in Coconut source)
_coconut_op_U3d_U3e_U3d = cokleisli  #226 (line in Coconut source)
_coconut_op_U3d_U3c_U3d = cokleisliFrom  #227 (line in Coconut source)
_coconut_op_U3c_U3c_U3c_U3d = extend  #228 (line in Coconut source)


__all__ = [  #231 (line in Coconut source)
    "extract",  #232 (line in Coconut source)
    "duplicate",  #233 (line in Coconut source)
    "extend",  #234 (line in Coconut source)
    "extendFlipped",  #235 (line in Coconut source)
    "cokleisli",  #236 (line in Coconut source)
    "cokleisliFrom",  #237 (line in Coconut source)
    "liftW", "_coconut_op_U3d_U3e_U3e", "_coconut_op_U3d_U3e_U3d", "_coconut_op_U3d_U3c_U3d", "_coconut_op_U3c_U3c_U3c_U3d",  #238 (line in Coconut source)
    "capply",  #243 (line in Coconut source)
    "capplyFlipped",  #244 (line in Coconut source)
    "capplyRight",  #245 (line in Coconut source)
    "capplyLeft",  #246 (line in Coconut source)
    "liftW2",  #247 (line in Coconut source)
    "liftW3",  #248 (line in Coconut source)
    "wfix",  #249 (line in Coconut source)
    "kfix",  #250 (line in Coconut source)
    "cfix",  #251 (line in Coconut source)
    "Cokleisli",  #252 (line in Coconut source)
    "runCokleisli", "_coconut_op_U3c_U40_U3e", "_coconut_op_U3c_U40_U40_U3e", "_coconut_op_U40_U3e", "_coconut_op_U3c_U40"]  #253 (line in Coconut source)
