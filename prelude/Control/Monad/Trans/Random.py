#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9f694bf3

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Control/Monad/Trans/Random.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.Random (the MonadRandom package): random numbers without
IO, from a generator that a RandT carries around with it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import asTypeOf  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import liftIO  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.Control.Monad.Newtype import TransNewtype  #10 (line in Coconut source)
from prelude.Control.Monad.State import StateT  #11 (line in Coconut source)
from prelude.Control.Monad.State import runStateT  #11 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #12 (line in Coconut source)
from prelude.System.Random import StdGen  #13 (line in Coconut source)
from prelude.System.Random import newStdGen  #13 (line in Coconut source)
from prelude.System.Random import split  #13 (line in Coconut source)


_coconut_typevar_G_0 = _coconut.typing.TypeVar("_coconut_typevar_G_0", infer_variance=True)  #16 (line in Coconut source)
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #16 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #16 (line in Coconut source)
if TYPE_CHECKING:  #16 (line in Coconut source)
    class _coconut_data_fields_RandT(_coconut.typing.Tuple['StateT[_coconut_typevar_G_0, _coconut_typevar_M_0, _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_G_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #16 (line in Coconut source)
        __match_args__ = ('unRandT',)  #16 (line in Coconut source)
        def __new__(cls, unRandT: 'StateT[_coconut_typevar_G_0, _coconut_typevar_M_0, _coconut_typevar_A_0]'):  #16 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #16 (line in Coconut source)
        @_coconut.property  #16 (line in Coconut source)
        def unRandT(self) -> 'StateT[_coconut_typevar_G_0, _coconut_typevar_M_0, _coconut_typevar_A_0]':  #16 (line in Coconut source)
            raise _coconut.NotImplementedError()  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    class _coconut_data_fields_RandT(_coconut.NamedTuple("RandT", [("unRandT", 'StateT[_coconut_typevar_G_0, _coconut_typevar_M_0, _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_G_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #16 (line in Coconut source)
        __slots__ = ()  #16 (line in Coconut source)
class RandT(_coconut_data_fields_RandT[_coconut_typevar_G_0, _coconut_typevar_M_0, _coconut_typevar_A_0], TransNewtype[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_G_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #16 (line in Coconut source)
    """
    newtype RandT g m a -- a monad transformer with random numbers
    -- get, put, and so on are those of the monad inside
    """  #20 (line in Coconut source)

    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ('unRandT',)  #16 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #16 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #16 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        unRandT: StateT[_coconut_typevar_G_0, _coconut_typevar_M_0, _coconut_typevar_A_0]  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #16 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unRandT,) = _coconut.data_field_getters(1)  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #16 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #16 (line in Coconut source)
        __iter_getitem__ = None  #16 (line in Coconut source)

    @staticmethod  #22 (line in Coconut source)
    @_coconut_tco  #23 (line in Coconut source)
    def __getRandomWith__(func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #23 (line in Coconut source)
        return _coconut_tail_call_of(liftRandT)(_coconut_base_compose(  #23 (line in Coconut source)
            func, (pure, 0, False)))  #24 (line in Coconut source)


    @_coconut_tco  #27 (line in Coconut source)
    def __interleave__(self) -> T.Any:  #27 (line in Coconut source)
        @_coconut_tco  #27 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #27 (line in Coconut source)
        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #27 (line in Coconut source)
            if TYPE_CHECKING:  #27 (line in Coconut source)
                _coconut_match_set_name_ours = _coconut.unmatched  #27 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #27 (line in Coconut source)
                ours = _coconut.unmatched  #28 (line in Coconut source)
                rest = _coconut.unmatched  #28 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #27 (line in Coconut source)
            if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #27 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #27 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #27 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #27 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ours, rest))', _coconut_match_args, _coconut_match_kwargs)  #27 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #27 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #27 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ours, rest))', _coconut_match_args, _coconut_match_kwargs)  #27 (line in Coconut source)
            _coconut_match_set_name_ours = _coconut_match_temp_0[0]  #27 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_0[1]  #27 (line in Coconut source)
            if _coconut_match_kwargs:  #27 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ours, rest))', _coconut_match_args, _coconut_match_kwargs)  #27 (line in Coconut source)
            ours = _coconut_match_set_name_ours  #27 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #27 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #27 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((ours, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #27 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(lambda x: (x, rest), evalRandT(self, ours))  #28 (line in Coconut source)

        return _coconut_tail_call_of(liftRandT)(_coconut_base_compose(  #27 (line in Coconut source)
            split, ((_coconut_lambda_0), 0, False)))  #28 (line in Coconut source)


    #: type Rand g = RandT g Identity

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unRandT',))  #27 (line in Coconut source)

_coconut_typevar_G_1 = _coconut.typing.TypeVar("_coconut_typevar_G_1", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #33 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    Rand = _coconut.TypeAliasType("Rand", 'RandT[_coconut_typevar_G_1, Identity, _coconut_typevar_A_1]', type_params=(_coconut_typevar_G_1, _coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    Rand = _coconut_type_alias('Rand', 'RandT[_coconut_typevar_G_1, Identity, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_G_1, _coconut_typevar_A_1,))  #33 (line in Coconut source)



def liftRandT(func: _coconut.typing.Callable[[T.Any], T.Any]) -> RandT[T.Any, T.Any, T.Any]:  #36 (line in Coconut source)
    """
    liftRandT :: (g -> m (a, g)) -> RandT g m a
    -- from a function of the generator, which gives an action in the monad inside
    """  #40 (line in Coconut source)
    return RandT(StateT(func))  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftRandT)  #36 (line in Coconut source)


_coconut_typevar_G_2 = _coconut.typing.TypeVar("_coconut_typevar_G_2", infer_variance=True)  #44 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #44 (line in Coconut source)

@_coconut_tco  #47 (line in Coconut source)
def liftRand(func: _coconut.typing.Callable[[_coconut_typevar_G_2], (_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_G_2])]) -> RandT[_coconut_typevar_G_2, T.Any, _coconut_typevar_A_2]:  #44 (line in Coconut source)
    """
    liftRand :: (g -> (a, g)) -> Rand g a
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of(liftRandT)(_coconut_base_compose(func, (pure, 0, False)))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftRand)  #44 (line in Coconut source)


_coconut_typevar_G_3 = _coconut.typing.TypeVar("_coconut_typevar_G_3", infer_variance=True)  #51 (line in Coconut source)

@_coconut_tco  #54 (line in Coconut source)
def runRandT(m: RandT[_coconut_typevar_G_3, T.Any, T.Any], g: _coconut_typevar_G_3) -> T.Any:  #51 (line in Coconut source)
    """
    runRandT :: RandT g m a -> g -> m (a, g)
    """  #54 (line in Coconut source)
    return _coconut_tail_call_of(runStateT)(RandT.resolve(m).unRandT, g)  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runRandT)  #51 (line in Coconut source)


_coconut_typevar_G_4 = _coconut.typing.TypeVar("_coconut_typevar_G_4", infer_variance=True)  #58 (line in Coconut source)

@_coconut_tco  #61 (line in Coconut source)
def evalRandT(m: RandT[_coconut_typevar_G_4, T.Any, T.Any], g: _coconut_typevar_G_4) -> T.Any:  #58 (line in Coconut source)
    """
    evalRandT :: Monad m => RandT g m a -> g -> m a
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((0)), runRandT(m, g))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalRandT)  #58 (line in Coconut source)


_coconut_typevar_G_5 = _coconut.typing.TypeVar("_coconut_typevar_G_5", infer_variance=True)  #65 (line in Coconut source)

@_coconut_tco  #68 (line in Coconut source)
def execRandT(m: RandT[_coconut_typevar_G_5, T.Any, T.Any], g: _coconut_typevar_G_5) -> T.Any:  #65 (line in Coconut source)
    """
    execRandT :: Monad m => RandT g m a -> g -> m g
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((1)), runRandT(m, g))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execRandT)  #65 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def mapRandT(func: _coconut.typing.Callable[[T.Any], T.Any], m: RandT) -> RandT:  #72 (line in Coconut source)
    """
    mapRandT :: (m (a, g) -> n (b, g)) -> RandT g m a -> RandT g n b
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(liftRandT)(_coconut_base_compose(_coconut_partial(runRandT, m), (func, 0, False)))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapRandT)  #72 (line in Coconut source)


_coconut_typevar_G_6 = _coconut.typing.TypeVar("_coconut_typevar_G_6", infer_variance=True)  #79 (line in Coconut source)
_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #79 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #79 (line in Coconut source)

@_coconut_tco  #83 (line in Coconut source)
def withRandT(func: _coconut.typing.Callable[[_coconut_typevar_G_6], _coconut_typevar_G_6], m: RandT[_coconut_typevar_G_6, _coconut_typevar_M_1, _coconut_typevar_A_3]) -> RandT[_coconut_typevar_G_6, _coconut_typevar_M_1, _coconut_typevar_A_3]:  #79 (line in Coconut source)
    """
    withRandT :: (g -> g) -> RandT g m a -> RandT g m a
    -- with a function done to the generator first
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(liftRandT)(_coconut_base_compose(func, (_coconut_partial(runRandT, m), 0, False)))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withRandT)  #79 (line in Coconut source)


_coconut_typevar_G_7 = _coconut.typing.TypeVar("_coconut_typevar_G_7", infer_variance=True)  #87 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #87 (line in Coconut source)

def runRand(m: Rand[_coconut_typevar_G_7, _coconut_typevar_A_4], g: _coconut_typevar_G_7) -> (_coconut.typing.Tuple[_coconut_typevar_A_4, _coconut_typevar_G_7]):  #87 (line in Coconut source)
    """
    runRand :: Rand g a -> g -> (a, g)
    """  #90 (line in Coconut source)
    return ((asTypeOf)(runRandT(m, g), Identity(None))).runIdentity  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runRand)  #87 (line in Coconut source)


_coconut_typevar_G_8 = _coconut.typing.TypeVar("_coconut_typevar_G_8", infer_variance=True)  #94 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #94 (line in Coconut source)

def evalRand(m: Rand[_coconut_typevar_G_8, _coconut_typevar_A_5], g: _coconut_typevar_G_8) -> _coconut_typevar_A_5:  #94 (line in Coconut source)
    """
    evalRand :: Rand g a -> g -> a
    """  #97 (line in Coconut source)
    return runRand(m, g)[0]  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalRand)  #94 (line in Coconut source)


_coconut_typevar_G_9 = _coconut.typing.TypeVar("_coconut_typevar_G_9", infer_variance=True)  #101 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #101 (line in Coconut source)

def execRand(m: Rand[_coconut_typevar_G_9, _coconut_typevar_A_6], g: _coconut_typevar_G_9) -> _coconut_typevar_G_9:  #101 (line in Coconut source)
    """
    execRand :: Rand g a -> g -> g
    """  #104 (line in Coconut source)
    return runRand(m, g)[1]  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execRand)  #101 (line in Coconut source)


_coconut_typevar_G_10 = _coconut.typing.TypeVar("_coconut_typevar_G_10", infer_variance=True)  #108 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #108 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #108 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def mapRand(func: _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut_typevar_G_10])], (_coconut.typing.Tuple[_coconut_typevar_B_0, _coconut_typevar_G_10])], m: Rand[_coconut_typevar_G_10, _coconut_typevar_A_7]) -> Rand[_coconut_typevar_G_10, _coconut_typevar_B_0]:  #108 (line in Coconut source)
    """
    mapRand :: ((a, g) -> (b, g)) -> Rand g a -> Rand g b
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(mapRandT)(_coconut_partial(fmap, func), m)  #112 (line in Coconut source)


#: withRand :: (g -> g) -> Rand g a -> Rand g a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapRand)  #108 (line in Coconut source)


withRand = withRandT  #116 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #119 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def evalRandIO(m: Rand[StdGen, _coconut_typevar_A_8]) -> IO[_coconut_typevar_A_8]:  #119 (line in Coconut source)
    """
    evalRandIO :: Rand StdGen a -> IO a
    -- with a generator from the global one
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(newStdGen.__fmap__)(lambda g: evalRand(m, g))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalRandIO)  #119 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def evalRandTIO(m: RandT[StdGen, T.Any, T.Any]) -> T.Any:  #127 (line in Coconut source)
    """
    evalRandTIO :: MonadIO m => RandT StdGen m a -> m a
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of((bind))(liftIO(newStdGen), _coconut_partial(evalRandT, m))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalRandTIO)  #127 (line in Coconut source)


class RandGen(_coconut.collections.namedtuple("RandGen", ())):  #134 (line in Coconut source)
    """
    data RandGen g = RandGen
    -- a RandT's own generator, for System.Random.Stateful's functions:
    --  uniformRM((1, 6), RandGen())
    """  #139 (line in Coconut source)
    __slots__ = ()  #134 (line in Coconut source)
    _coconut_is_data = True  #134 (line in Coconut source)
    __match_args__ = ()  #134 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #134 (line in Coconut source)
    def __eq__(self, other):  #134 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #134 (line in Coconut source)
    def __hash__(self):  #134 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #134 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #134 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #134 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #134 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #134 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #134 (line in Coconut source)

    @_coconut_tco  #140 (line in Coconut source)
    def __modifyGen__(self, func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #140 (line in Coconut source)
        return _coconut_tail_call_of(liftRand)(func)  #140 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #140 (line in Coconut source)

_coconut_typevar_G_11 = _coconut.typing.TypeVar("_coconut_typevar_G_11", infer_variance=True)  #143 (line in Coconut source)

@_coconut_tco  #146 (line in Coconut source)
def withRandGen(g: _coconut_typevar_G_11, action: _coconut.typing.Callable[[RandGen], RandT[_coconut_typevar_G_11, T.Any, T.Any]]) -> T.Any:  #143 (line in Coconut source)
    """
    withRandGen :: g -> (RandGen g -> RandT g m a) -> m (a, g)
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(runRandT)(action(RandGen()), g)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withRandGen)  #143 (line in Coconut source)


_coconut_typevar_G_12 = _coconut.typing.TypeVar("_coconut_typevar_G_12", infer_variance=True)  #150 (line in Coconut source)

@_coconut_tco  #153 (line in Coconut source)
def withRandGen_(g: _coconut_typevar_G_12, action: _coconut.typing.Callable[[RandGen], RandT[_coconut_typevar_G_12, T.Any, T.Any]]) -> T.Any:  #150 (line in Coconut source)
    """
    withRandGen_ :: Monad m => g -> (RandGen g -> RandT g m a) -> m a
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(evalRandT)(action(RandGen()), g)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withRandGen_)  #150 (line in Coconut source)


__all__ = [  #157 (line in Coconut source)
    "RandT",  #158 (line in Coconut source)
    "Rand",  #159 (line in Coconut source)
    "liftRandT",  #160 (line in Coconut source)
    "liftRand",  #161 (line in Coconut source)
    "runRandT",  #162 (line in Coconut source)
    "evalRandT",  #163 (line in Coconut source)
    "execRandT",  #164 (line in Coconut source)
    "mapRandT",  #165 (line in Coconut source)
    "withRandT",  #166 (line in Coconut source)
    "runRand",  #167 (line in Coconut source)
    "evalRand",  #168 (line in Coconut source)
    "execRand",  #169 (line in Coconut source)
    "mapRand",  #170 (line in Coconut source)
    "withRand",  #171 (line in Coconut source)
    "evalRandIO",  #172 (line in Coconut source)
    "evalRandTIO",  #173 (line in Coconut source)
    "RandGen",  #174 (line in Coconut source)
    "withRandGen",  #175 (line in Coconut source)
    "withRandGen_"]  #176 (line in Coconut source)
