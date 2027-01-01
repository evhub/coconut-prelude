#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc01884c2

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/Machine/MooreT.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Machine.MooreT: Moore machines with effects.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.classes import bind  #7 (line in Coconut source)
from prelude.base.classes import fmap  #7 (line in Coconut source)
from prelude.base.classes import liftA2  #7 (line in Coconut source)
from prelude.base.classes import mappend  #7 (line in Coconut source)
from prelude.base.classes import mempty  #7 (line in Coconut source)
from prelude.base.classes import pure  #7 (line in Coconut source)
from prelude.Data.Machine.Is import Is  #8 (line in Coconut source)
from prelude.Data.Machine.Is import Refl  #8 (line in Coconut source)
from prelude.Data.Machine.MealyT import MealyT  #9 (line in Coconut source)
from prelude.Data.Machine.Moore import Moore  #10 (line in Coconut source)
from prelude.Data.Machine.Type import Await  #11 (line in Coconut source)
from prelude.Data.Machine.Type import MachineT  #11 (line in Coconut source)
from prelude.Data.Machine.Type import Yield  #11 (line in Coconut source)
from prelude.Data.Machine.Type import acting  #11 (line in Coconut source)
from prelude.Data.Machine.Type import stopped  #11 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #14 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #14 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #21 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #25 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    class _coconut_data_fields_MooreT(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #14 (line in Coconut source)
        __match_args__ = ('runMooreT',)  #14 (line in Coconut source)
        def __new__(cls, runMooreT: 'T.Any') -> 'MooreT[_coconut.typing.Any, _coconut.typing.Any]':  #14 (line in Coconut source)
            raise _coconut.NotImplementedError()  #14 (line in Coconut source)
        @_coconut.property  #14 (line in Coconut source)
        def runMooreT(self) -> 'T.Any':  #14 (line in Coconut source)
            raise _coconut.NotImplementedError()  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    class _coconut_data_fields_MooreT(_coconut.NamedTuple("MooreT", [("runMooreT", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #14 (line in Coconut source)
        __slots__ = ()  #14 (line in Coconut source)
class MooreT(_coconut_data_fields_MooreT[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #14 (line in Coconut source)
    """
    newtype MooreT m a b = MooreT {runMooreT :: m (b, a -> MooreT m a b)}
    -- an Applicative and a Profunctor
    """  #18 (line in Coconut source)

    __slots__ = ()  #14 (line in Coconut source)
    _coconut_is_data = True  #14 (line in Coconut source)
    __match_args__ = ('runMooreT',)  #14 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #14 (line in Coconut source)
    def __eq__(self, other):  #14 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #14 (line in Coconut source)
    def __hash__(self):  #14 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #14 (line in Coconut source)
    if not TYPE_CHECKING:  #14 (line in Coconut source)
        runMooreT: T.Any  #14 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #14 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #14 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #14 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #14 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #14 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runMooreT,) = _coconut.data_field_getters(1)  #14 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #14 (line in Coconut source)

    @staticmethod  #20 (line in Coconut source)
    def __pure__(x: _coconut_typevar_C_0) -> MooreT[T.Any, _coconut_typevar_C_0]:  #21 (line in Coconut source)
        return MooreT(  #21 (line in Coconut source)
            pure((x, lambda _: MooreT.__pure__(x))))  #22 (line in Coconut source)


    @_coconut_tco  #25 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_C_1]) -> MooreT[_coconut_typevar_A_0, _coconut_typevar_C_1]:  #25 (line in Coconut source)
        return _coconut_tail_call_of(self.__dimap__)(ident, func)  #25 (line in Coconut source)


    @_coconut_tco  #27 (line in Coconut source)
    def __ap__(self, other: MooreT[_coconut_typevar_A_0, T.Any]) -> MooreT[_coconut_typevar_A_0, T.Any]:  #27 (line in Coconut source)
        return _coconut_tail_call_of(self._with)(  #27 (line in Coconut source)
            (lambda f, x: f(x)), other)  #28 (line in Coconut source)


    def _with(  #31 (line in Coconut source)
        self,  #32 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #33 (line in Coconut source)
        other: MooreT[_coconut_typevar_A_0, T.Any]) -> MooreT[_coconut_typevar_A_0, T.Any]:  #34 (line in Coconut source)
        if TYPE_CHECKING:  #31 (line in Coconut source)
            _coconut_lambda_0 = (  #38 (line in Coconut source)
                    lambda _coconut_lambda_arg_0, _coconut_lambda_arg_1: ([((  #37 (line in Coconut source)
                        func(x, y), lambda z: step(z)._with(func, other_step(z)))) for  #38 (line in Coconut source)
                    [x, step] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [y, other_step] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #37 (line in Coconut source)
        else:  #31 (line in Coconut source)
            @_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1')  #31 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #31 (line in Coconut source)
                if TYPE_CHECKING:  #31 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #31 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut.unmatched  #31 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #31 (line in Coconut source)
                    _coconut_match_set_name_other_step = _coconut.unmatched  #31 (line in Coconut source)
                    x = _coconut.unmatched  #31 (line in Coconut source)
                    step = _coconut.unmatched  #31 (line in Coconut source)
                    y = _coconut.unmatched  #31 (line in Coconut source)
                    other_step = _coconut.unmatched  #31 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #31 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #31 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #31 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #31 (line in Coconut source)
                if not (_coconut_match_args_len == 2):  #31 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, step), (y, other_step))', _coconut_match_args, _coconut_match_kwargs)  #31 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #31 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #31 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #31 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, step), (y, other_step))', _coconut_match_args, _coconut_match_kwargs)  #31 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #31 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, step), (y, other_step))', _coconut_match_args, _coconut_match_kwargs)  #31 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[0]  #31 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_temp_0[1]  #31 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_1[0]  #31 (line in Coconut source)
                _coconut_match_set_name_other_step = _coconut_match_temp_1[1]  #31 (line in Coconut source)
                if _coconut_match_kwargs:  #31 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, step), (y, other_step))', _coconut_match_args, _coconut_match_kwargs)  #31 (line in Coconut source)
                x = _coconut_match_set_name_x  #31 (line in Coconut source)
                step = _coconut_match_set_name_step  #31 (line in Coconut source)
                y = _coconut_match_set_name_y  #31 (line in Coconut source)
                other_step = _coconut_match_set_name_other_step  #31 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #31 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, step), (y, other_step))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #31 (line in Coconut source)
                return (func(x, y), lambda z: step(z)._with(func, other_step(z)))  #38 (line in Coconut source)

        return MooreT(liftA2((  #35 (line in Coconut source)
                ((lambda _coconut_lambda_arg_0, _coconut_lambda_arg_1: ([((  #37 (line in Coconut source)
                    func(x, y), lambda z: step(z)._with(func, other_step(z)))) for  #38 (line in Coconut source)
                [x, step] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [y, other_step] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #37 (line in Coconut source)
            self.runMooreT, other.runMooreT))  #41 (line in Coconut source)


    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> MooreT[T.Any, T.Any]:  #44 (line in Coconut source)
        if TYPE_CHECKING:  #45 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((g(x), lambda y: step(f(y)).__dimap__(f, g))) for [x, step] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #47 (line in Coconut source)
        else:  #45 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #45 (line in Coconut source)
            def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #45 (line in Coconut source)
                if TYPE_CHECKING:  #45 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #45 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut.unmatched  #45 (line in Coconut source)
                    x = _coconut.unmatched  #47 (line in Coconut source)
                    step = _coconut.unmatched  #47 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #45 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #45 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #45 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #45 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #45 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, step))', _coconut_match_args, _coconut_match_kwargs)  #45 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #45 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #45 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, step))', _coconut_match_args, _coconut_match_kwargs)  #45 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2[0]  #45 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_temp_2[1]  #45 (line in Coconut source)
                if _coconut_match_kwargs:  #45 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, step))', _coconut_match_args, _coconut_match_kwargs)  #45 (line in Coconut source)
                x = _coconut_match_set_name_x  #45 (line in Coconut source)
                step = _coconut_match_set_name_step  #45 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #45 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, step))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #45 (line in Coconut source)
                return (g(x), lambda y: step(f(y)).__dimap__(f, g))  #47 (line in Coconut source)

        return MooreT(  #45 (line in Coconut source)
            fmap(  #46 (line in Coconut source)
                (((lambda _coconut_lambda_arg_0: ([((g(x), lambda y: step(f(y)).__dimap__(f, g))) for [x, step] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)),  #47 (line in Coconut source)
                self.runMooreT))  #48 (line in Coconut source)


    @_coconut_tco  #52 (line in Coconut source)
    def __mappend__(self, other: MooreT[T.Any, T.Any]) -> MooreT[_coconut_typevar_A_0, _coconut_typevar_B_0]:  #52 (line in Coconut source)
        return _coconut_tail_call_of(self._with)(  #52 (line in Coconut source)
            mappend, other)  #53 (line in Coconut source)


    @staticmethod  #56 (line in Coconut source)
    @_coconut_tco  #57 (line in Coconut source)
    def __mempty__() -> MooreT[T.Any, T.Any]:  #57 (line in Coconut source)
        return _coconut_tail_call_of(MooreT.__pure__)(mempty)  #57 (line in Coconut source)


    @_coconut_tco  #59 (line in Coconut source)
    def __autoT__(self) -> MachineT[Is[_coconut_typevar_A_0], _coconut_typevar_B_0]:  #59 (line in Coconut source)
        if TYPE_CHECKING:  #60 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(Yield(  #63 (line in Coconut source)
                        x, Await(lambda y: step(y).__autoT__(), Refl, stopped))) for  #64 (line in Coconut source)
                    [x, step] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #63 (line in Coconut source)
        else:  #60 (line in Coconut source)
            @_coconut_tco  #60 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #60 (line in Coconut source)
            def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)
                if TYPE_CHECKING:  #60 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #60 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut.unmatched  #60 (line in Coconut source)
                    x = _coconut.unmatched  #60 (line in Coconut source)
                    step = _coconut.unmatched  #60 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #60 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #60 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #60 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #60 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, step))', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #60 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #60 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, step))', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3[0]  #60 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_temp_3[1]  #60 (line in Coconut source)
                if _coconut_match_kwargs:  #60 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, step))', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)
                x = _coconut_match_set_name_x  #60 (line in Coconut source)
                step = _coconut_match_set_name_step  #60 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #60 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, step))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #60 (line in Coconut source)
                return _coconut_tail_call_of(Yield)(  #63 (line in Coconut source)
                            x, Await(lambda y: step(y).__autoT__(), Refl, stopped))  #64 (line in Coconut source)

        return _coconut_tail_call_of(acting)(  #60 (line in Coconut source)
            self.runMooreT, (  #61 (line in Coconut source)
                ((lambda _coconut_lambda_arg_0: ([(Yield(  #63 (line in Coconut source)
                    x, Await(lambda y: step(y).__autoT__(), Refl, stopped))) for  #64 (line in Coconut source)
                [x, step] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)))  #63 (line in Coconut source)


    def __repr__(self) -> str:  #69 (line in Coconut source)
        return "<MooreT>"  #69 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runMooreT',))  #69 (line in Coconut source)

def unfoldMooreT(func: _coconut.typing.Callable[[T.Any], T.Any], state: T.Any) -> MooreT[T.Any, T.Any]:  #72 (line in Coconut source)
    """
    unfoldMooreT :: Functor m => (s -> m (b, a -> s)) -> s -> MooreT m a b
    """  #75 (line in Coconut source)
    if TYPE_CHECKING:  #76 (line in Coconut source)
        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([((x, _coconut_base_compose(step, (_coconut_partial(unfoldMooreT, func), 0, False)))) for [x, step] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #76 (line in Coconut source)
    else:  #76 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #76 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #76 (line in Coconut source)
            if TYPE_CHECKING:  #76 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #76 (line in Coconut source)
                _coconut_match_set_name_step = _coconut.unmatched  #76 (line in Coconut source)
                x = _coconut.unmatched  #76 (line in Coconut source)
                step = _coconut.unmatched  #76 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #76 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #76 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #76 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, step))', _coconut_match_args, _coconut_match_kwargs)  #76 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_args[0]  #76 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #76 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, step))', _coconut_match_args, _coconut_match_kwargs)  #76 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_4[0]  #76 (line in Coconut source)
            _coconut_match_set_name_step = _coconut_match_temp_4[1]  #76 (line in Coconut source)
            if _coconut_match_kwargs:  #76 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, step))', _coconut_match_args, _coconut_match_kwargs)  #76 (line in Coconut source)
            x = _coconut_match_set_name_x  #76 (line in Coconut source)
            step = _coconut_match_set_name_step  #76 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #76 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, step))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #76 (line in Coconut source)
            return (x, _coconut_base_compose(step, (_coconut_partial(unfoldMooreT, func), 0, False)))  #76 (line in Coconut source)

    return MooreT(fmap((((lambda _coconut_lambda_arg_0: ([((x, _coconut_base_compose(step, (_coconut_partial(unfoldMooreT, func), 0, False)))) for [x, step] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)), func(state)))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldMooreT)  #72 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #79 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #79 (line in Coconut source)

def upgrade(m: Moore[_coconut_typevar_A_1, _coconut_typevar_B_1]) -> MooreT[_coconut_typevar_A_1, _coconut_typevar_B_1]:  #79 (line in Coconut source)
    """
    upgrade :: Applicative m => Moore a b -> MooreT m a b
    """  #82 (line in Coconut source)
    return MooreT(pure((m.value, _coconut_base_compose(m.step, (upgrade, 0, False)))))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upgrade)  #79 (line in Coconut source)


def firstM(func: _coconut.typing.Callable[[T.Any], T.Any], m: MooreT[T.Any, T.Any]) -> MooreT[T.Any, T.Any]:  #86 (line in Coconut source)
    """
    firstM :: (Functor m, Monad m) => (a' -> m a) -> MooreT m a b -> MooreT m a' b
    -- does an action to each input
    """  #90 (line in Coconut source)
    def _coconut_where_after_0(step: T.Any) -> T.Any:  #91 (line in Coconut source)
        return lambda y: MooreT(  #92 (line in Coconut source)
            (bind)(func(y), (lambda z: firstM(func, step(z)).runMooreT)))  #93 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_after_0, None, lambda: {"T": lambda: T})  #92 (line in Coconut source)


    if TYPE_CHECKING:  #91 (line in Coconut source)
        _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([((x, _coconut_where_after_0(step))) for [x, step] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #91 (line in Coconut source)
    else:  #91 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #91 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #91 (line in Coconut source)
            if TYPE_CHECKING:  #91 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #91 (line in Coconut source)
                _coconut_match_set_name_step = _coconut.unmatched  #91 (line in Coconut source)
                x = _coconut.unmatched  #91 (line in Coconut source)
                step = _coconut.unmatched  #91 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #91 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #91 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #91 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, step))', _coconut_match_args, _coconut_match_kwargs)  #91 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_args[0]  #91 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #91 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, step))', _coconut_match_args, _coconut_match_kwargs)  #91 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #91 (line in Coconut source)
            _coconut_match_set_name_step = _coconut_match_temp_5[1]  #91 (line in Coconut source)
            if _coconut_match_kwargs:  #91 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, step))', _coconut_match_args, _coconut_match_kwargs)  #91 (line in Coconut source)
            x = _coconut_match_set_name_x  #91 (line in Coconut source)
            step = _coconut_match_set_name_step  #91 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #91 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, step))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #91 (line in Coconut source)
            return (x, _coconut_where_after_0(step))  #91 (line in Coconut source)

    return MooreT(fmap((((lambda _coconut_lambda_arg_0: ([((x, _coconut_where_after_0(step))) for [x, step] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)), m.runMooreT))  #91 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(firstM)  #86 (line in Coconut source)


def secondM(func: _coconut.typing.Callable[[T.Any], T.Any], m: MooreT[T.Any, T.Any]) -> MooreT[T.Any, T.Any]:  #97 (line in Coconut source)
    """
    secondM :: Monad m => (b -> m b') -> MooreT m a b -> MooreT m a b'
    -- does an action to each value
    """  #101 (line in Coconut source)
    @_coconut_tco  #102 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #102 (line in Coconut source)
    def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #102 (line in Coconut source)
        if TYPE_CHECKING:  #102 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #102 (line in Coconut source)
            _coconut_match_set_name_step = _coconut.unmatched  #102 (line in Coconut source)
            x = _coconut.unmatched  #104 (line in Coconut source)
            step = _coconut.unmatched  #104 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #102 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #102 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, step))', _coconut_match_args, _coconut_match_kwargs)  #102 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_args[0]  #102 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2)):  #102 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, step))', _coconut_match_args, _coconut_match_kwargs)  #102 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_6[0]  #102 (line in Coconut source)
        _coconut_match_set_name_step = _coconut_match_temp_6[1]  #102 (line in Coconut source)
        if _coconut_match_kwargs:  #102 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, step))', _coconut_match_args, _coconut_match_kwargs)  #102 (line in Coconut source)
        x = _coconut_match_set_name_x  #102 (line in Coconut source)
        step = _coconut_match_set_name_step  #102 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #102 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, step))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #102 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(lambda y: (y, _coconut_base_compose(step, (_coconut_partial(secondM, func), 0, False))), func(x))  #104 (line in Coconut source)

    return MooreT(  #102 (line in Coconut source)
        (bind)(  #104 (line in Coconut source)
        m.runMooreT, (_coconut_lambda_5)))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(secondM)  #97 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #108 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #108 (line in Coconut source)

def hoist(nat: _coconut.typing.Callable[[T.Any], T.Any], m: MooreT[_coconut_typevar_A_2, _coconut_typevar_B_2]) -> MooreT[_coconut_typevar_A_2, _coconut_typevar_B_2]:  #108 (line in Coconut source)
    """
    hoist :: Functor n => (forall x. m x -> n x) -> MooreT m a b -> MooreT n a b
    """  #111 (line in Coconut source)
    if TYPE_CHECKING:  #112 (line in Coconut source)
        _coconut_lambda_6 = (lambda _coconut_lambda_arg_0: ([((x, _coconut_base_compose(step, (_coconut_partial(hoist, nat), 0, False)))) for [x, step] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #112 (line in Coconut source)
    else:  #112 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #112 (line in Coconut source)
        def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #112 (line in Coconut source)
            if TYPE_CHECKING:  #112 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #112 (line in Coconut source)
                _coconut_match_set_name_step = _coconut.unmatched  #112 (line in Coconut source)
                x = _coconut.unmatched  #112 (line in Coconut source)
                step = _coconut.unmatched  #112 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #112 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #112 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #112 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, step))', _coconut_match_args, _coconut_match_kwargs)  #112 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_args[0]  #112 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2)):  #112 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, step))', _coconut_match_args, _coconut_match_kwargs)  #112 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_7[0]  #112 (line in Coconut source)
            _coconut_match_set_name_step = _coconut_match_temp_7[1]  #112 (line in Coconut source)
            if _coconut_match_kwargs:  #112 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, step))', _coconut_match_args, _coconut_match_kwargs)  #112 (line in Coconut source)
            x = _coconut_match_set_name_x  #112 (line in Coconut source)
            step = _coconut_match_set_name_step  #112 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #112 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, step))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #112 (line in Coconut source)
            return (x, _coconut_base_compose(step, (_coconut_partial(hoist, nat), 0, False)))  #112 (line in Coconut source)

    return MooreT(fmap((((lambda _coconut_lambda_arg_0: ([((x, _coconut_base_compose(step, (_coconut_partial(hoist, nat), 0, False)))) for [x, step] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6)), nat(m.runMooreT)))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoist)  #108 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #115 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #115 (line in Coconut source)

@_coconut_tco  #120 (line in Coconut source)
def couple(x: MooreT[_coconut_typevar_A_3, _coconut_typevar_B_3], y: MealyT[_coconut_typevar_B_3, _coconut_typevar_A_3]) -> T.Any:  #115 (line in Coconut source)
    """
    couple :: Monad m => MooreT m a b -> MealyT m b a -> m c
    -- two machines that give their outputs to each other, for as long as their
    --  effects let them
    """  #120 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #121 (line in Coconut source)
    def _coconut_lambda_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #121 (line in Coconut source)
        if TYPE_CHECKING:  #121 (line in Coconut source)
            _coconut_match_set_name_b = _coconut.unmatched  #121 (line in Coconut source)
            _coconut_match_set_name_step = _coconut.unmatched  #121 (line in Coconut source)
            b = _coconut.unmatched  #122 (line in Coconut source)
            step = _coconut.unmatched  #122 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #121 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #121 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #121 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((b, step))', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)
        _coconut_match_temp_8 = _coconut_match_args[0]  #121 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2)):  #121 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((b, step))', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)
        _coconut_match_set_name_b = _coconut_match_temp_8[0]  #121 (line in Coconut source)
        _coconut_match_set_name_step = _coconut_match_temp_8[1]  #121 (line in Coconut source)
        if _coconut_match_kwargs:  #121 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((b, step))', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)
        b = _coconut_match_set_name_b  #121 (line in Coconut source)
        step = _coconut_match_set_name_step  #121 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #121 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((b, step))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #121 (line in Coconut source)
        @_coconut_tco  #121 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #121 (line in Coconut source)
        def _coconut_lambda_8(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #121 (line in Coconut source)
            if TYPE_CHECKING:  #121 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #121 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #121 (line in Coconut source)
                a = _coconut.unmatched  #123 (line in Coconut source)
                rest = _coconut.unmatched  #123 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #123 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #121 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #121 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, rest))', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_args[0]  #121 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2)):  #121 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, rest))', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_9[0]  #121 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_9[1]  #121 (line in Coconut source)
            if _coconut_match_kwargs:  #121 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, rest))', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)
            a = _coconut_match_set_name_a  #121 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #121 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #121 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #121 (line in Coconut source)
            return _coconut_tail_call_of(couple)(step(a), rest)  #123 (line in Coconut source)

        return _coconut_tail_call_of((bind))(y.runMealyT(b), (_coconut_lambda_8))  #122 (line in Coconut source)

    return _coconut_tail_call_of((bind))(x.runMooreT, (_coconut_lambda_7))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(couple)  #115 (line in Coconut source)


__all__ = [  #128 (line in Coconut source)
    "MooreT",  #129 (line in Coconut source)
    "unfoldMooreT",  #130 (line in Coconut source)
    "upgrade",  #131 (line in Coconut source)
    "firstM",  #132 (line in Coconut source)
    "secondM",  #133 (line in Coconut source)
    "hoist",  #134 (line in Coconut source)
    "couple"]  #135 (line in Coconut source)
