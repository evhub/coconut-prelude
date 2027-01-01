#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xafc045c6

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../../prelude-source/Control/Foldl/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Foldl (the foldl package): left folds as values, which can be
combined and then run together in one pass over the data.

    import prelude.Control.Foldl as L
    L.fold(L.sum, [1, 2, 3]) == 6
    L.fold(L.sum / L.length, [1, 2, 3, 4]) == 2.5       # one pass, even over an iterator
    L.fold(liftA2(of(tuple), L.minimum, L.maximum), xs)

A Fold is an Applicative (so liftA2 and <*> combine folds), and does
arithmetic on its results; premap, prefilter, and handles (with any of
Control.Lens's folds) change what it's given. A FoldM is a Fold whose steps
are actions.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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
    from __coconut__ import MYPY, _coconut_after_mypy
    if MYPY:
        from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
        _coconut_after_mypy()
    else:
        from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)
from math import sqrt as _sqrt  #17 (line in Coconut source)

from prelude.base.arithmetic import LiftedNum  #19 (line in Coconut source)
from prelude.base.classes import fmap  #20 (line in Coconut source)
from prelude.base.classes import pure  #20 (line in Coconut source)
from prelude.base.classes import bind  #20 (line in Coconut source)
from prelude.base.classes import mappend  #20 (line in Coconut source)
from prelude.base.classes import mempty  #20 (line in Coconut source)
from prelude.base.classes import liftA2  #20 (line in Coconut source)
from prelude.base.foldable import foldlM  #21 (line in Coconut source)
from prelude.base.foldable import toList  #21 (line in Coconut source)
from prelude.base.foldable import _push  #21 (line in Coconut source)
from prelude.base.foldable import _pushed  #21 (line in Coconut source)
from prelude.base.io import IO  #22 (line in Coconut source)
from prelude.base.newtype import Newtype  #23 (line in Coconut source)
from prelude.base.types import Unit  #24 (line in Coconut source)
from prelude.base.types import Either  #24 (line in Coconut source)
from prelude.base.types import Left  #24 (line in Coconut source)
from prelude.base.types import Maybe  #24 (line in Coconut source)
from prelude.base.types import Just  #24 (line in Coconut source)
from prelude.base.types import nothing  #24 (line in Coconut source)
from prelude.base.types import gt  #24 (line in Coconut source)
from prelude.Control.Lens.Fold import toListOf  #25 (line in Coconut source)
from prelude.Control.Lens.Fold import folded  #25 (line in Coconut source)
from prelude.Control.Lens.Fold import filtered  #25 (line in Coconut source)
from prelude.Control.Lens.Type import Fold as _Optic  #26 (line in Coconut source)
from prelude.Control.Monad.Trans.Class import lift  #27 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #28 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #28 (line in Coconut source)
from prelude.System.Random import randomRIO  #29 (line in Coconut source)


# (this module defines its own versions of these)
_map = map  #33 (line in Coconut source)
_scan = scan  #34 (line in Coconut source)
_list = list  #35 (line in Coconut source)
_dict = frozendict  #36 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #39 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #39 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #50 (line in Coconut source)
if TYPE_CHECKING:  #39 (line in Coconut source)
    class _coconut_data_fields_Fold(_coconut.typing.Tuple['_coconut.typing.Callable[[T.Any, _coconut_typevar_A_0], T.Any]', 'T.Any', '_coconut.typing.Callable[[T.Any], _coconut_typevar_B_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #39 (line in Coconut source)
        __match_args__ = ('step', 'begin', 'done')  #39 (line in Coconut source)
        def __new__(cls,  #39 (line in Coconut source)
            step: '_coconut.typing.Callable[[T.Any, _coconut_typevar_A_0], T.Any]',  #40 (line in Coconut source)
            begin: 'T.Any',  #41 (line in Coconut source)
            done: '_coconut.typing.Callable[[T.Any], _coconut_typevar_B_0]'):  #42 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def step(self) -> '_coconut.typing.Callable[[T.Any, _coconut_typevar_A_0], T.Any]':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def begin(self) -> 'T.Any':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def done(self) -> '_coconut.typing.Callable[[T.Any], _coconut_typevar_B_0]':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    class _coconut_data_fields_Fold(_coconut.NamedTuple("Fold", [("step", '_coconut.typing.Callable[[T.Any, _coconut_typevar_A_0], T.Any]'), ("begin", 'T.Any'), ("done", '_coconut.typing.Callable[[T.Any], _coconut_typevar_B_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #39 (line in Coconut source)
        __slots__ = ()  #39 (line in Coconut source)
class Fold(_coconut_data_fields_Fold[_coconut_typevar_A_0, _coconut_typevar_B_0],  #39 (line in Coconut source)
    LiftedNum, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #43 (line in Coconut source)
    """
    data Fold a b = forall x. Fold (x -> a -> x) x (x -> b)
    -- a left fold: the step, the initial accumulator, and a function that
    --  gets the result from the last one
    """  #48 (line in Coconut source)

    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('step', 'begin', 'done')  #39 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        step: _coconut.typing.Callable[[T.Any, _coconut_typevar_A_0], T.Any]  #39 (line in Coconut source)
        begin: T.Any  #39 (line in Coconut source)
        done: _coconut.typing.Callable[[T.Any], _coconut_typevar_B_0]  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (step, begin, done,) = _coconut.data_field_getters(3)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #39 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #39 (line in Coconut source)
        __iter_getitem__ = None  #39 (line in Coconut source)

    def __fmap__(  #50 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_C_0]) -> Fold[_coconut_typevar_A_0, _coconut_typevar_C_0]:  #51 (line in Coconut source)
        return Fold(  #50 (line in Coconut source)
            self.step, self.begin, _coconut_base_compose(self.done, (func, 0, False)))  #51 (line in Coconut source)


    @staticmethod  #54 (line in Coconut source)
    def __pure__(x: T.Any) -> Fold[T.Any, T.Any]:  #55 (line in Coconut source)
        return Fold(lambda _, _x: (), (), const(x))  #55 (line in Coconut source)


    def __ap__(self, other: Fold[_coconut_typevar_A_0, T.Any]) -> Fold[_coconut_typevar_A_0, T.Any]:  #57 (line in Coconut source)
        if TYPE_CHECKING:  #57 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0, a: ([((self.step(x, a), other.step(y, a))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #58 (line in Coconut source)
        else:  #57 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0, a')  #57 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)
                if TYPE_CHECKING:  #57 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #57 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #57 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #57 (line in Coconut source)
                    x = _coconut_sentinel  #57 (line in Coconut source)
                    y = _coconut_sentinel  #57 (line in Coconut source)
                    a = _coconut_sentinel  #57 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #57 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #57 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #57 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
                if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs))):  #57 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, y), a)', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #57 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #57 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #57 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, y), a)', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[0]  #57 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_0[1]  #57 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_1  #57 (line in Coconut source)
                if _coconut_match_kwargs:  #57 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, y), a)', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                x = _coconut_match_set_name_x  #57 (line in Coconut source)
                y = _coconut_match_set_name_y  #57 (line in Coconut source)
                a = _coconut_match_set_name_a  #57 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #57 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y), a)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #57 (line in Coconut source)
                return (self.step(x, a), other.step(y, a))  #58 (line in Coconut source)

        if TYPE_CHECKING:  #57 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(T.cast(T.Any, self).done(x)(other.done(y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #60 (line in Coconut source)
        else:  #57 (line in Coconut source)
            @_coconut_tco  #57 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #57 (line in Coconut source)
            def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)
                if TYPE_CHECKING:  #57 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #57 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #57 (line in Coconut source)
                    x = _coconut_sentinel  #57 (line in Coconut source)
                    y = _coconut_sentinel  #57 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #57 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #57 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #57 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #57 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #57 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #57 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2[0]  #57 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_2[1]  #57 (line in Coconut source)
                if _coconut_match_kwargs:  #57 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                x = _coconut_match_set_name_x  #57 (line in Coconut source)
                y = _coconut_match_set_name_y  #57 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #57 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #57 (line in Coconut source)
                return _coconut_tail_call_of(T.cast(T.Any, self).done(x))(other.done(y))  #60 (line in Coconut source)

        return Fold(  #57 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0, a: ([((self.step(x, a), other.step(y, a))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #58 (line in Coconut source)
            (self.begin, other.begin),  #59 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([(T.cast(T.Any, self).done(x)(other.done(y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)))  #60 (line in Coconut source)


    @_coconut_tco  #63 (line in Coconut source)
    def __mappend__(self, other: Fold[_coconut_typevar_A_0, _coconut_typevar_B_0]) -> Fold[_coconut_typevar_A_0, _coconut_typevar_B_0]:  #63 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(mappend, self, other)  #63 (line in Coconut source)


    @staticmethod  #65 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    def __mempty__() -> Fold[T.Any, T.Any]:  #66 (line in Coconut source)
        return _coconut_tail_call_of(Fold.__pure__)(mempty)  #66 (line in Coconut source)


    @_coconut_tco  #68 (line in Coconut source)
    def __dimap__(  #68 (line in Coconut source)
        self,  #69 (line in Coconut source)
        f: _coconut.typing.Callable[[T.Any], T.Any],  #70 (line in Coconut source)
        g: _coconut.typing.Callable[[T.Any], T.Any]  #71 (line in Coconut source)
        ) -> Fold[T.Any, T.Any]:  #72 (line in Coconut source)
        return _coconut_tail_call_of(premap)(f, fmap(g, self))  #72 (line in Coconut source)


    @_coconut_tco  #74 (line in Coconut source)
    def __extract__(self) -> _coconut_typevar_B_0:  #74 (line in Coconut source)
        return _coconut_tail_call_of(self.done)(self.begin)  #74 (line in Coconut source)


    def __duplicate__(self) -> Fold[_coconut_typevar_A_0, Fold[_coconut_typevar_A_0, _coconut_typevar_B_0]]:  #76 (line in Coconut source)
        return Fold(  #76 (line in Coconut source)
            self.step, self.begin, lambda x: Fold(self.step, x, self.done))  #77 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('step', 'begin', 'done'))  #76 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #81 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #81 (line in Coconut source)
if TYPE_CHECKING:  #81 (line in Coconut source)
    class _coconut_data_fields_FoldM(_coconut.typing.Tuple['_coconut.typing.Callable[[T.Any, _coconut_typevar_A_1], T.Any]', 'T.Any', '_coconut.typing.Callable[[T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1]):  #81 (line in Coconut source)
        __match_args__ = ('step', 'begin', 'done')  #81 (line in Coconut source)
        def __new__(cls,  #81 (line in Coconut source)
            step: '_coconut.typing.Callable[[T.Any, _coconut_typevar_A_1], T.Any]',  #82 (line in Coconut source)
            begin: 'T.Any',  #83 (line in Coconut source)
            done: '_coconut.typing.Callable[[T.Any], T.Any]') -> 'FoldM[_coconut_typevar_A_1, _coconut.typing.Any]':  #84 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
        @_coconut.property  #81 (line in Coconut source)
        def step(self) -> '_coconut.typing.Callable[[T.Any, _coconut_typevar_A_1], T.Any]':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
        @_coconut.property  #81 (line in Coconut source)
        def begin(self) -> 'T.Any':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
        @_coconut.property  #81 (line in Coconut source)
        def done(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    class _coconut_data_fields_FoldM(_coconut.NamedTuple("FoldM", [("step", '_coconut.typing.Callable[[T.Any, _coconut_typevar_A_1], T.Any]'), ("begin", 'T.Any'), ("done", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1]):  #81 (line in Coconut source)
        __slots__ = ()  #81 (line in Coconut source)
class FoldM(_coconut_data_fields_FoldM[_coconut_typevar_A_1, _coconut_typevar_B_1],  #81 (line in Coconut source)
    LiftedNum, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1]):  #85 (line in Coconut source)
    """
    data FoldM m a b = forall x. FoldM (x -> a -> m x) (m x) (x -> m b)
    """  #88 (line in Coconut source)

    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('step', 'begin', 'done')  #81 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #81 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #81 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        step: _coconut.typing.Callable[[T.Any, _coconut_typevar_A_1], T.Any]  #81 (line in Coconut source)
        begin: T.Any  #81 (line in Coconut source)
        done: _coconut.typing.Callable[[T.Any], T.Any]  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (step, begin, done,) = _coconut.data_field_getters(3)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #81 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #81 (line in Coconut source)
        __iter_getitem__ = None  #81 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_1], T.Any]) -> FoldM[_coconut_typevar_A_1, T.Any]:  #90 (line in Coconut source)
        return FoldM(self.step, self.begin, lambda x: (fmap)(func, self.done(x)))  #91 (line in Coconut source)


    @staticmethod  #93 (line in Coconut source)
    def __pure__(x: T.Any) -> FoldM[T.Any, T.Any]:  #94 (line in Coconut source)
        return FoldM(  #94 (line in Coconut source)
            lambda _, _x: pure(()), pure(()), lambda _: pure(x))  #95 (line in Coconut source)


    def __ap__(self, other: FoldM[_coconut_typevar_A_1, T.Any]) -> FoldM[_coconut_typevar_A_1, T.Any]:  #98 (line in Coconut source)
        if TYPE_CHECKING:  #98 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0, a: ([(liftA2((_coconut_comma_op), self.step(x, a), other.step(y, a))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #99 (line in Coconut source)
        else:  #98 (line in Coconut source)
            @_coconut_tco  #98 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0, a')  #98 (line in Coconut source)
            def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)
                if TYPE_CHECKING:  #98 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #98 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #98 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #98 (line in Coconut source)
                    x = _coconut_sentinel  #98 (line in Coconut source)
                    y = _coconut_sentinel  #98 (line in Coconut source)
                    a = _coconut_sentinel  #98 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #98 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #98 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
                if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs))):  #98 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, y), a)', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #98 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #98 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #98 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, y), a)', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3[0]  #98 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_3[1]  #98 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_4  #98 (line in Coconut source)
                if _coconut_match_kwargs:  #98 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, y), a)', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
                x = _coconut_match_set_name_x  #98 (line in Coconut source)
                y = _coconut_match_set_name_y  #98 (line in Coconut source)
                a = _coconut_match_set_name_a  #98 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #98 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y), a)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #98 (line in Coconut source)
                return _coconut_tail_call_of(liftA2)((_coconut_comma_op), self.step(x, a), other.step(y, a))  #99 (line in Coconut source)

        @_coconut_tco  #98 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #98 (line in Coconut source)
        def _coconut_lambda_3(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)
            if TYPE_CHECKING:  #98 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #98 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #98 (line in Coconut source)
                x = _coconut_sentinel  #98 (line in Coconut source)
                y = _coconut_sentinel  #98 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)
            if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #98 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #98 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_args[0]  #98 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #98 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_5[1]  #98 (line in Coconut source)
            if _coconut_match_kwargs:  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
            x = _coconut_match_set_name_x  #98 (line in Coconut source)
            y = _coconut_match_set_name_y  #98 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #98 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #98 (line in Coconut source)
            @_coconut_tco  #98 (line in Coconut source)
            def _coconut_lambda_4(f: T.Any, z):  #103 (line in Coconut source)
                return _coconut_tail_call_of(f)(z)  #103 (line in Coconut source)
            if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4, None,  #98 (line in Coconut source)
                        lambda: {"T": lambda: T})  #103 (line in Coconut source)




            return _coconut_tail_call_of(liftA2)((_coconut_lambda_4), self.done(x), other.done(y))  #103 (line in Coconut source)

        return FoldM(  #98 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0, a: ([(liftA2((_coconut_comma_op), self.step(x, a), other.step(y, a))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)),  #99 (line in Coconut source)
            liftA2((_coconut_comma_op), self.begin, other.begin),  #100 (line in Coconut source)
            (_coconut_lambda_3))  #101 (line in Coconut source)


    @_coconut_tco  #108 (line in Coconut source)
    def __mappend__(self, other: FoldM[_coconut_typevar_A_1, _coconut_typevar_B_1]) -> FoldM[_coconut_typevar_A_1, _coconut_typevar_B_1]:  #108 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(  #108 (line in Coconut source)
            mappend, self, other)  #109 (line in Coconut source)


    @staticmethod  #112 (line in Coconut source)
    @_coconut_tco  #113 (line in Coconut source)
    def __mempty__() -> FoldM[T.Any, T.Any]:  #113 (line in Coconut source)
        return _coconut_tail_call_of(FoldM.__pure__)(mempty)  #113 (line in Coconut source)


    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> FoldM[T.Any, T.Any]:  #115 (line in Coconut source)
        return FoldM(lambda x, a: self.step(x, f(a)), self.begin, lambda x: (fmap)(g, self.done(x)))  #116 (line in Coconut source)


    # Running folds:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('step', 'begin', 'done'))  #116 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #122 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #122 (line in Coconut source)

@_coconut_tco  #125 (line in Coconut source)
def fold(f: Fold[_coconut_typevar_A_2, _coconut_typevar_B_2], xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> _coconut_typevar_B_2:  #122 (line in Coconut source)
    """
    fold :: Foldable f => Fold a b -> f a -> b
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(f.done)(reduce(f.step, toList(xs), f.begin))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #122 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def foldM(f: FoldM[T.Any, T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #129 (line in Coconut source)
    """
    foldM :: (Foldable f, Monad m) => FoldM m a b -> f a -> m b
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of((bind))(f.begin, (lambda x: (bind)(foldlM(f.step, x, xs), f.done)))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM)  #129 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #136 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #136 (line in Coconut source)

@_coconut_tco  #140 (line in Coconut source)
def scan(f: Fold[_coconut_typevar_A_3, _coconut_typevar_B_3], xs: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> _coconut.typing.Iterable[_coconut_typevar_B_3]:  #136 (line in Coconut source)
    """
    scan :: Fold a b -> [a] -> [b]
    -- the result after each element, starting with none of them (lazily)
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of((_map))(f.done, _scan(f.step, xs, f.begin))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scan)  #136 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def prescan(f: Fold[T.Any, T.Any], xs: T.Any) -> T.Any:  #144 (line in Coconut source)
    """
    prescan :: Traversable t => Fold a b -> t a -> t b
    -- the result before each element
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(_along)(f, xs, 0)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prescan)  #144 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def postscan(f: Fold[T.Any, T.Any], xs: T.Any) -> T.Any:  #152 (line in Coconut source)
    """
    postscan :: Traversable t => Fold a b -> t a -> t b
    -- the result after each element
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(_along)(f, xs, 1)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postscan)  #152 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def _along(f: Fold[T.Any, T.Any], xs: T.Any, start: int) -> T.Any:  #160 (line in Coconut source)
    from prelude.Control.Lens.Internal import refill  #161 (line in Coconut source)
    from prelude.Control.Lens.Traversal import traversed  #162 (line in Coconut source)
    return _coconut_tail_call_of(refill)(traversed, xs, _coconut_iter_getitem(scan(f, toList(xs)), _coconut.slice(start, None)))  #163 (line in Coconut source)


# Folds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_along)  #160 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #169 (line in Coconut source)

def _Fold1(step: _coconut.typing.Callable[[_coconut_typevar_A_4, _coconut_typevar_A_4], _coconut_typevar_A_4]) -> Fold[_coconut_typevar_A_4, Maybe[_coconut_typevar_A_4]]:  #169 (line in Coconut source)
    """
    _Fold1 :: (a -> a -> a) -> Fold a (Maybe a)
    -- a fold with no initial accumulator, which gives Nothing for no elements
    """  #173 (line in Coconut source)
    return Fold(  #174 (line in Coconut source)
        lambda m, x: Just(step(m.x, x)) if (isinstance)(m, Just) else Just(x), nothing, ident)  #175 (line in Coconut source)


#: mconcat :: Monoid a => Fold a a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_Fold1)  #169 (line in Coconut source)


mconcat: Fold[T.Any, T.Any] = Fold(mappend, mempty, ident)  #180 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #180 (line in Coconut source)


def foldMap(func: _coconut.typing.Callable[[T.Any], T.Any], done: _coconut.typing.Callable[[T.Any], T.Any]) -> Fold[T.Any, T.Any]:  #183 (line in Coconut source)
    """
    foldMap :: Monoid w => (a -> w) -> (w -> b) -> Fold a b
    """  #186 (line in Coconut source)
    return Fold(lambda acc, x: (mappend)(acc, func(x)), mempty, done)  #187 (line in Coconut source)


#: head :: Fold a (Maybe a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMap)  #183 (line in Coconut source)


head: Fold[T.Any, Maybe[T.Any]] = _Fold1(lambda x, _: x)  #191 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #191 (line in Coconut source)

#: last :: Fold a (Maybe a)
last: Fold[T.Any, Maybe[T.Any]] = _Fold1(lambda _, x: x)  #194 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #194 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #197 (line in Coconut source)

def lastDef(default: _coconut_typevar_A_5) -> Fold[_coconut_typevar_A_5, _coconut_typevar_A_5]:  #197 (line in Coconut source)
    """
    lastDef :: a -> Fold a a
    """  #200 (line in Coconut source)
    return Fold(lambda _, x: x, default, ident)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lastDef)  #197 (line in Coconut source)


def lastN(n: int) -> Fold[T.Any, T.List[T.Any]]:  #204 (line in Coconut source)
    """
    lastN :: Int -> Fold a [a]
    """  #207 (line in Coconut source)
    return Fold(lambda acc, x: (*acc, x)[-n:] if n > 0 else (), (), _list)  #208 (line in Coconut source)


#: null :: Fold a Bool
if not TYPE_CHECKING: _coconut_lazy_annotate_def(lastN)  #204 (line in Coconut source)


null: Fold[T.Any, bool] = Fold(lambda _, _x: False, True, ident)  #212 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #212 (line in Coconut source)

#: length :: Fold a Int
length: Fold[T.Any, int] = Fold(lambda n, _: n + 1, 0, ident)  #215 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #215 (line in Coconut source)

genericLength = length  #217 (line in Coconut source)

#: and :: Fold Bool Bool
and_: Fold[bool, bool] = Fold(lambda x, y: x and y, True, ident)  #220 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #220 (line in Coconut source)

#: or :: Fold Bool Bool
or_: Fold[bool, bool] = Fold(lambda x, y: x or y, False, ident)  #223 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #223 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #226 (line in Coconut source)

def all(pred: _coconut.typing.Callable[[_coconut_typevar_A_6], bool]) -> Fold[_coconut_typevar_A_6, bool]:  #226 (line in Coconut source)
    """
    all :: (a -> Bool) -> Fold a Bool
    """  #229 (line in Coconut source)
    return Fold(lambda ok, x: ok and pred(x), True, ident)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #226 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #233 (line in Coconut source)

def any(pred: _coconut.typing.Callable[[_coconut_typevar_A_7], bool]) -> Fold[_coconut_typevar_A_7, bool]:  #233 (line in Coconut source)
    """
    any :: (a -> Bool) -> Fold a Bool
    """  #236 (line in Coconut source)
    return Fold(lambda ok, x: ok or pred(x), False, ident)  #237 (line in Coconut source)


#: sum :: Num a => Fold a a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #233 (line in Coconut source)


sum: Fold[T.Any, T.Any] = Fold((_coconut.operator.add), 0, ident)  #241 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #241 (line in Coconut source)

#: product :: Num a => Fold a a
product: Fold[T.Any, T.Any] = Fold((_coconut.operator.mul), 1, ident)  #244 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #244 (line in Coconut source)


@_coconut_match_params('1 _coconut_match_arg_0, x')  #247 (line in Coconut source)
def _next_mean(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #247 (line in Coconut source)
    if TYPE_CHECKING:  #247 (line in Coconut source)
        _coconut_match_set_name_n = _coconut_sentinel  #247 (line in Coconut source)
        _coconut_match_set_name_m = _coconut_sentinel  #247 (line in Coconut source)
        _coconut_match_set_name_s = _coconut_sentinel  #247 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #247 (line in Coconut source)
        n = _coconut_sentinel  #247 (line in Coconut source)
        m = _coconut_sentinel  #247 (line in Coconut source)
        s = _coconut_sentinel  #247 (line in Coconut source)
        x = _coconut_sentinel  #247 (line in Coconut source)
    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #247 (line in Coconut source)

    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #247 (line in Coconut source)
    if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs))):  #247 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _next_mean((n, m, s), x)', _coconut_match_args, _coconut_match_kwargs)  #247 (line in Coconut source)
    _coconut_match_temp_6 = _coconut_match_args[0]  #247 (line in Coconut source)
    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #247 (line in Coconut source)
    if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 3)):  #247 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _next_mean((n, m, s), x)', _coconut_match_args, _coconut_match_kwargs)  #247 (line in Coconut source)
    _coconut_match_set_name_n = _coconut_match_temp_6[0]  #247 (line in Coconut source)
    _coconut_match_set_name_m = _coconut_match_temp_6[1]  #247 (line in Coconut source)
    _coconut_match_set_name_s = _coconut_match_temp_6[2]  #247 (line in Coconut source)
    _coconut_match_set_name_x = _coconut_match_temp_7  #247 (line in Coconut source)
    if _coconut_match_kwargs:  #247 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _next_mean((n, m, s), x)', _coconut_match_args, _coconut_match_kwargs)  #247 (line in Coconut source)
    n = _coconut_match_set_name_n  #247 (line in Coconut source)
    m = _coconut_match_set_name_m  #247 (line in Coconut source)
    s = _coconut_match_set_name_s  #247 (line in Coconut source)
    x = _coconut_match_set_name_x  #247 (line in Coconut source)
    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #247 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def _next_mean((n, m, s), x)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #247 (line in Coconut source)

    _coconut_where_d_0 = x - m  #248 (line in Coconut source)


    #: mean :: Fractional a => Fold a a
    #: -- the numerically stable mean (0 if there are no elements)
    return (n + 1, m + _coconut_where_d_0 / (n + 1), s + _coconut_where_d_0 * _coconut_where_d_0 * n / (n + 1))  #247 (line in Coconut source)

if TYPE_CHECKING:  #247 (line in Coconut source)
    @_coconut_match_signature(_next_mean)  # type: ignore  #247 (line in Coconut source)
    def _next_mean(_coconut_match_arg_0: _coconut.typing.Any, /, x: _coconut.typing.Any): ...  #247 (line in Coconut source)


mean: Fold[T.Any, T.Any] = Fold(_next_mean, (0, 0, 0), _coconut.operator.itemgetter((1)))  #253 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #253 (line in Coconut source)

#: variance :: Fractional a => Fold a a
#: -- the population variance
if TYPE_CHECKING:  #257 (line in Coconut source)
    _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([(s / n if n else 0) for [n, _coconut_wildcard, s] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #258 (line in Coconut source)
else:  #257 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #257 (line in Coconut source)
    def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #257 (line in Coconut source)
        if TYPE_CHECKING:  #257 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #257 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #257 (line in Coconut source)
            n = _coconut_sentinel  #257 (line in Coconut source)
            s = _coconut_sentinel  #257 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #258 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #257 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #257 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((n, _, s))', _coconut_match_args, _coconut_match_kwargs)  #257 (line in Coconut source)
        _coconut_match_temp_8 = _coconut_match_args[0]  #257 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 3)):  #257 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((n, _, s))', _coconut_match_args, _coconut_match_kwargs)  #257 (line in Coconut source)
        _coconut_match_set_name_n = _coconut_match_temp_8[0]  #257 (line in Coconut source)
        _coconut_match_set_name_s = _coconut_match_temp_8[2]  #257 (line in Coconut source)
        if _coconut_match_kwargs:  #257 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((n, _, s))', _coconut_match_args, _coconut_match_kwargs)  #257 (line in Coconut source)
        n = _coconut_match_set_name_n  #257 (line in Coconut source)
        s = _coconut_match_set_name_s  #257 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #257 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((n, _, s))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #257 (line in Coconut source)
        return s / n if n else 0  #258 (line in Coconut source)

variance: Fold[T.Any, T.Any] = Fold(  #257 (line in Coconut source)
    _next_mean, (0, 0, 0), (((lambda _coconut_lambda_arg_0: ([(s / n if n else 0) for [n, _coconut_wildcard, s] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5)))  #258 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #257 (line in Coconut source)

#: std :: Floating a => Fold a a
#: -- the population standard deviation
std: Fold[T.Any, float] = Fold(variance.step, variance.begin, _coconut_base_compose(variance.done, (_sqrt, 0, False)))  #263 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #263 (line in Coconut source)

#: maximum :: Ord a => Fold a (Maybe a)
maximum: Fold[T.Any, Maybe[T.Any]] = _Fold1(max)  #266 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #266 (line in Coconut source)

#: minimum :: Ord a => Fold a (Maybe a)
minimum: Fold[T.Any, Maybe[T.Any]] = _Fold1(min)  #269 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #269 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def maximumBy(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> Fold[T.Any, Maybe[T.Any]]:  #272 (line in Coconut source)
    """
    maximumBy :: (a -> a -> Ordering) -> Fold a (Maybe a)
    -- the last one, if there are several
    """  #276 (line in Coconut source)
    return _coconut_tail_call_of(_Fold1)(lambda x, y: x if cmp(x, y) == gt else y)  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumBy)  #272 (line in Coconut source)


@_coconut_tco  #280 (line in Coconut source)
def minimumBy(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> Fold[T.Any, Maybe[T.Any]]:  #280 (line in Coconut source)
    """
    minimumBy :: (a -> a -> Ordering) -> Fold a (Maybe a)
    -- the first one, if there are several
    """  #284 (line in Coconut source)
    return _coconut_tail_call_of(_Fold1)(lambda x, y: y if cmp(x, y) == gt else x)  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumBy)  #280 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def elem(x: T.Any) -> Fold[T.Any, bool]:  #288 (line in Coconut source)
    """
    elem :: Eq a => a -> Fold a Bool
    """  #291 (line in Coconut source)
    return _coconut_tail_call_of(any)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #288 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def notElem(x: T.Any) -> Fold[T.Any, bool]:  #295 (line in Coconut source)
    """
    notElem :: Eq a => a -> Fold a Bool
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of(all)((_coconut_complex_partial(_coconut.operator.ne, {1: x}, 2, ())))  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem)  #295 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #302 (line in Coconut source)

def find(pred: _coconut.typing.Callable[[_coconut_typevar_A_8], bool]) -> Fold[_coconut_typevar_A_8, Maybe[_coconut_typevar_A_8]]:  #302 (line in Coconut source)
    """
    find :: (a -> Bool) -> Fold a (Maybe a)
    """  #305 (line in Coconut source)
    return Fold(lambda m, x: Just(x) if not (isinstance)(m, Just) and pred(x) else m, nothing, ident)  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #302 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def lookup(key: T.Any) -> Fold[(_coconut.typing.Tuple[T.Any, T.Any]), Maybe[T.Any]]:  #309 (line in Coconut source)
    """
    lookup :: Eq a => a -> Fold (a, b) (Maybe b)
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(fmap, _coconut.operator.itemgetter((1))), find(_coconut_base_compose((_coconut.operator.itemgetter((0))), ((_coconut_complex_partial(_coconut.operator.eq, {1: key}, 2, ())), 0, False))))  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #309 (line in Coconut source)


def findIndex(pred: _coconut.typing.Callable[[T.Any], bool]) -> Fold[T.Any, Maybe[int]]:  #316 (line in Coconut source)
    """
    findIndex :: (a -> Bool) -> Fold a (Maybe Int)
    """  #319 (line in Coconut source)
    if TYPE_CHECKING:  #320 (line in Coconut source)
        _coconut_lambda_6 = (lambda _coconut_lambda_arg_0, x: ([((  #322 (line in Coconut source)
                    i + 1, Just(i) if not (isinstance)(m, Just) and pred(x) else m)) for  #323 (line in Coconut source)
                [i, m] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #322 (line in Coconut source)
    else:  #320 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0, x')  #320 (line in Coconut source)
        def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #320 (line in Coconut source)
            if TYPE_CHECKING:  #320 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #320 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #320 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #320 (line in Coconut source)
                i = _coconut_sentinel  #320 (line in Coconut source)
                m = _coconut_sentinel  #320 (line in Coconut source)
                x = _coconut_sentinel  #320 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #320 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #320 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs))):  #320 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, m), x)', _coconut_match_args, _coconut_match_kwargs)  #320 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_args[0]  #320 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #320 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 2)):  #320 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, m), x)', _coconut_match_args, _coconut_match_kwargs)  #320 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_9[0]  #320 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_match_temp_9[1]  #320 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_10  #320 (line in Coconut source)
            if _coconut_match_kwargs:  #320 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, m), x)', _coconut_match_args, _coconut_match_kwargs)  #320 (line in Coconut source)
            i = _coconut_match_set_name_i  #320 (line in Coconut source)
            m = _coconut_match_set_name_m  #320 (line in Coconut source)
            x = _coconut_match_set_name_x  #320 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #320 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, m), x)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #320 (line in Coconut source)
            return (i + 1, Just(i) if not (isinstance)(m, Just) and pred(x) else m)  #323 (line in Coconut source)

    return Fold((  #320 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0, x: ([((  #322 (line in Coconut source)
                i + 1, Just(i) if not (isinstance)(m, Just) and pred(x) else m)) for  #323 (line in Coconut source)
            [i, m] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6)),  #322 (line in Coconut source)
        (0, nothing), _coconut.operator.itemgetter((1)))  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #316 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def elemIndex(x: T.Any) -> Fold[T.Any, Maybe[int]]:  #331 (line in Coconut source)
    """
    elemIndex :: Eq a => a -> Fold a (Maybe Int)
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of(findIndex)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())))  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndex)  #331 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def index(i: int) -> Fold[T.Any, Maybe[T.Any]]:  #338 (line in Coconut source)
    """
    index :: Int -> Fold a (Maybe a)
    """  #341 (line in Coconut source)
    return _coconut_tail_call_of(drop)(i, head)  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #338 (line in Coconut source)


genericIndex = index  #345 (line in Coconut source)

#: list :: Fold a [a]
list: Fold[T.Any, T.List[T.Any]] = Fold(_push, (), _pushed)  #348 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #348 (line in Coconut source)

#: revList :: Fold a [a]
revList: Fold[T.Any, T.List[T.Any]] = (fmap)(_coconut.operator.itemgetter((_coconut.slice(None, None, -1))), list)  #351 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #351 (line in Coconut source)

#: nub :: Ord a => Fold a [a]
nub: Fold[T.Any, T.List[T.Any]] = (fmap)(_coconut_base_compose(dict.fromkeys, (_list, 0, False)), list)  #354 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #354 (line in Coconut source)

#: eqNub :: Eq a => Fold a [a]
#: -- nub for elements that aren't hashable
eqNub: Fold[T.Any, T.List[T.Any]] = Fold(  #358 (line in Coconut source)
    lambda acc, x: acc if x in acc else (*acc, x), (), _list)  #359 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #358 (line in Coconut source)

#: set :: Ord a => Fold a (Set a)
set: Fold[T.Any, T.FrozenSet[T.Any]] = (fmap)(frozenset, list)  #363 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #363 (line in Coconut source)

hashSet = set  #365 (line in Coconut source)

#: map :: Ord a => Fold (a, b) (Map a b)
map: Fold[T.Any, T.Any] = (fmap)(_dict, list)  #368 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #368 (line in Coconut source)

hashMap = map  #370 (line in Coconut source)

#: vector :: Fold a (Vector a)
vector: Fold[T.Any, T.Tuple[T.Any, ...]] = (fmap)(tuple, list)  #373 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #373 (line in Coconut source)


@_coconut_tco  #376 (line in Coconut source)
def groupBy(  #376 (line in Coconut source)
    key: _coconut.typing.Callable[[T.Any], T.Any],  #377 (line in Coconut source)
    f: Fold[T.Any, T.Any]  #378 (line in Coconut source)
    ) -> Fold[T.Any, T.Mapping[T.Any, T.Any]]:  #379 (line in Coconut source)
    """
    groupBy :: Ord k => (a -> k) -> Fold a b -> Fold a (Map k b)
    -- runs f on the elements with each key
    """  #383 (line in Coconut source)
    return _coconut_tail_call_of(premap)(lambda x: (key(x), x), foldByKeyMap(f))  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #376 (line in Coconut source)


@_coconut_tco  #387 (line in Coconut source)
def foldByKeyMap(f: Fold[T.Any, T.Any]) -> Fold[T.Any, T.Any]:  #387 (line in Coconut source)
    """
    foldByKeyMap :: Ord k => Fold a b -> Fold (k, a) (Map k b)
    -- runs f on the values with each key
    """  #391 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #392 (line in Coconut source)
        lambda pairs:  #393 (line in Coconut source)
            _coconut_frozendict({key: fold(f, vals)  #394 (line in Coconut source)
            for key, vals in collectby(_coconut.operator.itemgetter((0)), pairs, value_func=_coconut.operator.itemgetter((1))).items()}), list)  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldByKeyMap)  #387 (line in Coconut source)


foldByKeyHashMap = foldByKeyMap  #400 (line in Coconut source)


# Folds with effects:


def mapM_(func: _coconut.typing.Callable[[T.Any], T.Any]) -> FoldM[T.Any, Unit]:  #406 (line in Coconut source)
    """
    mapM_ :: Monad m => (a -> m ()) -> FoldM m a ()
    """  #409 (line in Coconut source)
    return FoldM(lambda _, x: func(x), pure(()), lambda _: pure(()))  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM_)  #406 (line in Coconut source)


def sink(func: _coconut.typing.Callable[[T.Any], T.Any]) -> FoldM[T.Any, T.Any]:  #413 (line in Coconut source)
    """
    sink :: (Monoid w, Monad m) => (a -> m w) -> FoldM m a w
    """  #416 (line in Coconut source)
    return FoldM(lambda acc, x: (fmap)(lambda w: (mappend)(acc, w), func(x)), pure(mempty), pure)  #417 (line in Coconut source)


#: random :: FoldM IO a (Maybe a)
#: -- a random element, each being equally likely
if not TYPE_CHECKING: _coconut_lazy_annotate_def(sink)  #413 (line in Coconut source)


if TYPE_CHECKING:  #422 (line in Coconut source)
    _coconut_lambda_7 = (lambda _coconut_lambda_arg_0, x: ([((fmap)(  #424 (line in Coconut source)
                lambda i: (n + 1, Just(x) if i == 0 else m),  #425 (line in Coconut source)
            randomRIO((0, n)))) for [n, m] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #424 (line in Coconut source)
else:  #422 (line in Coconut source)
    @_coconut_tco  #422 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0, x')  #422 (line in Coconut source)
    def _coconut_lambda_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #422 (line in Coconut source)
        if TYPE_CHECKING:  #422 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #422 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #422 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #422 (line in Coconut source)
            n = _coconut_sentinel  #422 (line in Coconut source)
            m = _coconut_sentinel  #422 (line in Coconut source)
            x = _coconut_sentinel  #422 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #422 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #422 (line in Coconut source)
        if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs))):  #422 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((n, m), x)', _coconut_match_args, _coconut_match_kwargs)  #422 (line in Coconut source)
        _coconut_match_temp_11 = _coconut_match_args[0]  #422 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #422 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2)):  #422 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((n, m), x)', _coconut_match_args, _coconut_match_kwargs)  #422 (line in Coconut source)
        _coconut_match_set_name_n = _coconut_match_temp_11[0]  #422 (line in Coconut source)
        _coconut_match_set_name_m = _coconut_match_temp_11[1]  #422 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_12  #422 (line in Coconut source)
        if _coconut_match_kwargs:  #422 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((n, m), x)', _coconut_match_args, _coconut_match_kwargs)  #422 (line in Coconut source)
        n = _coconut_match_set_name_n  #422 (line in Coconut source)
        m = _coconut_match_set_name_m  #422 (line in Coconut source)
        x = _coconut_match_set_name_x  #422 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #422 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((n, m), x)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #422 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #424 (line in Coconut source)
                    lambda i: (n + 1, Just(x) if i == 0 else m),  #425 (line in Coconut source)
                randomRIO((0, n)))  #424 (line in Coconut source)

if TYPE_CHECKING:  #422 (line in Coconut source)
    _coconut_lambda_8 = (lambda _coconut_lambda_arg_0: ([(IO.__pure__(m)) for [_coconut_wildcard, m] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #429 (line in Coconut source)
else:  #422 (line in Coconut source)
    @_coconut_tco  #422 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #422 (line in Coconut source)
    def _coconut_lambda_8(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #422 (line in Coconut source)
        if TYPE_CHECKING:  #422 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #422 (line in Coconut source)
            m = _coconut_sentinel  #422 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #429 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #422 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #422 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((_, m))', _coconut_match_args, _coconut_match_kwargs)  #422 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_match_args[0]  #422 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) == 2)):  #422 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((_, m))', _coconut_match_args, _coconut_match_kwargs)  #422 (line in Coconut source)
        _coconut_match_set_name_m = _coconut_match_temp_13[1]  #422 (line in Coconut source)
        if _coconut_match_kwargs:  #422 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((_, m))', _coconut_match_args, _coconut_match_kwargs)  #422 (line in Coconut source)
        m = _coconut_match_set_name_m  #422 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #422 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, m))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #422 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(m)  #429 (line in Coconut source)

random: FoldM[T.Any, Maybe[T.Any]] = FoldM((  #422 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0, x: ([((fmap)(  #424 (line in Coconut source)
            lambda i: (n + 1, Just(x) if i == 0 else m),  #425 (line in Coconut source)
        randomRIO((0, n)))) for [n, m] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_7)),  #424 (line in Coconut source)
    pure((0, nothing)),  #428 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0: ([(IO.__pure__(m)) for [_coconut_wildcard, m] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_8)))  #429 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #422 (line in Coconut source)


def randomN(n: int) -> FoldM[T.Any, Maybe[T.List[T.Any]]]:  #433 (line in Coconut source)
    """
    randomN :: Vector v a => Int -> FoldM IO a (Maybe (v a))
    -- n random elements (reservoir sampling), if there are that many
    """  #437 (line in Coconut source)
    @_coconut_tco  #438 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0, x')  #438 (line in Coconut source)
    def _coconut_where_step_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #438 (line in Coconut source)
        if TYPE_CHECKING:  #447 (line in Coconut source)
            _coconut_match_set_name_seen = _coconut_sentinel  #447 (line in Coconut source)
            _coconut_match_set_name_kept = _coconut_sentinel  #447 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #447 (line in Coconut source)
            seen = _coconut_sentinel  #447 (line in Coconut source)
            kept = _coconut_sentinel  #447 (line in Coconut source)
            x = _coconut_sentinel  #447 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #447 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #447 (line in Coconut source)
        if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs))):  #447 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((seen, kept), x)', _coconut_match_args, _coconut_match_kwargs)  #447 (line in Coconut source)
        _coconut_match_temp_14 = _coconut_match_args[0]  #447 (line in Coconut source)
        _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #447 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_14) == 2)):  #447 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((seen, kept), x)', _coconut_match_args, _coconut_match_kwargs)  #447 (line in Coconut source)
        _coconut_match_set_name_seen = _coconut_match_temp_14[0]  #447 (line in Coconut source)
        _coconut_match_set_name_kept = _coconut_match_temp_14[1]  #447 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_15  #447 (line in Coconut source)
        if _coconut_match_kwargs:  #447 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((seen, kept), x)', _coconut_match_args, _coconut_match_kwargs)  #447 (line in Coconut source)
        seen = _coconut_match_set_name_seen  #447 (line in Coconut source)
        kept = _coconut_match_set_name_kept  #447 (line in Coconut source)
        x = _coconut_match_set_name_x  #447 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #447 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def step((seen, kept), x)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #447 (line in Coconut source)

        if seen < n:  #448 (line in Coconut source)
            return _coconut_tail_call_of(pure)((seen + 1, (*kept, x)))  #448 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #449 (line in Coconut source)
                lambda i: (seen + 1, (*kept[:i], x, *kept[i + 1:]) if i < n else kept),  #450 (line in Coconut source)
            randomRIO((0, seen)))  #449 (line in Coconut source)


    # Working with folds:


    if TYPE_CHECKING:  #447 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_step_0)  # type: ignore  #447 (line in Coconut source)
        def _coconut_where_step_0(_coconut_match_arg_0: _coconut.typing.Any, /, x: _coconut.typing.Any): ...  #447 (line in Coconut source)


    if TYPE_CHECKING:  #438 (line in Coconut source)
        _coconut_lambda_9 = (lambda _coconut_lambda_arg_0: ([(IO.__pure__(  #442 (line in Coconut source)
                    Just(_list(chosen)) if len(chosen) == n else nothing)) for  #443 (line in Coconut source)
                [_coconut_wildcard, chosen] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #442 (line in Coconut source)
    else:  #438 (line in Coconut source)
        @_coconut_tco  #438 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #438 (line in Coconut source)
        def _coconut_lambda_9(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #438 (line in Coconut source)
            if TYPE_CHECKING:  #438 (line in Coconut source)
                _coconut_match_set_name_chosen = _coconut_sentinel  #438 (line in Coconut source)
                chosen = _coconut_sentinel  #438 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #442 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #438 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #438 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, chosen))', _coconut_match_args, _coconut_match_kwargs)  #438 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_args[0]  #438 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 2)):  #438 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, chosen))', _coconut_match_args, _coconut_match_kwargs)  #438 (line in Coconut source)
            _coconut_match_set_name_chosen = _coconut_match_temp_16[1]  #438 (line in Coconut source)
            if _coconut_match_kwargs:  #438 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, chosen))', _coconut_match_args, _coconut_match_kwargs)  #438 (line in Coconut source)
            chosen = _coconut_match_set_name_chosen  #438 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #438 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, chosen))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #438 (line in Coconut source)
            return _coconut_tail_call_of(IO.__pure__)(  #442 (line in Coconut source)
                        Just(_list(chosen)) if len(chosen) == n else nothing)  #443 (line in Coconut source)

    return FoldM(  #438 (line in Coconut source)
        _coconut_where_step_0,  #439 (line in Coconut source)
        pure((0, ())), (  #440 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0: ([(IO.__pure__(  #442 (line in Coconut source)
                Just(_list(chosen)) if len(chosen) == n else nothing)) for  #443 (line in Coconut source)
            [_coconut_wildcard, chosen] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_9)))  #442 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomN)  #433 (line in Coconut source)


@_coconut_tco  #458 (line in Coconut source)
def purely(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], f: Fold[T.Any, T.Any]) -> T.Any:  #458 (line in Coconut source)
    """
    purely :: (forall x. (x -> a -> x) -> x -> (x -> b) -> r) -> Fold a b -> r
    -- for functions that take the parts of a fold:
    --  purely((*parts) => Pipes.Prelude.fold(*parts, producer), L.sum)
    """  #463 (line in Coconut source)
    return _coconut_tail_call_of(func)(f.step, f.begin, f.done)  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(purely)  #458 (line in Coconut source)


@_coconut_tco  #467 (line in Coconut source)
def purely_(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], f: Fold[T.Any, T.Any]) -> T.Any:  #467 (line in Coconut source)
    """
    purely_ :: (forall x. (x -> a -> x) -> x -> x) -> Fold a b -> b
    """  #470 (line in Coconut source)
    return _coconut_tail_call_of(f.done)(func(f.step, f.begin))  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(purely_)  #467 (line in Coconut source)


@_coconut_tco  #474 (line in Coconut source)
def impurely(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], f: FoldM[T.Any, T.Any]) -> T.Any:  #474 (line in Coconut source)
    """
    impurely :: (forall x. (x -> a -> m x) -> m x -> (x -> m b) -> r) -> FoldM m a b -> r
    """  #477 (line in Coconut source)
    return _coconut_tail_call_of(func)(f.step, f.begin, f.done)  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(impurely)  #474 (line in Coconut source)


@_coconut_tco  #481 (line in Coconut source)
def impurely_(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], f: FoldM[T.Any, T.Any]) -> T.Any:  #481 (line in Coconut source)
    """
    impurely_ :: Monad m => (forall x. (x -> a -> m x) -> m x -> m x) -> FoldM m a b -> m b
    """  #484 (line in Coconut source)
    return _coconut_tail_call_of((bind))(func(f.step, f.begin), f.done)  #485 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(impurely_)  #481 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #488 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #488 (line in Coconut source)

def generalize(f: Fold[_coconut_typevar_A_9, _coconut_typevar_B_4]) -> FoldM[_coconut_typevar_A_9, _coconut_typevar_B_4]:  #488 (line in Coconut source)
    """
    generalize :: Monad m => Fold a b -> FoldM m a b
    """  #491 (line in Coconut source)
    return FoldM(_coconut_base_compose(f.step, (pure, 0, False)), pure(f.begin), _coconut_base_compose(f.done, (pure, 0, False)))  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generalize)  #488 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #495 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #495 (line in Coconut source)

def simplify(f: FoldM[_coconut_typevar_A_10, _coconut_typevar_B_5]) -> Fold[_coconut_typevar_A_10, _coconut_typevar_B_5]:  #495 (line in Coconut source)
    """
    simplify :: FoldM Identity a b -> Fold a b
    """  #498 (line in Coconut source)
    return Fold(_coconut_base_compose(f.step, (_identity, 0, False)), _identity(f.begin), _coconut_base_compose(f.done, (_identity, 0, False)))  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simplify)  #495 (line in Coconut source)


@_coconut_tco  #502 (line in Coconut source)
def _identity(m: T.Any) -> T.Any:  #502 (line in Coconut source)
    if (isinstance)(m, Identity):  #502 (line in Coconut source)
        return _coconut_tail_call_of(runIdentity)(m)  #502 (line in Coconut source)
    return m.val  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_identity)  #502 (line in Coconut source)


def hoists(func: _coconut.typing.Callable[[T.Any], T.Any], f: FoldM[T.Any, T.Any]) -> FoldM[T.Any, T.Any]:  #505 (line in Coconut source)
    """
    hoists :: (forall x. m x -> n x) -> FoldM m a b -> FoldM n a b
    """  #508 (line in Coconut source)
    return FoldM(_coconut_base_compose(f.step, (func, 0, False)), func(f.begin), _coconut_base_compose(f.done, (func, 0, False)))  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoists)  #505 (line in Coconut source)


@_coconut_tco  #512 (line in Coconut source)
def lifts(f: FoldM[T.Any, T.Any]) -> FoldM[T.Any, T.Any]:  #512 (line in Coconut source)
    """
    lifts :: (Monad m, MonadTrans t) => FoldM m a b -> FoldM (t m) a b
    """  #515 (line in Coconut source)
    return _coconut_tail_call_of(hoists)(lift, f)  #516 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lifts)  #512 (line in Coconut source)


def duplicateM(f: FoldM[T.Any, T.Any]) -> FoldM[T.Any, T.Any]:  #519 (line in Coconut source)
    """
    duplicateM :: Applicative m => FoldM m a b -> FoldM m a (FoldM m a b)
    -- a fold that gives a fold to go on with
    """  #523 (line in Coconut source)
    return FoldM(f.step, f.begin, lambda x: pure(FoldM(f.step, pure(x), f.done)))  #524 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(duplicateM)  #519 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #527 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #527 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #527 (line in Coconut source)

def premap(func: _coconut.typing.Callable[[_coconut_typevar_A_11], _coconut_typevar_B_6], f: Fold[_coconut_typevar_B_6, _coconut_typevar_R_0]) -> Fold[_coconut_typevar_A_11, _coconut_typevar_R_0]:  #527 (line in Coconut source)
    """
    premap :: (a -> b) -> Fold b r -> Fold a r
    -- fold(premap(func, f), xs) == fold(f, map(func, xs))
    """  #531 (line in Coconut source)
    return Fold(lambda acc, x: f.step(acc, func(x)), f.begin, f.done)  #532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(premap)  #527 (line in Coconut source)


def premapM(func: _coconut.typing.Callable[[T.Any], T.Any], f: FoldM[T.Any, T.Any]) -> FoldM[T.Any, T.Any]:  #535 (line in Coconut source)
    """
    premapM :: Monad m => (a -> m b) -> FoldM m b r -> FoldM m a r
    """  #538 (line in Coconut source)
    return FoldM(lambda acc, x: (bind)(func(x), _coconut_partial(f.step, acc)), f.begin, f.done)  #539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(premapM)  #535 (line in Coconut source)


def postmapM(func: _coconut.typing.Callable[[T.Any], T.Any], f: FoldM[T.Any, T.Any]) -> FoldM[T.Any, T.Any]:  #542 (line in Coconut source)
    """
    postmapM :: Monad m => (a -> m r) -> FoldM m x a -> FoldM m x r
    """  #545 (line in Coconut source)
    return FoldM(f.step, f.begin, lambda x: (bind)(f.done(x), func))  #546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postmapM)  #542 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #549 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #549 (line in Coconut source)

def prefilter(pred: _coconut.typing.Callable[[_coconut_typevar_A_12], bool], f: Fold[_coconut_typevar_A_12, _coconut_typevar_R_1]) -> Fold[_coconut_typevar_A_12, _coconut_typevar_R_1]:  #549 (line in Coconut source)
    """
    prefilter :: (a -> Bool) -> Fold a r -> Fold a r
    """  #552 (line in Coconut source)
    return Fold(lambda acc, x: f.step(acc, x) if pred(x) else acc, f.begin, f.done)  #553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prefilter)  #549 (line in Coconut source)


def prefilterM(pred: _coconut.typing.Callable[[T.Any], T.Any], f: FoldM[T.Any, T.Any]) -> FoldM[T.Any, T.Any]:  #556 (line in Coconut source)
    """
    prefilterM :: Monad m => (a -> m Bool) -> FoldM m a r -> FoldM m a r
    """  #559 (line in Coconut source)
    return FoldM(  #560 (line in Coconut source)
        lambda acc, x: (bind)(pred(x), (lambda ok: f.step(acc, x) if ok else pure(acc))),  #561 (line in Coconut source)
        f.begin,  #562 (line in Coconut source)
        f.done)  #563 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prefilterM)  #556 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #567 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #567 (line in Coconut source)

def predropWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_13], bool], f: Fold[_coconut_typevar_A_13, _coconut_typevar_R_2]) -> Fold[_coconut_typevar_A_13, _coconut_typevar_R_2]:  #567 (line in Coconut source)
    """
    predropWhile :: (a -> Bool) -> Fold a r -> Fold a r
    -- ignores elements until one doesn't satisfy pred
    """  #571 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0, x')  #572 (line in Coconut source)
    def _coconut_where_step_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #572 (line in Coconut source)
        if TYPE_CHECKING:  #573 (line in Coconut source)
            _coconut_match_set_name_dropping = _coconut_sentinel  #573 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_sentinel  #573 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #573 (line in Coconut source)
            dropping = _coconut_sentinel  #573 (line in Coconut source)
            acc = _coconut_sentinel  #573 (line in Coconut source)
            x = _coconut_sentinel  #573 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #573 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #573 (line in Coconut source)
        if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs))):  #573 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((dropping, acc), x)', _coconut_match_args, _coconut_match_kwargs)  #573 (line in Coconut source)
        _coconut_match_temp_17 = _coconut_match_args[0]  #573 (line in Coconut source)
        _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #573 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 2)):  #573 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((dropping, acc), x)', _coconut_match_args, _coconut_match_kwargs)  #573 (line in Coconut source)
        _coconut_match_set_name_dropping = _coconut_match_temp_17[0]  #573 (line in Coconut source)
        _coconut_match_set_name_acc = _coconut_match_temp_17[1]  #573 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_18  #573 (line in Coconut source)
        if _coconut_match_kwargs:  #573 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((dropping, acc), x)', _coconut_match_args, _coconut_match_kwargs)  #573 (line in Coconut source)
        dropping = _coconut_match_set_name_dropping  #573 (line in Coconut source)
        acc = _coconut_match_set_name_acc  #573 (line in Coconut source)
        x = _coconut_match_set_name_x  #573 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #573 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def step((dropping, acc), x)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #573 (line in Coconut source)

        return ((True, acc) if dropping and pred(x) else (False, f.step(acc, x)))  #574 (line in Coconut source)


    if TYPE_CHECKING:  #573 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_step_1)  # type: ignore  #573 (line in Coconut source)
        def _coconut_where_step_1(_coconut_match_arg_0: _coconut.typing.Any, /, x: _coconut.typing.Any): ...  #574 (line in Coconut source)


    if TYPE_CHECKING:  #572 (line in Coconut source)
        _coconut_lambda_10 = (lambda _coconut_lambda_arg_0: ([(f.done(acc)) for [_coconut_wildcard, acc] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #572 (line in Coconut source)
    else:  #572 (line in Coconut source)
        @_coconut_tco  #572 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #572 (line in Coconut source)
        def _coconut_lambda_10(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #572 (line in Coconut source)
            if TYPE_CHECKING:  #572 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #572 (line in Coconut source)
                acc = _coconut_sentinel  #572 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #572 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #572 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #572 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, acc))', _coconut_match_args, _coconut_match_kwargs)  #572 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_match_args[0]  #572 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_19) == 2)):  #572 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, acc))', _coconut_match_args, _coconut_match_kwargs)  #572 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_match_temp_19[1]  #572 (line in Coconut source)
            if _coconut_match_kwargs:  #572 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, acc))', _coconut_match_args, _coconut_match_kwargs)  #572 (line in Coconut source)
            acc = _coconut_match_set_name_acc  #572 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #572 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, acc))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #572 (line in Coconut source)
            return _coconut_tail_call_of(f.done)(acc)  #572 (line in Coconut source)

    return Fold(_coconut_where_step_1, (True, f.begin), (((lambda _coconut_lambda_arg_0: ([(f.done(acc)) for [_coconut_wildcard, acc] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_10)))  #572 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(predropWhile)  #567 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #578 (line in Coconut source)
_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #578 (line in Coconut source)

def drop(n: int, f: Fold[_coconut_typevar_A_14, _coconut_typevar_R_3]) -> Fold[_coconut_typevar_A_14, _coconut_typevar_R_3]:  #578 (line in Coconut source)
    """
    drop :: Natural -> Fold a b -> Fold a b
    -- ignores the first n elements
    """  #582 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0, x')  #583 (line in Coconut source)
    def _coconut_where_step_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #583 (line in Coconut source)
        if TYPE_CHECKING:  #584 (line in Coconut source)
            _coconut_match_set_name_left = _coconut_sentinel  #584 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_sentinel  #584 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #584 (line in Coconut source)
            left = _coconut_sentinel  #584 (line in Coconut source)
            acc = _coconut_sentinel  #584 (line in Coconut source)
            x = _coconut_sentinel  #584 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #584 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #584 (line in Coconut source)
        if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs))):  #584 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((left, acc), x)', _coconut_match_args, _coconut_match_kwargs)  #584 (line in Coconut source)
        _coconut_match_temp_20 = _coconut_match_args[0]  #584 (line in Coconut source)
        _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #584 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 2)):  #584 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((left, acc), x)', _coconut_match_args, _coconut_match_kwargs)  #584 (line in Coconut source)
        _coconut_match_set_name_left = _coconut_match_temp_20[0]  #584 (line in Coconut source)
        _coconut_match_set_name_acc = _coconut_match_temp_20[1]  #584 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_21  #584 (line in Coconut source)
        if _coconut_match_kwargs:  #584 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((left, acc), x)', _coconut_match_args, _coconut_match_kwargs)  #584 (line in Coconut source)
        left = _coconut_match_set_name_left  #584 (line in Coconut source)
        acc = _coconut_match_set_name_acc  #584 (line in Coconut source)
        x = _coconut_match_set_name_x  #584 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #584 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def step((left, acc), x)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #584 (line in Coconut source)

        return (left - 1, acc) if left > 0 else (0, f.step(acc, x))  #584 (line in Coconut source)


    if TYPE_CHECKING:  #584 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_step_2)  # type: ignore  #584 (line in Coconut source)
        def _coconut_where_step_2(_coconut_match_arg_0: _coconut.typing.Any, /, x: _coconut.typing.Any): ...  #584 (line in Coconut source)


    if TYPE_CHECKING:  #583 (line in Coconut source)
        _coconut_lambda_11 = (lambda _coconut_lambda_arg_0: ([(f.done(acc)) for [_coconut_wildcard, acc] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #583 (line in Coconut source)
    else:  #583 (line in Coconut source)
        @_coconut_tco  #583 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #583 (line in Coconut source)
        def _coconut_lambda_11(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #583 (line in Coconut source)
            if TYPE_CHECKING:  #583 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #583 (line in Coconut source)
                acc = _coconut_sentinel  #583 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #583 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #583 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #583 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, acc))', _coconut_match_args, _coconut_match_kwargs)  #583 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_args[0]  #583 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_22) == 2)):  #583 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, acc))', _coconut_match_args, _coconut_match_kwargs)  #583 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_match_temp_22[1]  #583 (line in Coconut source)
            if _coconut_match_kwargs:  #583 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, acc))', _coconut_match_args, _coconut_match_kwargs)  #583 (line in Coconut source)
            acc = _coconut_match_set_name_acc  #583 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #583 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, acc))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #583 (line in Coconut source)
            return _coconut_tail_call_of(f.done)(acc)  #583 (line in Coconut source)

    return Fold(_coconut_where_step_2, (n, f.begin), (((lambda _coconut_lambda_arg_0: ([(f.done(acc)) for [_coconut_wildcard, acc] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_11)))  #583 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #578 (line in Coconut source)


def dropM(n: int, f: FoldM[T.Any, T.Any]) -> FoldM[T.Any, T.Any]:  #587 (line in Coconut source)
    """
    dropM :: Monad m => Natural -> FoldM m a b -> FoldM m a b
    """  #590 (line in Coconut source)
    @_coconut_tco  #591 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0, x')  #591 (line in Coconut source)
    def _coconut_where_step_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #591 (line in Coconut source)
        if TYPE_CHECKING:  #594 (line in Coconut source)
            _coconut_match_set_name_left = _coconut_sentinel  #594 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_sentinel  #594 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #594 (line in Coconut source)
            left = _coconut_sentinel  #594 (line in Coconut source)
            acc = _coconut_sentinel  #594 (line in Coconut source)
            x = _coconut_sentinel  #594 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #594 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #594 (line in Coconut source)
        if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs))):  #594 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((left, acc), x)', _coconut_match_args, _coconut_match_kwargs)  #594 (line in Coconut source)
        _coconut_match_temp_23 = _coconut_match_args[0]  #594 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #594 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_23) == 2)):  #594 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((left, acc), x)', _coconut_match_args, _coconut_match_kwargs)  #594 (line in Coconut source)
        _coconut_match_set_name_left = _coconut_match_temp_23[0]  #594 (line in Coconut source)
        _coconut_match_set_name_acc = _coconut_match_temp_23[1]  #594 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_24  #594 (line in Coconut source)
        if _coconut_match_kwargs:  #594 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((left, acc), x)', _coconut_match_args, _coconut_match_kwargs)  #594 (line in Coconut source)
        left = _coconut_match_set_name_left  #594 (line in Coconut source)
        acc = _coconut_match_set_name_acc  #594 (line in Coconut source)
        x = _coconut_match_set_name_x  #594 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #594 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def step((left, acc), x)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #594 (line in Coconut source)

        if left > 0:  #596 (line in Coconut source)
            return _coconut_tail_call_of(pure)((left - 1, acc))  #595 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda new: (0, new), f.step(acc, x))  #597 (line in Coconut source)


    if TYPE_CHECKING:  #594 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_step_3)  # type: ignore  #594 (line in Coconut source)
        def _coconut_where_step_3(_coconut_match_arg_0: _coconut.typing.Any, /, x: _coconut.typing.Any): ...  #597 (line in Coconut source)


    if TYPE_CHECKING:  #591 (line in Coconut source)
        _coconut_lambda_12 = (lambda _coconut_lambda_arg_0: ([(f.done(acc)) for [_coconut_wildcard, acc] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #592 (line in Coconut source)
    else:  #591 (line in Coconut source)
        @_coconut_tco  #591 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #591 (line in Coconut source)
        def _coconut_lambda_12(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #591 (line in Coconut source)
            if TYPE_CHECKING:  #591 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #591 (line in Coconut source)
                acc = _coconut_sentinel  #591 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #592 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #591 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #591 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, acc))', _coconut_match_args, _coconut_match_kwargs)  #591 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_match_args[0]  #591 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_25) == 2)):  #591 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, acc))', _coconut_match_args, _coconut_match_kwargs)  #591 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_match_temp_25[1]  #591 (line in Coconut source)
            if _coconut_match_kwargs:  #591 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, acc))', _coconut_match_args, _coconut_match_kwargs)  #591 (line in Coconut source)
            acc = _coconut_match_set_name_acc  #591 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types)):  #591 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, acc))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #591 (line in Coconut source)
            return _coconut_tail_call_of(f.done)(acc)  #592 (line in Coconut source)

    return FoldM(  #591 (line in Coconut source)
        _coconut_where_step_3, (fmap)(lambda acc: (n, acc), f.begin), (((lambda _coconut_lambda_arg_0: ([(f.done(acc)) for [_coconut_wildcard, acc] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_12)))  #592 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropM)  #587 (line in Coconut source)


def either(  #601 (line in Coconut source)
    f: Fold[T.Any, T.Any],  #602 (line in Coconut source)
    g: Fold[T.Any, T.Any]  #603 (line in Coconut source)
    ) -> Fold[Either[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #604 (line in Coconut source)
    """
    either :: Fold a1 b1 -> Fold a2 b2 -> Fold (Either a1 a2) (b1, b2)
    -- f for what's in the Lefts, and g for what's in the Rights
    """  #608 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0, e')  #609 (line in Coconut source)
    def _coconut_where_step_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #609 (line in Coconut source)
        if TYPE_CHECKING:  #610 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #610 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #610 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_sentinel  #610 (line in Coconut source)
            x = _coconut_sentinel  #610 (line in Coconut source)
            y = _coconut_sentinel  #610 (line in Coconut source)
            e = _coconut_sentinel  #610 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #610 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #610 (line in Coconut source)
        if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("e" in _coconut_match_kwargs))):  #610 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((x, y), e)', _coconut_match_args, _coconut_match_kwargs)  #610 (line in Coconut source)
        _coconut_match_temp_26 = _coconut_match_args[0]  #610 (line in Coconut source)
        _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #610 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_26) == 2)):  #610 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((x, y), e)', _coconut_match_args, _coconut_match_kwargs)  #610 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_26[0]  #610 (line in Coconut source)
        _coconut_match_set_name_y = _coconut_match_temp_26[1]  #610 (line in Coconut source)
        _coconut_match_set_name_e = _coconut_match_temp_27  #610 (line in Coconut source)
        if _coconut_match_kwargs:  #610 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((x, y), e)', _coconut_match_args, _coconut_match_kwargs)  #610 (line in Coconut source)
        x = _coconut_match_set_name_x  #610 (line in Coconut source)
        y = _coconut_match_set_name_y  #610 (line in Coconut source)
        e = _coconut_match_set_name_e  #610 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)):  #610 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def step((x, y), e)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #610 (line in Coconut source)

        return ((f.step(x, e.x), y) if (isinstance)(e, Left) else (x, g.step(y, e.x)))  #611 (line in Coconut source)


    if TYPE_CHECKING:  #610 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_step_4)  # type: ignore  #610 (line in Coconut source)
        def _coconut_where_step_4(_coconut_match_arg_0: _coconut.typing.Any, /, e: _coconut.typing.Any): ...  #611 (line in Coconut source)


    if TYPE_CHECKING:  #609 (line in Coconut source)
        _coconut_lambda_13 = (lambda _coconut_lambda_arg_0: ([((f.done(x), g.done(y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #609 (line in Coconut source)
    else:  #609 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #609 (line in Coconut source)
        def _coconut_lambda_13(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #609 (line in Coconut source)
            if TYPE_CHECKING:  #609 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #609 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #609 (line in Coconut source)
                x = _coconut_sentinel  #609 (line in Coconut source)
                y = _coconut_sentinel  #609 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #609 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #609 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #609 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #609 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_match_args[0]  #609 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_28) == 2)):  #609 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #609 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_28[0]  #609 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_28[1]  #609 (line in Coconut source)
            if _coconut_match_kwargs:  #609 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #609 (line in Coconut source)
            x = _coconut_match_set_name_x  #609 (line in Coconut source)
            y = _coconut_match_set_name_y  #609 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #609 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #609 (line in Coconut source)
            return (f.done(x), g.done(y))  #609 (line in Coconut source)

    return Fold(_coconut_where_step_4, (f.begin, g.begin), (((lambda _coconut_lambda_arg_0: ([((f.done(x), g.done(y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_13)))  #609 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(either)  #601 (line in Coconut source)


def eitherM(  #615 (line in Coconut source)
    f: FoldM[T.Any, T.Any],  #616 (line in Coconut source)
    g: FoldM[T.Any, T.Any]  #617 (line in Coconut source)
    ) -> FoldM[Either[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #618 (line in Coconut source)
    """
    eitherM :: Monad m => FoldM m a1 b1 -> FoldM m a2 b2 -> FoldM m (Either a1 a2) (b1, b2)
    """  #621 (line in Coconut source)
    @_coconut_tco  #622 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0, e')  #622 (line in Coconut source)
    def _coconut_where_step_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #622 (line in Coconut source)
        if TYPE_CHECKING:  #627 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #627 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #627 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_sentinel  #627 (line in Coconut source)
            x = _coconut_sentinel  #627 (line in Coconut source)
            y = _coconut_sentinel  #627 (line in Coconut source)
            e = _coconut_sentinel  #627 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #627 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #627 (line in Coconut source)
        if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("e" in _coconut_match_kwargs))):  #627 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((x, y), e)', _coconut_match_args, _coconut_match_kwargs)  #627 (line in Coconut source)
        _coconut_match_temp_29 = _coconut_match_args[0]  #627 (line in Coconut source)
        _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #627 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_29) == 2)):  #627 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((x, y), e)', _coconut_match_args, _coconut_match_kwargs)  #627 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_29[0]  #627 (line in Coconut source)
        _coconut_match_set_name_y = _coconut_match_temp_29[1]  #627 (line in Coconut source)
        _coconut_match_set_name_e = _coconut_match_temp_30  #627 (line in Coconut source)
        if _coconut_match_kwargs:  #627 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((x, y), e)', _coconut_match_args, _coconut_match_kwargs)  #627 (line in Coconut source)
        x = _coconut_match_set_name_x  #627 (line in Coconut source)
        y = _coconut_match_set_name_y  #627 (line in Coconut source)
        e = _coconut_match_set_name_e  #627 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #627 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def step((x, y), e)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #627 (line in Coconut source)

        if (isinstance)(e, Left):  #628 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(lambda new: (new, y), f.step(x, e.x))  #628 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda new: (x, new), g.step(y, e.x))  #629 (line in Coconut source)


    if TYPE_CHECKING:  #627 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_step_5)  # type: ignore  #627 (line in Coconut source)
        def _coconut_where_step_5(_coconut_match_arg_0: _coconut.typing.Any, /, e: _coconut.typing.Any): ...  #627 (line in Coconut source)


    if TYPE_CHECKING:  #622 (line in Coconut source)
        _coconut_lambda_14 = (lambda _coconut_lambda_arg_0: ([(liftA2((_coconut_comma_op), f.done(x), g.done(y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #625 (line in Coconut source)
    else:  #622 (line in Coconut source)
        @_coconut_tco  #622 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #622 (line in Coconut source)
        def _coconut_lambda_14(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #622 (line in Coconut source)
            if TYPE_CHECKING:  #622 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #622 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #622 (line in Coconut source)
                x = _coconut_sentinel  #622 (line in Coconut source)
                y = _coconut_sentinel  #622 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #625 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #622 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #622 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #622 (line in Coconut source)
            _coconut_match_temp_31 = _coconut_match_args[0]  #622 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_31) == 2)):  #622 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #622 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_31[0]  #622 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_31[1]  #622 (line in Coconut source)
            if _coconut_match_kwargs:  #622 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #622 (line in Coconut source)
            x = _coconut_match_set_name_x  #622 (line in Coconut source)
            y = _coconut_match_set_name_y  #622 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)):  #622 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #622 (line in Coconut source)
            return _coconut_tail_call_of(liftA2)((_coconut_comma_op), f.done(x), g.done(y))  #625 (line in Coconut source)

    return FoldM(  #622 (line in Coconut source)
        _coconut_where_step_5,  #623 (line in Coconut source)
        liftA2((_coconut_comma_op), f.begin, g.begin),  #624 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(liftA2((_coconut_comma_op), f.done(x), g.done(y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_14)))  #625 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherM)  #615 (line in Coconut source)


def nest(f: Fold[T.Any, T.Any]) -> Fold[T.Any, T.Any]:  #633 (line in Coconut source)
    """
    nest :: Applicative f => Fold a b -> Fold (f a) (f b)
    """  #636 (line in Coconut source)
    return Fold(lambda acc, m: liftA2(f.step, acc, m), pure(f.begin), _coconut_partial(fmap, f.done))  #637 (line in Coconut source)


# Folding over optics:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nest)  #633 (line in Coconut source)


def handles(l: _Optic, f: Fold[T.Any, T.Any]) -> Fold[T.Any, T.Any]:  #643 (line in Coconut source)
    """
    handles :: Handler a b -> Fold b r -> Fold a r
    -- f on the foci of an optic in each element:
    --  fold(handles(_Just, sum), [Just(1), nothing, Just(2)]) == 3
    """  #648 (line in Coconut source)
    return Fold(lambda acc, s: reduce(f.step, toListOf(l, s), acc), f.begin, f.done)  #649 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handles)  #643 (line in Coconut source)


@_coconut_tco  #652 (line in Coconut source)
def foldOver(l: _Optic, f: Fold[T.Any, T.Any], s: T.Any) -> T.Any:  #652 (line in Coconut source)
    """
    foldOver :: Handler s a -> Fold a b -> s -> b
    """  #655 (line in Coconut source)
    return _coconut_tail_call_of(fold)(f, toListOf(l, s))  #656 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldOver)  #652 (line in Coconut source)


class EndoM(_coconut.NamedTuple("EndoM", [("appEndoM", '_coconut.typing.Callable[[T.Any], T.Any]')]), Newtype):  #659 (line in Coconut source)
    """
    newtype EndoM m a = EndoM { appEndoM :: a -> m a }
    """  #662 (line in Coconut source)

    __slots__ = ()  #659 (line in Coconut source)
    _coconut_is_data = True  #659 (line in Coconut source)
    __match_args__ = ('appEndoM',)  #659 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #659 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #659 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #659 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #659 (line in Coconut source)
    def __eq__(self, other):  #659 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #659 (line in Coconut source)
    def __hash__(self):  #659 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #659 (line in Coconut source)
    if not TYPE_CHECKING:  #659 (line in Coconut source)
        appEndoM: _coconut.typing.Callable[[T.Any], T.Any]  #659 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #659 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #659 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #659 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #659 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #659 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (appEndoM,) = _coconut.data_field_getters(1)  #659 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #659 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #659 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #659 (line in Coconut source)
        __iter_getitem__ = None  #659 (line in Coconut source)

    def __mappend__(self, other: EndoM) -> EndoM:  #664 (line in Coconut source)
        return EndoM(  #664 (line in Coconut source)
            lambda x: (bind)(other.appEndoM(x), self.appEndoM))  #665 (line in Coconut source)


    @staticmethod  #668 (line in Coconut source)
    def __mempty__() -> EndoM:  #669 (line in Coconut source)
        return EndoM(pure)  #669 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('appEndoM',))  #669 (line in Coconut source)

def handlesM(l: _Optic, f: FoldM[T.Any, T.Any]) -> FoldM[T.Any, T.Any]:  #672 (line in Coconut source)
    """
    handlesM :: Monad m => HandlerM m a b -> FoldM m b r -> FoldM m a r
    """  #675 (line in Coconut source)
    return FoldM(lambda acc, s: foldlM(f.step, acc, toListOf(l, s)), f.begin, f.done)  #676 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handlesM)  #672 (line in Coconut source)


@_coconut_tco  #679 (line in Coconut source)
def foldOverM(l: _Optic, f: FoldM[T.Any, T.Any], s: T.Any) -> T.Any:  #679 (line in Coconut source)
    """
    foldOverM :: Monad m => HandlerM m s a -> FoldM m a b -> s -> m b
    """  #682 (line in Coconut source)
    return _coconut_tail_call_of(foldM)(f, toListOf(l, s))  #683 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldOverM)  #679 (line in Coconut source)


__all__ = [  #686 (line in Coconut source)
    "folded",  #687 (line in Coconut source)
    "filtered",  #688 (line in Coconut source)
    "Fold",  #689 (line in Coconut source)
    "FoldM",  #690 (line in Coconut source)
    "fold",  #691 (line in Coconut source)
    "foldM",  #692 (line in Coconut source)
    "scan",  #693 (line in Coconut source)
    "prescan",  #694 (line in Coconut source)
    "postscan",  #695 (line in Coconut source)
    "_Fold1",  #696 (line in Coconut source)
    "mconcat",  #697 (line in Coconut source)
    "foldMap",  #698 (line in Coconut source)
    "head",  #699 (line in Coconut source)
    "last",  #700 (line in Coconut source)
    "lastDef",  #701 (line in Coconut source)
    "lastN",  #702 (line in Coconut source)
    "null",  #703 (line in Coconut source)
    "length",  #704 (line in Coconut source)
    "genericLength",  #705 (line in Coconut source)
    "and_",  #706 (line in Coconut source)
    "or_",  #707 (line in Coconut source)
    "all",  #708 (line in Coconut source)
    "any",  #709 (line in Coconut source)
    "sum",  #710 (line in Coconut source)
    "product",  #711 (line in Coconut source)
    "mean",  #712 (line in Coconut source)
    "variance",  #713 (line in Coconut source)
    "std",  #714 (line in Coconut source)
    "maximum",  #715 (line in Coconut source)
    "minimum",  #716 (line in Coconut source)
    "maximumBy",  #717 (line in Coconut source)
    "minimumBy",  #718 (line in Coconut source)
    "elem",  #719 (line in Coconut source)
    "notElem",  #720 (line in Coconut source)
    "find",  #721 (line in Coconut source)
    "lookup",  #722 (line in Coconut source)
    "findIndex",  #723 (line in Coconut source)
    "elemIndex",  #724 (line in Coconut source)
    "index",  #725 (line in Coconut source)
    "genericIndex",  #726 (line in Coconut source)
    "list",  #727 (line in Coconut source)
    "revList",  #728 (line in Coconut source)
    "nub",  #729 (line in Coconut source)
    "eqNub",  #730 (line in Coconut source)
    "set",  #731 (line in Coconut source)
    "hashSet",  #732 (line in Coconut source)
    "map",  #733 (line in Coconut source)
    "hashMap",  #734 (line in Coconut source)
    "vector",  #735 (line in Coconut source)
    "groupBy",  #736 (line in Coconut source)
    "foldByKeyMap",  #737 (line in Coconut source)
    "foldByKeyHashMap",  #738 (line in Coconut source)
    "mapM_",  #739 (line in Coconut source)
    "sink",  #740 (line in Coconut source)
    "random",  #741 (line in Coconut source)
    "randomN",  #742 (line in Coconut source)
    "purely",  #743 (line in Coconut source)
    "purely_",  #744 (line in Coconut source)
    "impurely",  #745 (line in Coconut source)
    "impurely_",  #746 (line in Coconut source)
    "generalize",  #747 (line in Coconut source)
    "simplify",  #748 (line in Coconut source)
    "hoists",  #749 (line in Coconut source)
    "lifts",  #750 (line in Coconut source)
    "duplicateM",  #751 (line in Coconut source)
    "premap",  #752 (line in Coconut source)
    "premapM",  #753 (line in Coconut source)
    "postmapM",  #754 (line in Coconut source)
    "prefilter",  #755 (line in Coconut source)
    "prefilterM",  #756 (line in Coconut source)
    "predropWhile",  #757 (line in Coconut source)
    "drop",  #758 (line in Coconut source)
    "dropM",  #759 (line in Coconut source)
    "either",  #760 (line in Coconut source)
    "eitherM",  #761 (line in Coconut source)
    "nest",  #762 (line in Coconut source)
    "handles",  #763 (line in Coconut source)
    "foldOver",  #764 (line in Coconut source)
    "EndoM",  #765 (line in Coconut source)
    "handlesM",  #766 (line in Coconut source)
    "foldOverM"]  #767 (line in Coconut source)
