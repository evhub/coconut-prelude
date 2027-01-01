#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfbe32d7e

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Machine/MealyT.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Machine.MealyT: Mealy machines with effects.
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
from prelude.Data.Machine.Mealy import Mealy  #9 (line in Coconut source)
from prelude.Data.Machine.Type import Await  #10 (line in Coconut source)
from prelude.Data.Machine.Type import Later  #10 (line in Coconut source)
from prelude.Data.Machine.Type import MachineT  #10 (line in Coconut source)
from prelude.Data.Machine.Type import Yield  #10 (line in Coconut source)
from prelude.Data.Machine.Type import acting  #10 (line in Coconut source)
from prelude.Data.Machine.Type import stopped  #10 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #13 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #13 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #20 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #24 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #49 (line in Coconut source)
if TYPE_CHECKING:  #13 (line in Coconut source)
    class _coconut_data_fields_MealyT(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #13 (line in Coconut source)
        __match_args__ = ('runMealyT',)  #13 (line in Coconut source)
        def __new__(cls, runMealyT: '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]') -> 'MealyT[_coconut_typevar_A_0, _coconut.typing.Any]':  #13 (line in Coconut source)
            raise _coconut.NotImplementedError()  #13 (line in Coconut source)
        @_coconut.property  #13 (line in Coconut source)
        def runMealyT(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]':  #13 (line in Coconut source)
            raise _coconut.NotImplementedError()  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    class _coconut_data_fields_MealyT(_coconut.NamedTuple("MealyT", [("runMealyT", '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #13 (line in Coconut source)
        __slots__ = ()  #13 (line in Coconut source)
class MealyT(_coconut_data_fields_MealyT[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #13 (line in Coconut source)
    """
    newtype MealyT m a b = MealyT {runMealyT :: a -> m (b, MealyT m a b)}
    -- an Applicative, a Profunctor, and an Arrow
    """  #17 (line in Coconut source)

    __slots__ = ()  #13 (line in Coconut source)
    _coconut_is_data = True  #13 (line in Coconut source)
    __match_args__ = ('runMealyT',)  #13 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #13 (line in Coconut source)
    def __eq__(self, other):  #13 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #13 (line in Coconut source)
    def __hash__(self):  #13 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        runMealyT: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]  #13 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #13 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #13 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #13 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #13 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #13 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runMealyT,) = _coconut.data_field_getters(1)  #13 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #13 (line in Coconut source)

    @staticmethod  #19 (line in Coconut source)
    def __pure__(x: _coconut_typevar_C_0) -> MealyT[T.Any, _coconut_typevar_C_0]:  #20 (line in Coconut source)
        return MealyT(  #20 (line in Coconut source)
            lambda _: pure((x, MealyT.__pure__(x))))  #21 (line in Coconut source)


    @_coconut_tco  #24 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_C_1]) -> MealyT[_coconut_typevar_A_0, _coconut_typevar_C_1]:  #24 (line in Coconut source)
        return _coconut_tail_call_of(self.__dimap__)(ident, func)  #24 (line in Coconut source)


    @_coconut_tco  #26 (line in Coconut source)
    def __ap__(self, other: MealyT[_coconut_typevar_A_0, T.Any]) -> MealyT[_coconut_typevar_A_0, T.Any]:  #26 (line in Coconut source)
        return _coconut_tail_call_of(self._with)(  #26 (line in Coconut source)
            (lambda f, x: f(x)), other)  #27 (line in Coconut source)


    def _with(  #30 (line in Coconut source)
        self,  #31 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #32 (line in Coconut source)
        other: MealyT[_coconut_typevar_A_0, T.Any]) -> MealyT[_coconut_typevar_A_0, T.Any]:  #33 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #30 (line in Coconut source)
            if TYPE_CHECKING:  #30 (line in Coconut source)
                x = _coconut.typing.cast(_coconut.typing.Any, None)  #30 (line in Coconut source)
            else:  #30 (line in Coconut source)
                try: x = _coconut_lambda_locals_0['x'] if 'x' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #30 (line in Coconut source)
                except _coconut.NameError: pass  #30 (line in Coconut source)
            if TYPE_CHECKING:  #30 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0, _coconut_lambda_arg_1: ([((func(y, z), rest._with(func, other_rest))) for [y, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [z, other_rest] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #35 (line in Coconut source)
            else:  #30 (line in Coconut source)
                @_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1')  #30 (line in Coconut source)
                def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #30 (line in Coconut source)
                    if TYPE_CHECKING:  #30 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut.unmatched  #30 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut.unmatched  #30 (line in Coconut source)
                        _coconut_match_set_name_z = _coconut.unmatched  #30 (line in Coconut source)
                        _coconut_match_set_name_other_rest = _coconut.unmatched  #30 (line in Coconut source)
                        y = _coconut.unmatched  #35 (line in Coconut source)
                        rest = _coconut.unmatched  #35 (line in Coconut source)
                        z = _coconut.unmatched  #35 (line in Coconut source)
                        other_rest = _coconut.unmatched  #35 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #30 (line in Coconut source)
                    if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #30 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #30 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #30 (line in Coconut source)
                    if not (_coconut_match_args_len == 2):  #30 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((y, rest), (z, other_rest))', _coconut_match_args, _coconut_match_kwargs)  #30 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #30 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #30 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #30 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((y, rest), (z, other_rest))', _coconut_match_args, _coconut_match_kwargs)  #30 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #30 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((y, rest), (z, other_rest))', _coconut_match_args, _coconut_match_kwargs)  #30 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_0[0]  #30 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_0[1]  #30 (line in Coconut source)
                    _coconut_match_set_name_z = _coconut_match_temp_1[0]  #30 (line in Coconut source)
                    _coconut_match_set_name_other_rest = _coconut_match_temp_1[1]  #30 (line in Coconut source)
                    if _coconut_match_kwargs:  #30 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((y, rest), (z, other_rest))', _coconut_match_args, _coconut_match_kwargs)  #30 (line in Coconut source)
                    y = _coconut_match_set_name_y  #30 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #30 (line in Coconut source)
                    z = _coconut_match_set_name_z  #30 (line in Coconut source)
                    other_rest = _coconut_match_set_name_other_rest  #30 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #30 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((y, rest), (z, other_rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #30 (line in Coconut source)
                    return (func(y, z), rest._with(func, other_rest))  #35 (line in Coconut source)

            return _coconut_lambda_0  #30 (line in Coconut source)
        return MealyT(lambda x: liftA2(  #34 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0, _coconut_lambda_arg_1: ([((func(y, z), rest._with(func, other_rest))) for [y, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [z, other_rest] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: x, ))))),  #35 (line in Coconut source)
            self.runMealyT(x), other.runMealyT(x)))  #36 (line in Coconut source)


    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> MealyT[T.Any, T.Any]:  #39 (line in Coconut source)
        def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #40 (line in Coconut source)
            if TYPE_CHECKING:  #40 (line in Coconut source)
                x = _coconut.typing.cast(_coconut.typing.Any, None)  #40 (line in Coconut source)
            else:  #40 (line in Coconut source)
                try: x = _coconut_lambda_locals_1['x'] if 'x' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #40 (line in Coconut source)
                except _coconut.NameError: pass  #40 (line in Coconut source)
            if TYPE_CHECKING:  #40 (line in Coconut source)
                _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((g(y), rest.__dimap__(f, g))) for [y, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #42 (line in Coconut source)
            else:  #40 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #40 (line in Coconut source)
                def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #40 (line in Coconut source)
                    if TYPE_CHECKING:  #40 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut.unmatched  #40 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut.unmatched  #40 (line in Coconut source)
                        y = _coconut.unmatched  #42 (line in Coconut source)
                        rest = _coconut.unmatched  #42 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #40 (line in Coconut source)
                    if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #40 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #40 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #40 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #40 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((y, rest))', _coconut_match_args, _coconut_match_kwargs)  #40 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #40 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #40 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((y, rest))', _coconut_match_args, _coconut_match_kwargs)  #40 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_2[0]  #40 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_2[1]  #40 (line in Coconut source)
                    if _coconut_match_kwargs:  #40 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((y, rest))', _coconut_match_args, _coconut_match_kwargs)  #40 (line in Coconut source)
                    y = _coconut_match_set_name_y  #40 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #40 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #40 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((y, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #40 (line in Coconut source)
                    return (g(y), rest.__dimap__(f, g))  #42 (line in Coconut source)

            return _coconut_lambda_1  #40 (line in Coconut source)
        return MealyT(  #40 (line in Coconut source)
            lambda x: fmap(  #41 (line in Coconut source)
                (((lambda _coconut_lambda_arg_0: ([((g(y), rest.__dimap__(f, g))) for [y, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: x, ))))), self.runMealyT(f(x))))  #42 (line in Coconut source)


    @staticmethod  #46 (line in Coconut source)
    @_coconut_tco  #47 (line in Coconut source)
    def __arr__(func: _coconut.typing.Callable[[T.Any], T.Any]) -> MealyT[T.Any, T.Any]:  #47 (line in Coconut source)
        return _coconut_tail_call_of(arrM)(_coconut_base_compose(func, (pure, 0, False)))  #47 (line in Coconut source)


    def __andThen__(self,  #49 (line in Coconut source)
            other:  #55 (line in Coconut source)
        MealyT[_coconut_typevar_B_0, _coconut_typevar_C_2]) -> MealyT[_coconut_typevar_A_0, _coconut_typevar_C_2]:  #52 (line in Coconut source)
        def _coconut_lambda_builder_2(_coconut_lambda_locals_2, _coconut_lambda_refs_2):  #49 (line in Coconut source)
            if TYPE_CHECKING:  #49 (line in Coconut source)
                x = _coconut.typing.cast(_coconut.typing.Any, None)  #52 (line in Coconut source)
            else:  #49 (line in Coconut source)
                try: x = _coconut_lambda_locals_2['x'] if 'x' in _coconut_lambda_locals_2 else _coconut_lambda_refs_2()[0]()  #49 (line in Coconut source)
                except _coconut.NameError: pass  #49 (line in Coconut source)
            @_coconut_tco  #49 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #49 (line in Coconut source)
            def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)
                if TYPE_CHECKING:  #49 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #49 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #49 (line in Coconut source)
                    y = _coconut.unmatched  #49 (line in Coconut source)
                    rest = _coconut.unmatched  #49 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #49 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #49 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #49 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #49 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #49 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((y, rest))', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #49 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #49 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((y, rest))', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_3[0]  #49 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_3[1]  #49 (line in Coconut source)
                if _coconut_match_kwargs:  #49 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((y, rest))', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)
                y = _coconut_match_set_name_y  #49 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #49 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #49 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((y, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #49 (line in Coconut source)
                def _coconut_lambda_builder_3(_coconut_lambda_locals_3, _coconut_lambda_refs_3):  #49 (line in Coconut source)
                    if TYPE_CHECKING:  #49 (line in Coconut source)
                        x = _coconut.typing.cast(_coconut.typing.Any, None)  #52 (line in Coconut source)
                    else:  #49 (line in Coconut source)
                        try: x = _coconut_lambda_locals_3['x'] if 'x' in _coconut_lambda_locals_3 else _coconut_lambda_refs_3()[0]()  #49 (line in Coconut source)
                        except _coconut.NameError: pass  #49 (line in Coconut source)
                    if TYPE_CHECKING:  #49 (line in Coconut source)
                        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([((z, rest.__andThen__(other_rest))) for [z, other_rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #54 (line in Coconut source)
                    else:  #49 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #49 (line in Coconut source)
                        def _coconut_lambda_3(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)
                            if TYPE_CHECKING:  #49 (line in Coconut source)
                                _coconut_match_set_name_z = _coconut.unmatched  #49 (line in Coconut source)
                                _coconut_match_set_name_other_rest = _coconut.unmatched  #49 (line in Coconut source)
                                z = _coconut.unmatched  #54 (line in Coconut source)
                                other_rest = _coconut.unmatched  #54 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #49 (line in Coconut source)
                            if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #49 (line in Coconut source)
                                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #49 (line in Coconut source)
                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #49 (line in Coconut source)
                            if not (_coconut_match_args_len == 1):  #49 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((z, other_rest))', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_args[0]  #49 (line in Coconut source)
                            if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #49 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((z, other_rest))', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)
                            _coconut_match_set_name_z = _coconut_match_temp_4[0]  #49 (line in Coconut source)
                            _coconut_match_set_name_other_rest = _coconut_match_temp_4[1]  #49 (line in Coconut source)
                            if _coconut_match_kwargs:  #49 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((z, other_rest))', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)
                            z = _coconut_match_set_name_z  #49 (line in Coconut source)
                            other_rest = _coconut_match_set_name_other_rest  #49 (line in Coconut source)
                            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #49 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((z, other_rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #49 (line in Coconut source)
                            return (z, rest.__andThen__(other_rest))  #54 (line in Coconut source)

                    return _coconut_lambda_3  #49 (line in Coconut source)
                return _coconut_tail_call_of(fmap)(  #53 (line in Coconut source)
                        (((lambda _coconut_lambda_arg_0: ([((z, rest.__andThen__(other_rest))) for [z, other_rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_3(_coconut.locals(), TYPE_CHECKING or  #54 (line in Coconut source)
                    (lambda: (lambda: x, ))))),  #52 (line in Coconut source)
                        other.runMealyT(y))  #55 (line in Coconut source)

            return _coconut_lambda_2  #49 (line in Coconut source)
        return MealyT(lambda x: (bind)(self.runMealyT(x), (_coconut_lambda_builder_2(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: x, ))))))  #52 (line in Coconut source)


    def __first__(self) -> MealyT[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.Any]), (_coconut.typing.Tuple[_coconut_typevar_B_0, T.Any])]:  #59 (line in Coconut source)
        @_coconut_tco  #60 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #60 (line in Coconut source)
        def _coconut_lambda_4(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)
            if TYPE_CHECKING:  #60 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #60 (line in Coconut source)
                _coconut_match_set_name_z = _coconut.unmatched  #60 (line in Coconut source)
                x = _coconut.unmatched  #60 (line in Coconut source)
                z = _coconut.unmatched  #60 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #60 (line in Coconut source)
            if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #60 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #60 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #60 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, z))', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_args[0]  #60 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #60 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, z))', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #60 (line in Coconut source)
            _coconut_match_set_name_z = _coconut_match_temp_5[1]  #60 (line in Coconut source)
            if _coconut_match_kwargs:  #60 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, z))', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)
            x = _coconut_match_set_name_x  #60 (line in Coconut source)
            z = _coconut_match_set_name_z  #60 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #60 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, z))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #60 (line in Coconut source)
            if TYPE_CHECKING:  #60 (line in Coconut source)
                _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([(((y, z), rest.__first__())) for [y, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #62 (line in Coconut source)
            else:  #60 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #60 (line in Coconut source)
                def _coconut_lambda_5(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)
                    if TYPE_CHECKING:  #60 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut.unmatched  #60 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut.unmatched  #60 (line in Coconut source)
                        y = _coconut.unmatched  #62 (line in Coconut source)
                        rest = _coconut.unmatched  #62 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #60 (line in Coconut source)
                    if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #60 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #60 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #60 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((y, rest))', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #60 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2)):  #60 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((y, rest))', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_6[0]  #60 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_6[1]  #60 (line in Coconut source)
                    if _coconut_match_kwargs:  #60 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((y, rest))', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)
                    y = _coconut_match_set_name_y  #60 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #60 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #60 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((y, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #60 (line in Coconut source)
                    return ((y, z), rest.__first__())  #62 (line in Coconut source)

            return _coconut_tail_call_of(fmap)(  #61 (line in Coconut source)
                    (((lambda _coconut_lambda_arg_0: ([(((y, z), rest.__first__())) for [y, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5)), self.runMealyT(x))  #62 (line in Coconut source)

        return MealyT(_coconut_lambda_4)  #60 (line in Coconut source)


    @_coconut_tco  #66 (line in Coconut source)
    def __mappend__(self, other: MealyT[T.Any, T.Any]) -> MealyT[_coconut_typevar_A_0, _coconut_typevar_B_0]:  #66 (line in Coconut source)
        return _coconut_tail_call_of(self._with)(  #66 (line in Coconut source)
            mappend, other)  #67 (line in Coconut source)


    @staticmethod  #70 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    def __mempty__() -> MealyT[T.Any, T.Any]:  #71 (line in Coconut source)
        return _coconut_tail_call_of(MealyT.__pure__)(mempty)  #71 (line in Coconut source)


    @_coconut_tco  #73 (line in Coconut source)
    def __autoT__(self) -> MachineT[Is[_coconut_typevar_A_0], _coconut_typevar_B_0]:  #73 (line in Coconut source)
        @_coconut_tco  #75 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #75 (line in Coconut source)
        def _coconut_lambda_6(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #75 (line in Coconut source)
            if TYPE_CHECKING:  #75 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #75 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #75 (line in Coconut source)
                y = _coconut.unmatched  #75 (line in Coconut source)
                rest = _coconut.unmatched  #75 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #75 (line in Coconut source)
            if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #75 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #75 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #75 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #75 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((y, rest))', _coconut_match_args, _coconut_match_kwargs)  #75 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_args[0]  #75 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2)):  #75 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((y, rest))', _coconut_match_args, _coconut_match_kwargs)  #75 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_7[0]  #75 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_7[1]  #75 (line in Coconut source)
            if _coconut_match_kwargs:  #75 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((y, rest))', _coconut_match_args, _coconut_match_kwargs)  #75 (line in Coconut source)
            y = _coconut_match_set_name_y  #75 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #75 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #75 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((y, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #75 (line in Coconut source)
            return _coconut_tail_call_of(Yield)(y, Later(lambda: rest.__autoT__()))  #75 (line in Coconut source)

        _coconut_where_given_0: T.Any = _coconut_lambda_6  #75 (line in Coconut source)

        return _coconut_tail_call_of(Await)(lambda x: acting(self.runMealyT(x), _coconut_where_given_0), Refl, stopped)  #74 (line in Coconut source)


    def __repr__(self) -> str:  #77 (line in Coconut source)
        return "<MealyT>"  #77 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runMealyT',))  #77 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #80 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #80 (line in Coconut source)

@_coconut_tco  #83 (line in Coconut source)
def arrPure(func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_1]) -> MealyT[_coconut_typevar_A_1, _coconut_typevar_B_1]:  #80 (line in Coconut source)
    """
    arrPure :: (a -> b) -> MealyT Identity a b
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(MealyT.__arr__)(func)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrPure)  #80 (line in Coconut source)


def arrM(func: _coconut.typing.Callable[[T.Any], T.Any]) -> MealyT[T.Any, T.Any]:  #87 (line in Coconut source)
    """
    arrM :: Functor m => (a -> m b) -> MealyT m a b
    """  #90 (line in Coconut source)
    return MealyT(lambda x: fmap(lambda y: (y, arrM(func)), func(x)))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrM)  #87 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #94 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #94 (line in Coconut source)

def upgrade(m: Mealy[_coconut_typevar_A_2, _coconut_typevar_B_2]) -> MealyT[_coconut_typevar_A_2, _coconut_typevar_B_2]:  #94 (line in Coconut source)
    """
    upgrade :: Applicative m => Mealy a b -> MealyT m a b
    """  #97 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    def _coconut_lambda_7(x):  #99 (line in Coconut source)
        y, rest = m.runMealy(x)  #99 (line in Coconut source)
        return _coconut_tail_call_of(pure)((y, upgrade(rest)))  #100 (line in Coconut source)

    return MealyT(_coconut_lambda_7)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upgrade)  #94 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #104 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #104 (line in Coconut source)

def scanMealyT(func: _coconut.typing.Callable[[_coconut_typevar_A_3, _coconut_typevar_B_3], _coconut_typevar_A_3], x: _coconut_typevar_A_3) -> MealyT[_coconut_typevar_B_3, _coconut_typevar_A_3]:  #104 (line in Coconut source)
    """
    scanMealyT :: Applicative m => (a -> b -> a) -> a -> MealyT m b a
    -- x, and then what it becomes with each input
    """  #108 (line in Coconut source)
    return MealyT(lambda y: pure((x, scanMealyT(func, func(x, y)))))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanMealyT)  #104 (line in Coconut source)


def scanMealyTM(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: T.Any) -> MealyT[T.Any, T.Any]:  #112 (line in Coconut source)
    """
    scanMealyTM :: Functor m => (a -> b -> m a) -> a -> MealyT m b a
    """  #115 (line in Coconut source)
    return MealyT(lambda y: fmap(lambda after: (x, scanMealyTM(func, after)), func(x, y)))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanMealyTM)  #112 (line in Coconut source)


__all__ = [  #119 (line in Coconut source)
    "MealyT",  #120 (line in Coconut source)
    "arrPure",  #121 (line in Coconut source)
    "arrM",  #122 (line in Coconut source)
    "upgrade",  #123 (line in Coconut source)
    "scanMealyT",  #124 (line in Coconut source)
    "scanMealyTM"]  #125 (line in Coconut source)
