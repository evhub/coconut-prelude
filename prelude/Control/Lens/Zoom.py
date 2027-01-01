#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4f0f68e9

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Control/Lens/Zoom.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Lens.Zoom: running an action on part of a state or an environment.

    # adds 1 to the first half of a state that's a pair
    zoom(_1, modify((.+1)))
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.classes import fmap  #10 (line in Coconut source)
from prelude.base.classes import pure  #10 (line in Coconut source)
from prelude.base.classes import liftA2  #10 (line in Coconut source)
from prelude.base.classes import asTypeOf  #10 (line in Coconut source)
from prelude.base.classes import mappend  #10 (line in Coconut source)
from prelude.base.classes import mempty  #10 (line in Coconut source)
from prelude.base.classes import Polymorphic  #10 (line in Coconut source)
from prelude.base.classes import ByType  #10 (line in Coconut source)
from prelude.base.instances import defines  #20 (line in Coconut source)
from prelude.base.instances import method  #20 (line in Coconut source)
from prelude.base.instances import noInstance  #20 (line in Coconut source)
from prelude.Control.Lens.Getter import view  #21 (line in Coconut source)
from prelude.Control.Lens.Internal import applied  #22 (line in Coconut source)
from prelude.Control.Lens.Type import Getter  #23 (line in Coconut source)
from prelude.Control.Lens.Type import Traversal  #23 (line in Coconut source)
from prelude.Control.Monad.Morph import hoist  #24 (line in Coconut source)
from prelude.Control.Monad.Reader.Class import local  #25 (line in Coconut source)
from prelude.Control.Monad.State import State  #26 (line in Coconut source)
from prelude.Control.Monad.State import runState  #26 (line in Coconut source)
from prelude.Control.Monad.State.Class import StateOp  #27 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import RWST  #28 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import runRWST  #28 (line in Coconut source)
from prelude.Control.Monad.Trans.State import StateT  #29 (line in Coconut source)
from prelude.Control.Monad.Trans.State import runStateT  #29 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #30 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #30 (line in Coconut source)


class _Focusing(_coconut.NamedTuple("_Focusing", [("unfocus", 'T.Any')])):  #33 (line in Coconut source)
    """An action in the inner monad that gives a (result, part of the new state) pair."""  #34 (line in Coconut source)

    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('unfocus',)  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        unfocus: T.Any  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unfocus,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> _Focusing:  #36 (line in Coconut source)
        if TYPE_CHECKING:  #36 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((res, func(x))) for [res, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #37 (line in Coconut source)
        else:  #36 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #36 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #36 (line in Coconut source)
                if TYPE_CHECKING:  #36 (line in Coconut source)
                    _coconut_match_set_name_res = _coconut.unmatched  #36 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #36 (line in Coconut source)
                    res = _coconut.unmatched  #37 (line in Coconut source)
                    x = _coconut.unmatched  #37 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #36 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #36 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #36 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #36 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #36 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((res, x))', _coconut_match_args, _coconut_match_kwargs)  #36 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #36 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #36 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((res, x))', _coconut_match_args, _coconut_match_kwargs)  #36 (line in Coconut source)
                _coconut_match_set_name_res = _coconut_match_temp_0[0]  #36 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[1]  #36 (line in Coconut source)
                if _coconut_match_kwargs:  #36 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((res, x))', _coconut_match_args, _coconut_match_kwargs)  #36 (line in Coconut source)
                res = _coconut_match_set_name_res  #36 (line in Coconut source)
                x = _coconut_match_set_name_x  #36 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #36 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((res, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #36 (line in Coconut source)
                return (res, func(x))  #37 (line in Coconut source)

        return _Focusing(  #36 (line in Coconut source)
            (fmap)(((lambda _coconut_lambda_arg_0: ([((res, func(x))) for [res, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0), self.unfocus))  #37 (line in Coconut source)


    @staticmethod  #40 (line in Coconut source)
    def __pure__(x: T.Any) -> _Focusing:  #41 (line in Coconut source)
        return _Focusing(pure((mempty, x)))  #41 (line in Coconut source)


    def __ap__(self, other: _Focusing) -> _Focusing:  #43 (line in Coconut source)
        if TYPE_CHECKING:  #44 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0, _coconut_lambda_arg_1: ([((mappend(r1, r2), func(x))) for [r1, func] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [r2, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #46 (line in Coconut source)
        else:  #44 (line in Coconut source)
            @_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1')  #44 (line in Coconut source)
            def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #44 (line in Coconut source)
                if TYPE_CHECKING:  #44 (line in Coconut source)
                    _coconut_match_set_name_r1 = _coconut.unmatched  #44 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut.unmatched  #44 (line in Coconut source)
                    _coconut_match_set_name_r2 = _coconut.unmatched  #44 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #44 (line in Coconut source)
                    r1 = _coconut.unmatched  #46 (line in Coconut source)
                    func = _coconut.unmatched  #46 (line in Coconut source)
                    r2 = _coconut.unmatched  #46 (line in Coconut source)
                    x = _coconut.unmatched  #46 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #44 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #44 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #44 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #44 (line in Coconut source)
                if not (_coconut_match_args_len == 2):  #44 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((r1, func), (r2, x))', _coconut_match_args, _coconut_match_kwargs)  #44 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #44 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #44 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #44 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((r1, func), (r2, x))', _coconut_match_args, _coconut_match_kwargs)  #44 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #44 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((r1, func), (r2, x))', _coconut_match_args, _coconut_match_kwargs)  #44 (line in Coconut source)
                _coconut_match_set_name_r1 = _coconut_match_temp_1[0]  #44 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_1[1]  #44 (line in Coconut source)
                _coconut_match_set_name_r2 = _coconut_match_temp_2[0]  #44 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2[1]  #44 (line in Coconut source)
                if _coconut_match_kwargs:  #44 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((r1, func), (r2, x))', _coconut_match_args, _coconut_match_kwargs)  #44 (line in Coconut source)
                r1 = _coconut_match_set_name_r1  #44 (line in Coconut source)
                func = _coconut_match_set_name_func  #44 (line in Coconut source)
                r2 = _coconut_match_set_name_r2  #44 (line in Coconut source)
                x = _coconut_match_set_name_x  #44 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #44 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((r1, func), (r2, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #44 (line in Coconut source)
                return (mappend(r1, r2), func(x))  #46 (line in Coconut source)

        return _Focusing(  #44 (line in Coconut source)
            liftA2(  #45 (line in Coconut source)
                (((lambda _coconut_lambda_arg_0, _coconut_lambda_arg_1: ([((mappend(r1, r2), func(x))) for [r1, func] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [r2, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)),  #46 (line in Coconut source)
                self.unfocus,  #47 (line in Coconut source)
                other.unfocus))  #48 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=  #44 (line in Coconut source)
            ('unfocus',))  #48 (line in Coconut source)

def _focus(l: Traversal, run: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #53 (line in Coconut source)
    return ((asTypeOf)(applied(l, _coconut_base_compose(run, (_Focusing, 0, False)), s), _Focusing(None))).unfocus  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_focus)  #53 (line in Coconut source)


if TYPE_CHECKING:  #57 (line in Coconut source)
    @_coconut_tco  #57 (line in Coconut source)
    def zoom(l: Traversal, m: T.Any) -> T.Any:  #57 (line in Coconut source)
        """
    zoom :: Zoom m n s t => Lens' t s -> m c -> n c
    -- runs an action whose state is one part of a larger state, in the
    --  larger state; through a traversal, it's run on every focus, in
    --  order, and the results are mappended
    """  #57 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, StateOp, 'StateOp', 1)  # type: _coconut_matched_fields  #65 (line in Coconut source)
        if _coconut.isinstance(m, StateOp):  #65 (line in Coconut source)
            func = _coconut.data_fields_tuple(_coconut.fields_of(StateOp)(m))[0]  #65 (line in Coconut source)
            return StateOp(lambda s: runIdentity(_focus(l, _coconut_base_compose(func, (Identity, 0, False)), s)))  #65 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #66 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_0):  #66 (line in Coconut source)
            _coconut_case_m_0 = m  #66 (line in Coconut source)
            return ByType(  #66 (line in Coconut source)
                "zoom", lambda example: zoom(l, (asTypeOf)(_coconut_case_m_0, example)))  #67 (line in Coconut source)
        _coconut_case_m_1 = m  #69 (line in Coconut source)
        if (defines)(_coconut_case_m_1, "__zoom__"):  #69 (line in Coconut source)
            return method(_coconut_case_m_1, "__zoom__")(l)  #69 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(State, _coconut.typing.cast(State, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #70 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_1):  #70 (line in Coconut source)
            _coconut_case_m_2 = _coconut_sentinel  #70 (line in Coconut source)
            return State(  #70 (line in Coconut source)
                lambda s: runIdentity(_focus(l, _coconut_base_compose(_coconut_partial(runState, _coconut_case_m_2), (Identity, 0, False)), s)))  #71 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(StateT, _coconut.typing.cast(StateT, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #73 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_2):  #73 (line in Coconut source)
            _coconut_case_m_3 = _coconut_sentinel  #73 (line in Coconut source)
            return StateT(lambda s: _focus(l, _coconut_partial(runStateT, _coconut_case_m_3), s))  #73 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(RWST, _coconut.typing.cast(RWST, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #74 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_3):  #74 (line in Coconut source)
            _coconut_case_m_4 = _coconut_sentinel  #74 (line in Coconut source)
            def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #74 (line in Coconut source)
                if TYPE_CHECKING:  #74 (line in Coconut source)
                    r = s = _coconut.typing.cast(_coconut.typing.Any, None)  #74 (line in Coconut source)
                else:  #74 (line in Coconut source)
                    try: r = _coconut_lambda_locals_0['r'] if 'r' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #74 (line in Coconut source)
                    except _coconut.NameError: pass  #74 (line in Coconut source)
                    try: s = _coconut_lambda_locals_0['s'] if 's' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #74 (line in Coconut source)
                    except _coconut.NameError: pass  #74 (line in Coconut source)
                if TYPE_CHECKING:  #74 (line in Coconut source)
                    _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((x, new, w)) for [_coconut_lambda_arg_0_0, new] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [x, w] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0]))  #74 (line in Coconut source)
                else:  #74 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #74 (line in Coconut source)
                    def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)
                        if TYPE_CHECKING:  #74 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut.unmatched  #74 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut.unmatched  #74 (line in Coconut source)
                            _coconut_match_set_name_new = _coconut.unmatched  #74 (line in Coconut source)
                            x = _coconut.unmatched  #74 (line in Coconut source)
                            w = _coconut.unmatched  #74 (line in Coconut source)
                            new = _coconut.unmatched  #74 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #74 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def (((x, w), new))', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_args[0]  #74 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #74 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def (((x, w), new))', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3[0]  #74 (line in Coconut source)
                        _coconut_match_set_name_new = _coconut_match_temp_3[1]  #74 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #74 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def (((x, w), new))', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4[0]  #74 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_4[1]  #74 (line in Coconut source)
                        if _coconut_match_kwargs:  #74 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def (((x, w), new))', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)
                        x = _coconut_match_set_name_x  #74 (line in Coconut source)
                        w = _coconut_match_set_name_w  #74 (line in Coconut source)
                        new = _coconut_match_set_name_new  #74 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #74 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (((x, w), new))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #74 (line in Coconut source)
                        return (x, new, w)  #74 (line in Coconut source)

                return _coconut_lambda_2  #74 (line in Coconut source)
            def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #74 (line in Coconut source)
                if TYPE_CHECKING:  #74 (line in Coconut source)
                    part = r = s = _coconut.typing.cast(_coconut.typing.Any, None)  #77 (line in Coconut source)
                else:  #74 (line in Coconut source)
                    try: part = _coconut_lambda_locals_1['part'] if 'part' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #74 (line in Coconut source)
                    except _coconut.NameError: pass  #74 (line in Coconut source)
                    try: r = _coconut_lambda_locals_1['r'] if 'r' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[1]()  #74 (line in Coconut source)
                    except _coconut.NameError: pass  #74 (line in Coconut source)
                    try: s = _coconut_lambda_locals_1['s'] if 's' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[2]()  #74 (line in Coconut source)
                    except _coconut.NameError: pass  #74 (line in Coconut source)
                if TYPE_CHECKING:  #74 (line in Coconut source)
                    _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(((x, w), new)) for [x, new, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #74 (line in Coconut source)
                else:  #74 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #74 (line in Coconut source)
                    def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)
                        if TYPE_CHECKING:  #74 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut.unmatched  #74 (line in Coconut source)
                            _coconut_match_set_name_new = _coconut.unmatched  #74 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut.unmatched  #74 (line in Coconut source)
                            x = _coconut.unmatched  #74 (line in Coconut source)
                            new = _coconut.unmatched  #74 (line in Coconut source)
                            w = _coconut.unmatched  #74 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #74 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((x, new, w))', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[0]  #74 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 3)):  #74 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((x, new, w))', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #74 (line in Coconut source)
                        _coconut_match_set_name_new = _coconut_match_temp_5[1]  #74 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_5[2]  #74 (line in Coconut source)
                        if _coconut_match_kwargs:  #74 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((x, new, w))', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)
                        x = _coconut_match_set_name_x  #74 (line in Coconut source)
                        new = _coconut_match_set_name_new  #74 (line in Coconut source)
                        w = _coconut_match_set_name_w  #74 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #74 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, new, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #74 (line in Coconut source)
                        return ((x, w), new)  #74 (line in Coconut source)

                return _coconut_lambda_3  #74 (line in Coconut source)
            return RWST(lambda r, s:  #74 (line in Coconut source)
                ((fmap)(((lambda _coconut_lambda_arg_0: ([((x, new, w)) for [_coconut_lambda_arg_0_0, new] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [x, w] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: r,  #80 (line in Coconut source)
                    lambda: s, )))),  #78 (line in Coconut source)
                _focus(  #75 (line in Coconut source)
                    l,  #76 (line in Coconut source)
                    lambda part: (fmap)(((lambda _coconut_lambda_arg_0: ([(((x, w), new)) for [x, new, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: part, lambda: r, lambda: s, )))), runRWST(_coconut_case_m_4, r, part)), s))))  #77 (line in Coconut source)
        _coconut_case_m_5 = _coconut_sentinel  #82 (line in Coconut source)
        if (defines)(_coconut_case_m_5, "__hoist__"):  #82 (line in Coconut source)
            return hoist(_coconut_partial(zoom, l), _coconut_case_m_5)  #82 (line in Coconut source)
        _coconut_case_m_6 = _coconut_sentinel  #83 (line in Coconut source)
        return noInstance("Zoom", _coconut_case_m_6)  #83 (line in Coconut source)


else:  #57 (line in Coconut source)
    @_coconut_tco  #57 (line in Coconut source)
    @_coconut_match_params('0 l, m', {"l": 'Traversal', "m": 'T.Any', "return": 'T.Any'})  #57 (line in Coconut source)
    def zoom(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)
        """
    zoom :: Zoom m n s t => Lens' t s -> m c -> n c
    -- runs an action whose state is one part of a larger state, in the
    --  larger state; through a traversal, it's run on every focus, in
    --  order, and the results are mappended
    """  #57 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #57 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #57 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #57 (line in Coconut source)
        if not _coconut_match_check_0:  #65 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("l" not in _coconut_match_kwargs):  #65 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_match_args[0]  #65 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #65 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, StateOp if TYPE_CHECKING or _coconut_type(StateOp) is _coconut_type else _coconut_checkable(StateOp)):  #65 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, StateOp, 'StateOp', 1)  # type: _coconut_matched_fields  #65 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #65 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_7[0]  #65 (line in Coconut source)
                        if not _coconut_match_kwargs:  #65 (line in Coconut source)
                            _coconut_match_check_0 = True  #65 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #65 (line in Coconut source)
                        _coconut_match_check_0 = None  #65 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, StateOp, 'StateOp', 1, ())  #65 (line in Coconut source)
            if _coconut_match_check_0:  #65 (line in Coconut source)
                l = _coconut_match_set_name_l  #65 (line in Coconut source)
                func = _coconut_match_set_name_func  #65 (line in Coconut source)

                return _coconut_tail_call_of(StateOp)(lambda s: runIdentity(_focus(l, _coconut_base_compose(func, (Identity, 0, False)), s)))  #65 (line in Coconut source)

        if not _coconut_match_check_0:  #66 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #66 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("l" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("l")  #66 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #66 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_match_temp_8  #66 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_9, Polymorphic):  #66 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_9  #66 (line in Coconut source)
                    if not _coconut_match_kwargs:  #66 (line in Coconut source)
                        _coconut_match_check_0 = True  #66 (line in Coconut source)
            if _coconut_match_check_0:  #66 (line in Coconut source)
                l = _coconut_match_set_name_l  #66 (line in Coconut source)
                m = _coconut_match_set_name_m  #66 (line in Coconut source)

                return _coconut_tail_call_of(ByType)(  #66 (line in Coconut source)
                    "zoom", lambda example: zoom(l, (asTypeOf)(m, example)))  #67 (line in Coconut source)

        if not _coconut_match_check_0:  #69 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #69 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("l" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #69 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("l")  #69 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #69 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_match_temp_10  #69 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_11  #69 (line in Coconut source)
                if not _coconut_match_kwargs:  #69 (line in Coconut source)
                    _coconut_match_check_0 = True  #69 (line in Coconut source)
            if _coconut_match_check_0:  #69 (line in Coconut source)
                l = _coconut_match_set_name_l  #69 (line in Coconut source)
                m = _coconut_match_set_name_m  #69 (line in Coconut source)
                if (defines)(m, "__zoom__"):  #69 (line in Coconut source)

                    return _coconut_tail_call_of(method(m, "__zoom__"))(l)  #69 (line in Coconut source)
                else:  #69 (line in Coconut source)
                    _coconut_match_check_0 = False  #69 (line in Coconut source)

        if not _coconut_match_check_0:  #70 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #70 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("l" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #70 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("l")  #70 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #70 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_match_temp_12  #70 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_13, State):  #70 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_13  #70 (line in Coconut source)
                    if not _coconut_match_kwargs:  #70 (line in Coconut source)
                        _coconut_match_check_0 = True  #70 (line in Coconut source)
            if _coconut_match_check_0:  #70 (line in Coconut source)
                l = _coconut_match_set_name_l  #70 (line in Coconut source)
                m = _coconut_match_set_name_m  #70 (line in Coconut source)

                return _coconut_tail_call_of(State)(  #70 (line in Coconut source)
                    lambda s: runIdentity(_focus(l, _coconut_base_compose(_coconut_partial(runState, m), (Identity, 0, False)), s)))  #71 (line in Coconut source)

        if not _coconut_match_check_0:  #73 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #73 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("l" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #73 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("l")  #73 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #73 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_match_temp_14  #73 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_15, StateT):  #73 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_15  #73 (line in Coconut source)
                    if not _coconut_match_kwargs:  #73 (line in Coconut source)
                        _coconut_match_check_0 = True  #73 (line in Coconut source)
            if _coconut_match_check_0:  #73 (line in Coconut source)
                l = _coconut_match_set_name_l  #73 (line in Coconut source)
                m = _coconut_match_set_name_m  #73 (line in Coconut source)

                return _coconut_tail_call_of(StateT)(lambda s: _focus(l, _coconut_partial(runStateT, m), s))  #73 (line in Coconut source)

        if not _coconut_match_check_0:  #74 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #74 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("l" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #74 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("l")  #74 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #74 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_match_temp_16  #74 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_17, RWST):  #74 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_17  #74 (line in Coconut source)
                    if not _coconut_match_kwargs:  #74 (line in Coconut source)
                        _coconut_match_check_0 = True  #74 (line in Coconut source)
            if _coconut_match_check_0:  #74 (line in Coconut source)
                l = _coconut_match_set_name_l  #74 (line in Coconut source)
                m = _coconut_match_set_name_m  #74 (line in Coconut source)

                def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #74 (line in Coconut source)
                    if TYPE_CHECKING:  #74 (line in Coconut source)
                        r = s = _coconut.typing.cast(_coconut.typing.Any, None)  #74 (line in Coconut source)
                    else:  #74 (line in Coconut source)
                        try: r = _coconut_lambda_locals_0['r'] if 'r' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #74 (line in Coconut source)
                        except _coconut.NameError: pass  #74 (line in Coconut source)
                        try: s = _coconut_lambda_locals_0['s'] if 's' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #74 (line in Coconut source)
                        except _coconut.NameError: pass  #74 (line in Coconut source)
                    if TYPE_CHECKING:  #74 (line in Coconut source)
                        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((x, new, w)) for [_coconut_lambda_arg_0_0, new] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [x, w] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0]))  #74 (line in Coconut source)
                    else:  #74 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #74 (line in Coconut source)
                        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)
                            if TYPE_CHECKING:  #74 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut.unmatched  #74 (line in Coconut source)
                                _coconut_match_set_name_w = _coconut.unmatched  #74 (line in Coconut source)
                                _coconut_match_set_name_new = _coconut.unmatched  #74 (line in Coconut source)
                                x = _coconut.unmatched  #74 (line in Coconut source)
                                w = _coconut.unmatched  #74 (line in Coconut source)
                                new = _coconut.unmatched  #74 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
                            if not (_coconut_match_args_len == 1):  #74 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def (((x, w), new))', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_args[0]  #74 (line in Coconut source)
                            if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #74 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def (((x, w), new))', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_temp_3[0]  #74 (line in Coconut source)
                            _coconut_match_set_name_new = _coconut_match_temp_3[1]  #74 (line in Coconut source)
                            if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #74 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def (((x, w), new))', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_4[0]  #74 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_temp_4[1]  #74 (line in Coconut source)
                            if _coconut_match_kwargs:  #74 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def (((x, w), new))', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)
                            x = _coconut_match_set_name_x  #74 (line in Coconut source)
                            w = _coconut_match_set_name_w  #74 (line in Coconut source)
                            new = _coconut_match_set_name_new  #74 (line in Coconut source)
                            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #74 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (((x, w), new))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #74 (line in Coconut source)
                            return (x, new, w)  #74 (line in Coconut source)

                    return _coconut_lambda_2  #74 (line in Coconut source)
                def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #74 (line in Coconut source)
                    if TYPE_CHECKING:  #74 (line in Coconut source)
                        part = r = s = _coconut.typing.cast(_coconut.typing.Any, None)  #77 (line in Coconut source)
                    else:  #74 (line in Coconut source)
                        try: part = _coconut_lambda_locals_1['part'] if 'part' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #74 (line in Coconut source)
                        except _coconut.NameError: pass  #74 (line in Coconut source)
                        try: r = _coconut_lambda_locals_1['r'] if 'r' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[1]()  #74 (line in Coconut source)
                        except _coconut.NameError: pass  #74 (line in Coconut source)
                        try: s = _coconut_lambda_locals_1['s'] if 's' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[2]()  #74 (line in Coconut source)
                        except _coconut.NameError: pass  #74 (line in Coconut source)
                    if TYPE_CHECKING:  #74 (line in Coconut source)
                        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(((x, w), new)) for [x, new, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #74 (line in Coconut source)
                    else:  #74 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #74 (line in Coconut source)
                        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)
                            if TYPE_CHECKING:  #74 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut.unmatched  #74 (line in Coconut source)
                                _coconut_match_set_name_new = _coconut.unmatched  #74 (line in Coconut source)
                                _coconut_match_set_name_w = _coconut.unmatched  #74 (line in Coconut source)
                                x = _coconut.unmatched  #74 (line in Coconut source)
                                new = _coconut.unmatched  #74 (line in Coconut source)
                                w = _coconut.unmatched  #74 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
                            if not (_coconut_match_args_len == 1):  #74 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((x, new, w))', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_args[0]  #74 (line in Coconut source)
                            if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 3)):  #74 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((x, new, w))', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #74 (line in Coconut source)
                            _coconut_match_set_name_new = _coconut_match_temp_5[1]  #74 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_temp_5[2]  #74 (line in Coconut source)
                            if _coconut_match_kwargs:  #74 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((x, new, w))', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)
                            x = _coconut_match_set_name_x  #74 (line in Coconut source)
                            new = _coconut_match_set_name_new  #74 (line in Coconut source)
                            w = _coconut_match_set_name_w  #74 (line in Coconut source)
                            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #74 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, new, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #74 (line in Coconut source)
                            return ((x, w), new)  #74 (line in Coconut source)

                    return _coconut_lambda_3  #74 (line in Coconut source)
                return _coconut_tail_call_of(RWST)(lambda r, s:  #74 (line in Coconut source)
                    ((fmap)(((lambda _coconut_lambda_arg_0: ([((x, new, w)) for [_coconut_lambda_arg_0_0, new] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [x, w] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: r,  #80 (line in Coconut source)
                        lambda: s, )))),  #78 (line in Coconut source)
                    _focus(  #75 (line in Coconut source)
                        l,  #76 (line in Coconut source)
                        lambda part: (fmap)(((lambda _coconut_lambda_arg_0: ([(((x, w), new)) for [x, new, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: part, lambda: r, lambda: s, )))), runRWST(m, r, part)), s))))  #77 (line in Coconut source)

        if not _coconut_match_check_0:  #82 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #82 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("l" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #82 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("l")  #82 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #82 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_match_temp_18  #82 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_19  #82 (line in Coconut source)
                if not _coconut_match_kwargs:  #82 (line in Coconut source)
                    _coconut_match_check_0 = True  #82 (line in Coconut source)
            if _coconut_match_check_0:  #82 (line in Coconut source)
                l = _coconut_match_set_name_l  #82 (line in Coconut source)
                m = _coconut_match_set_name_m  #82 (line in Coconut source)
                if (defines)(m, "__hoist__"):  #82 (line in Coconut source)

                    return _coconut_tail_call_of(hoist)(_coconut_partial(zoom, l), m)  #82 (line in Coconut source)
                else:  #82 (line in Coconut source)
                    _coconut_match_check_0 = False  #82 (line in Coconut source)

        if not _coconut_match_check_0:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #83 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #83 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_20  #83 (line in Coconut source)
                if not _coconut_match_kwargs:  #83 (line in Coconut source)
                    _coconut_match_check_0 = True  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)
                m = _coconut_match_set_name_m  #83 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Zoom", m)  #83 (line in Coconut source)



        if not _coconut_match_check_0:  #57 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def zoom', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #57 (line in Coconut source)




@_coconut_tco  #86 (line in Coconut source)
def magnify(l: Getter, m: T.Any) -> T.Any:  #86 (line in Coconut source)
    """
    magnify :: Magnify m n b a => Getter a b -> m c -> n c
    -- runs an action whose environment is one part of a larger one, in the
    --  larger one
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(local)(_coconut_partial(view, l), m)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(magnify)  #86 (line in Coconut source)


__all__ = ["zoom", "magnify"]  #95 (line in Coconut source)
