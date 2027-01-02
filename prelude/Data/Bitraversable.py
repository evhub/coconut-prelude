#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcbd42731

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Data/Bitraversable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Bitraversable: traversals over both arguments of a Bifunctor.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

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

        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #25 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #26 (line in Coconut source)
        _coconut_case_x_0 = x  #24 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__bitraverse__"):  #24 (line in Coconut source)
            return method(_coconut_case_x_0, "__bitraverse__")(f, g)  #24 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #25 (line in Coconut source)
            a = _coconut_sentinel  #25 (line in Coconut source)
            return fmap(Left, f(a))  #25 (line in Coconut source)
        if _coconut.isinstance(x, Right):  #26 (line in Coconut source)
            b = _coconut_sentinel  #26 (line in Coconut source)
            return fmap(Right, g(b))  #26 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((x,)))  #27 (line in Coconut source)
        _coconut_case_item_0 = x  #27 (line in Coconut source)
        if _coconut.bool():  #31 (line in Coconut source)
            _coconut_case_x_1 = init = p = q = _coconut_sentinel  #27 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #31 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 2  #31 (line in Coconut source)
            if _is_plain_tuple(_coconut_case_x_1):  #31 (line in Coconut source)
                return liftA2(lambda c, d: (*init, c, d), f(p), g(q))  #32 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #33 (line in Coconut source)
        raise TypeError(f"{type(_coconut_case_x_2).__name__} is not Bitraversable")  #34 (line in Coconut source)


else:  #19 (line in Coconut source)
    @_coconut_tco  #19 (line in Coconut source)
    @_coconut_match_params('0 f, g, x', {"f": '_coconut.typing.Callable[[T.Any], T.Any]', "g": '_coconut.typing.Callable[[T.Any], T.Any]', "x": 'T.Any', "return": 'T.Any'})  #19 (line in Coconut source)
    def bitraverse(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #19 (line in Coconut source)
        """
    bitraverse :: Applicative f => (a -> f c) -> (b -> f d) -> t a b -> f (t c d)
    """  #19 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #19 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #19 (line in Coconut source)

        _coconut_match_iterators_0 = _coconut_match_iterators()  #19 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #19 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #19 (line in Coconut source)
        if not _coconut_match_check_0:  #24 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #24 (line in Coconut source)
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
                f = _coconut_match_set_name_f  #24 (line in Coconut source)
                g = _coconut_match_set_name_g  #24 (line in Coconut source)
                x = _coconut_match_set_name_x  #24 (line in Coconut source)
                if not TYPE_CHECKING:  #24 (line in Coconut source)
                    x, = _coconut_match_iterators_0.give_all(x)  #24 (line in Coconut source)
                if (defines)(x, "__bitraverse__"):  #24 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #24 (line in Coconut source)
                        x, = _coconut_match_iterators_0.finish((0,), x)  #24 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__bitraverse__"))(f, g)  #24 (line in Coconut source)
                else:  #24 (line in Coconut source)
                    _coconut_match_check_0 = False  #24 (line in Coconut source)

        if not _coconut_match_check_0:  #25 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #25 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("f" not in _coconut_match_kwargs):  #25 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_args[0]  #25 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2]  #25 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #25 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Left, 'Left', 1)  # type: _coconut_matched_fields  #25 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #25 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_4[0]  #25 (line in Coconut source)
                        if not _coconut_match_kwargs:  #25 (line in Coconut source)
                            _coconut_match_check_0 = True  #25 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #25 (line in Coconut source)
                        _coconut_match_check_0 = None  #25 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Left, 'Left', 1, ())  #25 (line in Coconut source)
            if _coconut_match_check_0:  #25 (line in Coconut source)
                f = _coconut_match_set_name_f  #25 (line in Coconut source)
                a = _coconut_match_set_name_a  #25 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #25 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #25 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(Left, f(a))  #25 (line in Coconut source)

        if not _coconut_match_check_0:  #26 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #26 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("g" not in _coconut_match_kwargs):  #26 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_args[1]  #26 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2]  #26 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #26 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Right, 'Right', 1)  # type: _coconut_matched_fields  #26 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #26 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_6[0]  #26 (line in Coconut source)
                        if not _coconut_match_kwargs:  #26 (line in Coconut source)
                            _coconut_match_check_0 = True  #26 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #26 (line in Coconut source)
                        _coconut_match_check_0 = None  #26 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, Right, 'Right', 1, ())  #26 (line in Coconut source)
            if _coconut_match_check_0:  #26 (line in Coconut source)
                g = _coconut_match_set_name_g  #26 (line in Coconut source)
                b = _coconut_match_set_name_b  #26 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #26 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #26 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(Right, g(b))  #26 (line in Coconut source)

        if not _coconut_match_check_0:  #27 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #27 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #27 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #27 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #27 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #27 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_temp_9) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0)):  #27 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_7  #27 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_8  #27 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #27 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_temp_9), _coconut_match_temp_9)) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_9) is not _coconut.list else _coconut_match_temp_9  #27 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_10) >= 2:  #27 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_10[-2]  #27 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_10[-1]  #27 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10[:-2]  #27 (line in Coconut source)
                        _coconut_match_set_name_init = _coconut_match_temp_11  #27 (line in Coconut source)
                        if not _coconut_match_kwargs:  #27 (line in Coconut source)
                            _coconut_match_check_0 = True  #27 (line in Coconut source)
            if _coconut_match_check_0:  #27 (line in Coconut source)
                f = _coconut_match_set_name_f  #27 (line in Coconut source)
                g = _coconut_match_set_name_g  #27 (line in Coconut source)
                x = _coconut_match_set_name_x  #27 (line in Coconut source)
                p = _coconut_match_set_name_p  #27 (line in Coconut source)
                q = _coconut_match_set_name_q  #27 (line in Coconut source)
                init = _coconut_match_set_name_init  #27 (line in Coconut source)
                if not TYPE_CHECKING:  #27 (line in Coconut source)
                    x, = _coconut_match_iterators_0.give_all(x)  #27 (line in Coconut source)
                if _is_plain_tuple(x):  #31 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #27 (line in Coconut source)
                        x, = _coconut_match_iterators_0.finish((0,), x)  #27 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types))):  #27 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(f, g, (*init, p, q) as x, if _is_plain_tuple(x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #27 (line in Coconut source)

                    return _coconut_tail_call_of(liftA2)(lambda c, d: (*init, c, d), f(p), g(q))  #32 (line in Coconut source)
                else:  #31 (line in Coconut source)
                    _coconut_match_check_0 = False  #27 (line in Coconut source)

        if not _coconut_match_check_0:  #33 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #33 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #33 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #33 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12  #33 (line in Coconut source)
                if not _coconut_match_kwargs:  #33 (line in Coconut source)
                    _coconut_match_check_0 = True  #33 (line in Coconut source)
            if _coconut_match_check_0:  #33 (line in Coconut source)
                x = _coconut_match_set_name_x  #33 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #33 (line in Coconut source)
                    x, = _coconut_match_iterators_0.finish((0,), x)  #33 (line in Coconut source)

                raise TypeError(f"{type(x).__name__} is not Bitraversable")  #34 (line in Coconut source)



        if not _coconut_match_check_0:  #19 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def bitraverse', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #19 (line in Coconut source)




@_coconut_tco  #37 (line in Coconut source)
def bisequenceA(x: T.Any) -> T.Any:  #37 (line in Coconut source)
    """
    bisequenceA :: Applicative f => t (f a) (f b) -> f (t a b)
    """  #40 (line in Coconut source)
    return _coconut_tail_call_of(bitraverse)(ident, ident, x)  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bisequenceA)  #37 (line in Coconut source)


bisequence = bisequenceA  #44 (line in Coconut source)
bimapM = bitraverse  #45 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def bifor(x: T.Any, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #48 (line in Coconut source)
    """
    bifor :: Applicative f => t a b -> (a -> f c) -> (b -> f d) -> f (t c d)
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of(bitraverse)(f, g, x)  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bifor)  #48 (line in Coconut source)


biforM = bifor  #55 (line in Coconut source)


if TYPE_CHECKING:  #58 (line in Coconut source)
    _Step = _coconut.TypeAliasType("_Step", '_coconut.typing.Callable[[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]')  # type: _coconut.typing.TypeAlias  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    _Step = _coconut_type_alias('_Step', '_coconut.typing.Callable[[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]', _coconut.globals())  #58 (line in Coconut source)



def bimapAccumL(f: _Step, g: _Step, init: T.Any, x: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #61 (line in Coconut source)
    """
    bimapAccumL :: Bitraversable t => (a -> b -> (a, c)) -> (a -> d -> (a, e)) -> a -> t b d -> (a, t c e)
    -- maps over both arguments while passing an accumulator from left to
    --  right: a traversal in State
    """  #66 (line in Coconut source)
    _coconut_where_step_0 = (lambda h: (lambda a: State(lambda s: h(s, a)[::-1])))  #68 (line in Coconut source)
    _coconut_where_y_0, _coconut_where_acc_0 = (runState)(bitraverse(_coconut_where_step_0(f), _coconut_where_step_0(g), x), init)  #69 (line in Coconut source)


    return (_coconut_where_acc_0, _coconut_where_y_0)  #67 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bimapAccumL)  #61 (line in Coconut source)


def bimapAccumR(f: _Step, g: _Step, init: T.Any, x: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #72 (line in Coconut source)
    """
    bimapAccumR :: Bitraversable t => (a -> b -> (a, c)) -> (a -> d -> (a, e)) -> a -> t b d -> (a, t c e)
    """  #75 (line in Coconut source)
    # the results are found from right to left, then put back in place
    _coconut_where_acc_1, _coconut_where_results_0 = mapAccumR(  #78 (line in Coconut source)
        lambda s, e: (f if (isinstance)(e, Left) else g)(s, e.x), init, _bitoList(x))  #79 (line in Coconut source)
    _coconut_where_put_back_0 = lambda rest, _: (rest[1:], rest[0])  #81 (line in Coconut source)
    _coconut_where___0, _coconut_where_y_1 = bimapAccumL(_coconut_where_put_back_0, _coconut_where_put_back_0, _coconut_where_results_0, x)  #82 (line in Coconut source)


    return (_coconut_where_acc_1, _coconut_where_y_1)  #76 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bimapAccumR)  #72 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def bimapAccumM(  #85 (line in Coconut source)
    f: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #86 (line in Coconut source)
    g: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #87 (line in Coconut source)
    init: T.Any,  #88 (line in Coconut source)
    x: T.Any  #89 (line in Coconut source)
    ) -> T.Any:  #90 (line in Coconut source)
    """
    bimapAccumM :: (Monad m, Bitraversable t) => (a -> b -> m (a, c)) -> (a -> d -> m (a, e)) -> a -> t b d -> m (a, t c e)
    """  #93 (line in Coconut source)
    _coconut_where_step_1 = (lambda h: (lambda a: StateT(lambda s: (fmap)(_coconut.operator.itemgetter((_coconut.slice(None, None, -1))), h(s, a)))))  #99 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((_coconut.slice(None, None, -1))),  #94 (line in Coconut source)
        (runStateT)(  #96 (line in Coconut source)
        bitraverse(_coconut_where_step_1(f), _coconut_where_step_1(g), x)  #95 (line in Coconut source)
        , init))  #96 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bimapAccumM)  #85 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def biforAccumM(  #102 (line in Coconut source)
    init: T.Any,  #103 (line in Coconut source)
    x: T.Any,  #104 (line in Coconut source)
    f: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #105 (line in Coconut source)
    g: _coconut.typing.Callable[[T.Any, T.Any], T.Any]  #106 (line in Coconut source)
    ) -> T.Any:  #107 (line in Coconut source)
    """
    biforAccumM :: (Monad m, Bitraversable t) => a -> t b d -> (a -> b -> m (a, c)) -> (a -> d -> m (a, e)) -> m (a, t c e)
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(bimapAccumM)(f, g, init, x)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biforAccumM)  #102 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def bimapDefault(f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #114 (line in Coconut source)
    """
    bimapDefault :: Bitraversable t => (a -> b) -> (c -> d) -> t a c -> t b d
    -- a __bimap__ for types that define __bitraverse__
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of((runIdentity))(bitraverse(_coconut_base_compose(f, (Identity, 0, False)), _coconut_base_compose(g, (Identity, 0, False)), x))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bimapDefault)  #114 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def bifoldMapDefault(f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #122 (line in Coconut source)
    """
    bifoldMapDefault :: (Bitraversable t, Monoid m) => (a -> m) -> (b -> m) -> t a b -> m
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of((getConst))(bitraverse(_coconut_base_compose(f, (Const, 0, False)), _coconut_base_compose(g, (Const, 0, False)), x))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bifoldMapDefault)  #122 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def firstA(f: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #129 (line in Coconut source)
    """
    firstA :: (Bitraversable t, Applicative f) => (a -> f c) -> t a b -> f (t c b)
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(bitraverse)(f, pure, x)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(firstA)  #129 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def secondA(g: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #136 (line in Coconut source)
    """
    secondA :: (Bitraversable t, Applicative f) => (b -> f c) -> t a b -> f (t a c)
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(bitraverse)(pure, g, x)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(secondA)  #136 (line in Coconut source)


__all__ = [  #143 (line in Coconut source)
    "bitraverse",  #144 (line in Coconut source)
    "bisequenceA",  #145 (line in Coconut source)
    "bisequence",  #146 (line in Coconut source)
    "bimapM",  #147 (line in Coconut source)
    "bifor",  #148 (line in Coconut source)
    "biforM",  #149 (line in Coconut source)
    "bimapAccumL",  #150 (line in Coconut source)
    "bimapAccumR",  #151 (line in Coconut source)
    "bimapAccumM",  #152 (line in Coconut source)
    "biforAccumM",  #153 (line in Coconut source)
    "bimapDefault",  #154 (line in Coconut source)
    "bifoldMapDefault",  #155 (line in Coconut source)
    "firstA",  #156 (line in Coconut source)
    "secondA"]  #157 (line in Coconut source)
