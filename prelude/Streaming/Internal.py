#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3f11d554

# Compiled with Coconut version 3.4.0-post_dev117
# This file was compiled from ../../prelude-source/Streaming/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Streaming.Internal (from the streaming package): Stream, and the functions
that work whatever its steps are.

A stream is a tree of nodes that hold the rest of it as further streams, put
off with Delay, so that nothing is done until it's needed, and expose finds
its first step, by a loop that keeps what comes after on a stack of its own.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev117', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.classes import Monadic  #12 (line in Coconut source)
from prelude.base.classes import fmap  #12 (line in Coconut source)
from prelude.base.classes import lift  #12 (line in Coconut source)
from prelude.base.classes import asTypeOf  #12 (line in Coconut source)
from prelude.base.classes import bind  #12 (line in Coconut source)
from prelude.base.classes import onwards  #12 (line in Coconut source)
from prelude.base.classes import join  #12 (line in Coconut source)
from prelude.base.classes import liftA2  #12 (line in Coconut source)
from prelude.base.classes import liftIO  #12 (line in Coconut source)
from prelude.base.classes import mappend  #12 (line in Coconut source)
from prelude.base.classes import mempty  #12 (line in Coconut source)
from prelude.base.classes import pure  #12 (line in Coconut source)
from prelude.base.types import Either  #26 (line in Coconut source)
from prelude.base.types import Just  #26 (line in Coconut source)
from prelude.base.types import Left  #26 (line in Coconut source)
from prelude.base.types import Right  #26 (line in Coconut source)
from prelude.base.types import nothing  #26 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #27 (line in Coconut source)
from prelude.Control.Monad.Morph import hoist  #28 (line in Coconut source)
from prelude.Control.Monad.Reader.Class import local as _local  #29 (line in Coconut source)
from prelude.Data.Functor.Compose import Compose  #30 (line in Coconut source)
from prelude.Data.Functor.Sum import InL  #31 (line in Coconut source)
from prelude.Data.Functor.Sum import InR  #31 (line in Coconut source)
from prelude.Data.Functor.Sum import Sum  #31 (line in Coconut source)


_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #34 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #34 (line in Coconut source)
_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #52 (line in Coconut source)
_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #56 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Stream: 'Stream[_coconut.typing.Any, _coconut.typing.Any]'  #34 (line in Coconut source)
class _coconut_union_Stream(_coconut.union_base, Monadic[_coconut_typevar_R_0], _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #34 (line in Coconut source)
    """
    data Stream f m r = Step !(f (Stream f m r)) | Effect (m (Stream f m r)) | Return r
    -- steps, each an f of the rest of the stream, with actions in between, and
    --  a result at the end. A stream of ints is a Stream[Of[int, T.Any], R].
    --  (The type here doesn't say which monad the actions are in.)
    """  #40 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    if TYPE_CHECKING:  #34 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Stream[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #34 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Stream[_coconut.typing.Any, _coconut.typing.Any]]]'  #34 (line in Coconut source)
    else:  #34 (line in Coconut source)
        _coconut_union_variants = ('Step', 'Effect', 'Return', 'Delay', '_After')  #34 (line in Coconut source)
    """What every kind of stream can do."""  #47 (line in Coconut source)

    @staticmethod  #49 (line in Coconut source)
    def __pure__(x: T.Any) -> Stream[T.Any, T.Any]:  #50 (line in Coconut source)
        return Return(x)  #50 (line in Coconut source)


    def __fmap__(self: _coconut.typing.Union[Step[_coconut_typevar_F_0, _coconut_typevar_R_0], Effect[_coconut_typevar_F_0, _coconut_typevar_R_0], Return[_coconut_typevar_F_0, _coconut_typevar_R_0], Delay[_coconut_typevar_F_0, _coconut_typevar_R_0], _After[_coconut_typevar_F_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[_coconut_typevar_R_0], _coconut_typevar_S_0]) -> Stream[_coconut_typevar_F_0, _coconut_typevar_S_0]:  # pyright: ignore[reportGeneralTypeIssues]  #52 (line in Coconut source)
        return _After(  #52 (line in Coconut source)
            self, lambda x: Return(func(x)))  #53 (line in Coconut source)


    def __bind__(self: _coconut.typing.Union[Step[_coconut_typevar_F_0, _coconut_typevar_R_0], Effect[_coconut_typevar_F_0, _coconut_typevar_R_0], Return[_coconut_typevar_F_0, _coconut_typevar_R_0], Delay[_coconut_typevar_F_0, _coconut_typevar_R_0], _After[_coconut_typevar_F_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[_coconut_typevar_R_0], Stream[_coconut_typevar_F_0, _coconut_typevar_S_1]]) -> Stream[_coconut_typevar_F_0, _coconut_typevar_S_1]:  # pyright: ignore[reportGeneralTypeIssues]  #56 (line in Coconut source)
        return _After(self, func)  #59 (line in Coconut source)


    @staticmethod  #61 (line in Coconut source)
    def __lift__(m: T.Any) -> Stream[T.Any, T.Any]:  #62 (line in Coconut source)
        return Effect(fmap(Return, m))  #62 (line in Coconut source)


    @staticmethod  #64 (line in Coconut source)
    def __liftIO__(io: T.Any) -> Stream[T.Any, T.Any]:  #65 (line in Coconut source)
        return Effect(  #65 (line in Coconut source)
            fmap(Return, liftIO(io)))  #66 (line in Coconut source)


    @staticmethod  #69 (line in Coconut source)
    def __fail__(msg: str) -> Stream[T.Any, T.Any]:  #70 (line in Coconut source)
        from prelude.base.classes import fail  #71 (line in Coconut source)
        return Effect(fail(msg))  #72 (line in Coconut source)


    @staticmethod  #74 (line in Coconut source)
    def __empty__() -> Stream[T.Any, T.Any]:  #75 (line in Coconut source)
        return never  #75 (line in Coconut source)


    @_coconut_tco  #77 (line in Coconut source)
    def __alt__(self: _coconut.typing.Union[Step[_coconut_typevar_F_0, _coconut_typevar_R_0], Effect[_coconut_typevar_F_0, _coconut_typevar_R_0], Return[_coconut_typevar_F_0, _coconut_typevar_R_0], Delay[_coconut_typevar_F_0, _coconut_typevar_R_0], _After[_coconut_typevar_F_0, _coconut_typevar_R_0]], other: T.Any) -> Stream[T.Any, T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #77 (line in Coconut source)
        return _coconut_tail_call_of(zipsWith_)(  #77 (line in Coconut source)
            liftA2, self, other)  #78 (line in Coconut source)


    @staticmethod  #81 (line in Coconut source)
    def __mempty__() -> Stream[T.Any, T.Any]:  #82 (line in Coconut source)
        return Return(mempty)  #82 (line in Coconut source)


    @_coconut_tco  #84 (line in Coconut source)
    def __mappend__(self: _coconut.typing.Union[Step[_coconut_typevar_F_0, _coconut_typevar_R_0], Effect[_coconut_typevar_F_0, _coconut_typevar_R_0], Return[_coconut_typevar_F_0, _coconut_typevar_R_0], Delay[_coconut_typevar_F_0, _coconut_typevar_R_0], _After[_coconut_typevar_F_0, _coconut_typevar_R_0]], other: T.Any) -> Stream[T.Any, T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #84 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(  #84 (line in Coconut source)
            mappend, self, other)  #85 (line in Coconut source)


    @_coconut_tco  #88 (line in Coconut source)
    def __hoist__(self: _coconut.typing.Union[Step[_coconut_typevar_F_0, _coconut_typevar_R_0], Effect[_coconut_typevar_F_0, _coconut_typevar_R_0], Return[_coconut_typevar_F_0, _coconut_typevar_R_0], Delay[_coconut_typevar_F_0, _coconut_typevar_R_0], _After[_coconut_typevar_F_0, _coconut_typevar_R_0]], nat: _coconut.typing.Callable[[T.Any], T.Any]) -> Stream[_coconut_typevar_F_0, _coconut_typevar_R_0]:  # pyright: ignore[reportGeneralTypeIssues]  #88 (line in Coconut source)
        return _coconut_tail_call_of(through)(  #88 (line in Coconut source)
            _coconut_partial(hoist, nat), Step, self, lambda m: Effect(nat(fmap(_coconut_partial(hoist, nat), m))))  #89 (line in Coconut source)


    @_coconut_tco  #92 (line in Coconut source)
    def __embed__(self: _coconut.typing.Union[Step[_coconut_typevar_F_0, _coconut_typevar_R_0], Effect[_coconut_typevar_F_0, _coconut_typevar_R_0], Return[_coconut_typevar_F_0, _coconut_typevar_R_0], Delay[_coconut_typevar_F_0, _coconut_typevar_R_0], _After[_coconut_typevar_F_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Stream[_coconut_typevar_F_0, _coconut_typevar_R_0]:  # pyright: ignore[reportGeneralTypeIssues]  #92 (line in Coconut source)
        return _coconut_tail_call_of(_embed)(func, self)  #92 (line in Coconut source)


    @_coconut_tco  #94 (line in Coconut source)
    def __local__(self: _coconut.typing.Union[Step[_coconut_typevar_F_0, _coconut_typevar_R_0], Effect[_coconut_typevar_F_0, _coconut_typevar_R_0], Return[_coconut_typevar_F_0, _coconut_typevar_R_0], Delay[_coconut_typevar_F_0, _coconut_typevar_R_0], _After[_coconut_typevar_F_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Stream[_coconut_typevar_F_0, _coconut_typevar_R_0]:  # pyright: ignore[reportGeneralTypeIssues]  #94 (line in Coconut source)
        return _coconut_tail_call_of(hoist)(_coconut_partial(  #94 (line in Coconut source)
            _local, func), self)  #95 (line in Coconut source)


    def __repr__(self: _coconut.typing.Union[Step[_coconut_typevar_F_0, _coconut_typevar_R_0], Effect[_coconut_typevar_F_0, _coconut_typevar_R_0], Return[_coconut_typevar_F_0, _coconut_typevar_R_0], Delay[_coconut_typevar_F_0, _coconut_typevar_R_0], _After[_coconut_typevar_F_0, _coconut_typevar_R_0]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #98 (line in Coconut source)
        return "<Stream>"  #98 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #34 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Stream = _coconut.class_named(_coconut_py_str('Stream'))(_coconut_union_Stream)  #34 (line in Coconut source)
if TYPE_CHECKING:  #41 (line in Coconut source)
    class _coconut_data_fields_Step(_coconut.typing.Tuple['_coconut_typevar_F_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #41 (line in Coconut source)
        __match_args__ = ('layer',)  #41 (line in Coconut source)
        def __new__(cls, layer: '_coconut_typevar_F_0') -> 'Step[_coconut_typevar_F_0, _coconut.typing.Any]':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def layer(self) -> '_coconut_typevar_F_0':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    class _coconut_data_fields_Step(_coconut.NamedTuple("Step", [("layer", '_coconut_typevar_F_0')]), _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #41 (line in Coconut source)
        __slots__ = ()  #41 (line in Coconut source)
class Step(_coconut_union_Stream[_coconut_typevar_F_0, _coconut_typevar_R_0], _coconut_data_fields_Step[_coconut_typevar_F_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('layer',)  #41 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #41 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #41 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        layer: _coconut_typevar_F_0  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (layer,) = _coconut.data_field_getters(1)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('layer',))  #41 (line in Coconut source)
if TYPE_CHECKING:  #42 (line in Coconut source)
    class _coconut_data_fields_Effect(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #42 (line in Coconut source)
        __match_args__ = ('action',)  #42 (line in Coconut source)
        def __new__(cls, action: 'T.Any') -> 'Effect[_coconut.typing.Any, _coconut.typing.Any]':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
        @_coconut.property  #42 (line in Coconut source)
        def action(self) -> 'T.Any':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    class _coconut_data_fields_Effect(_coconut.NamedTuple("Effect", [("action", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #42 (line in Coconut source)
        __slots__ = ()  #42 (line in Coconut source)
class Effect(_coconut_union_Stream[_coconut_typevar_F_0, _coconut_typevar_R_0], _coconut_data_fields_Effect[_coconut_typevar_F_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('action',)  #42 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #42 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #42 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        action: T.Any  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #42 (line in Coconut source)
if TYPE_CHECKING:  #43 (line in Coconut source)
    class _coconut_data_fields_Return(_coconut.typing.Tuple['_coconut_typevar_R_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #43 (line in Coconut source)
        __match_args__ = ('result',)  #43 (line in Coconut source)
        def __new__(cls, result: '_coconut_typevar_R_0') -> 'Return[_coconut.typing.Any, _coconut_typevar_R_0]':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def result(self) -> '_coconut_typevar_R_0':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    class _coconut_data_fields_Return(_coconut.NamedTuple("Return", [("result", '_coconut_typevar_R_0')]), _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #43 (line in Coconut source)
        __slots__ = ()  #43 (line in Coconut source)
class Return(_coconut_union_Stream[_coconut_typevar_F_0, _coconut_typevar_R_0], _coconut_data_fields_Return[_coconut_typevar_F_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('result',)  #43 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #43 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #43 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        result: _coconut_typevar_R_0  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result,) = _coconut.data_field_getters(1)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result',))  #43 (line in Coconut source)
if TYPE_CHECKING:  #44 (line in Coconut source)
    class _coconut_data_fields_Delay(_coconut.typing.Tuple['_coconut.typing.Callable[[], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #44 (line in Coconut source)
        __match_args__ = ('thunk',)  #44 (line in Coconut source)
        def __new__(cls, thunk: '_coconut.typing.Callable[[], T.Any]') -> 'Delay[_coconut.typing.Any, _coconut.typing.Any]':  #44 (line in Coconut source)
            raise _coconut.NotImplementedError()  #44 (line in Coconut source)
        @_coconut.property  #44 (line in Coconut source)
        def thunk(self) -> '_coconut.typing.Callable[[], T.Any]':  #44 (line in Coconut source)
            raise _coconut.NotImplementedError()  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    class _coconut_data_fields_Delay(_coconut.NamedTuple("Delay", [("thunk", '_coconut.typing.Callable[[], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #44 (line in Coconut source)
        __slots__ = ()  #44 (line in Coconut source)
class Delay(_coconut_union_Stream[_coconut_typevar_F_0, _coconut_typevar_R_0], _coconut_data_fields_Delay[_coconut_typevar_F_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('thunk',)  #44 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #44 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #44 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        thunk: _coconut.typing.Callable[[], T.Any]  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (thunk,) = _coconut.data_field_getters(1)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('thunk',))  #44 (line in Coconut source)
if TYPE_CHECKING:  #45 (line in Coconut source)
    class _coconut_data_fields__After(_coconut.typing.Tuple['T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #45 (line in Coconut source)
        __match_args__ = ('stream', 'conts')  #45 (line in Coconut source)
        def __new__(cls, stream: 'T.Any', conts: 'T.Any') -> '_After[_coconut.typing.Any, _coconut.typing.Any]':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def stream(self) -> 'T.Any':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def conts(self) -> 'T.Any':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    class _coconut_data_fields__After(_coconut.NamedTuple("_After", [("stream", 'T.Any'), ("conts", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #45 (line in Coconut source)
        __slots__ = ()  #45 (line in Coconut source)
class _After(_coconut_union_Stream[_coconut_typevar_F_0, _coconut_typevar_R_0], _coconut_data_fields__After[_coconut_typevar_F_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('stream', 'conts')  #45 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #45 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #45 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        stream: T.Any  #45 (line in Coconut source)
        conts: T.Any  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (stream, conts,) = _coconut.data_field_getters(2)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('stream', 'conts'))  #45 (line in Coconut source)
if TYPE_CHECKING:  #34 (line in Coconut source)
    Stream: _coconut.typing.TypeAlias = _coconut.typing.Union[Step[_coconut_typevar_F_0, _coconut_typevar_R_0], Effect[_coconut_typevar_F_0, _coconut_typevar_R_0], Return[_coconut_typevar_F_0, _coconut_typevar_R_0], Delay[_coconut_typevar_F_0, _coconut_typevar_R_0], _After[_coconut_typevar_F_0, _coconut_typevar_R_0]]  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    _coconut_union_Stream.__union_variants__ = (Step, Effect, Return, Delay, _After)  #34 (line in Coconut source)
    _coconut_union_Stream.__union__ = _coconut_union_Stream  #34 (line in Coconut source)
    Stream = _coconut_union_Stream  #34 (line in Coconut source)

if TYPE_CHECKING:  #101 (line in Coconut source)
    _Any = _coconut.TypeAliasType("_Any", 'Stream[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #101 (line in Coconut source)
else:  #101 (line in Coconut source)
    _Any = _coconut_type_alias('_Any', 'Stream[T.Any, T.Any]', _coconut.globals())  #101 (line in Coconut source)



def asStream(m: T.Any) -> _Any:  #104 (line in Coconut source)
    """A stream, resolving placeholders like pure(x) and lift(m)."""  #105 (line in Coconut source)
    stream = (asTypeOf)(m, _done)  #106 (line in Coconut source)
    if not (isinstance)(stream, (Step, Effect, Return, Delay, _After)):  #107 (line in Coconut source)
        raise TypeError(  #108 (line in Coconut source)
            f"expected a Stream, but got {stream!r} (use lift to run an action in a stream)")  #109 (line in Coconut source)
    return stream  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asStream)  #104 (line in Coconut source)


_done: _Any = Return(())  #114 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #114 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def expose(  #117 (line in Coconut source)
    stream: T.Any,  #118 (line in Coconut source)
    conts: T.Any=()) -> _coconut.typing.Union[Step[T.Any, T.Any], Effect[T.Any, T.Any], Return[T.Any, T.Any]]:  #119 (line in Coconut source)
    """
    The first step, action, or result of a stream. conts are what comes after
    it, as a stack: () or (cont, conts), where a cont can be a stack itself.
    """  #124 (line in Coconut source)
    while True:  #117 (line in Coconut source)
        _coconut_case_match_to_0 = asStream(stream)  #124 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #126 (line in Coconut source)
        if TYPE_CHECKING:  #126 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #126 (line in Coconut source)
            _coconut_match_set_name_thunk = _coconut_sentinel  #126 (line in Coconut source)
            thunk = _coconut_sentinel  #126 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Delay):  #126 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, Delay, 'Delay', 1)  #126 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #126 (line in Coconut source)
                _coconut_match_set_name_thunk = _coconut_match_temp_0[0]  #126 (line in Coconut source)
                _coconut_case_match_check_0 = True  #126 (line in Coconut source)
        if _coconut_case_match_check_0:  #126 (line in Coconut source)
            thunk = _coconut_match_set_name_thunk  #126 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #126 (line in Coconut source)
            try:  #127 (line in Coconut source)
                _coconut_tre_check_0 = expose is _coconut_recursive_func_0  #127 (line in Coconut source)
            except _coconut.NameError:  #127 (line in Coconut source)
                _coconut_tre_check_0 = False  #127 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #127 (line in Coconut source)
                (stream, conts,) = (thunk(), conts,)  #127 (line in Coconut source)
                continue  #127 (line in Coconut source)
            else:  #127 (line in Coconut source)
                return _coconut_tail_call_of(expose)(thunk(), conts)  #127 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #128 (line in Coconut source)
            if TYPE_CHECKING:  #128 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #128 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_sentinel  #128 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_sentinel  #128 (line in Coconut source)
                before = _coconut_sentinel  #128 (line in Coconut source)
                after = _coconut_sentinel  #128 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _After):  #128 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, _After, '_After', 2)  #128 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #128 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_match_temp_1[0]  #128 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_match_temp_1[1]  #128 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #128 (line in Coconut source)
            if _coconut_case_match_check_0:  #128 (line in Coconut source)
                before = _coconut_match_set_name_before  #128 (line in Coconut source)
                after = _coconut_match_set_name_after  #128 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #128 (line in Coconut source)
                try:  #129 (line in Coconut source)
                    _coconut_tre_check_0 = expose is _coconut_recursive_func_0  #129 (line in Coconut source)
                except _coconut.NameError:  #129 (line in Coconut source)
                    _coconut_tre_check_0 = False  #129 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #129 (line in Coconut source)
                    (stream, conts,) = (before, (after, conts),)  #129 (line in Coconut source)
                    continue  #129 (line in Coconut source)
                else:  #129 (line in Coconut source)
                    return _coconut_tail_call_of(expose)(before, (after, conts))  #129 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #130 (line in Coconut source)
            if TYPE_CHECKING:  #130 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #130 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_sentinel  #130 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #130 (line in Coconut source)
                done = _coconut_sentinel  #130 (line in Coconut source)
                result = _coconut_sentinel  #130 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Return):  #130 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_case_match_to_0  #130 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, Return, 'Return', 1)  #130 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #130 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_2[0]  #130 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #130 (line in Coconut source)
            if _coconut_case_match_check_0:  #130 (line in Coconut source)
                done = _coconut_match_set_name_done  #130 (line in Coconut source)
                result = _coconut_match_set_name_result  #130 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #130 (line in Coconut source)
                return _coconut_tail_call_of(_continue)(done, result, conts)  #131 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #132 (line in Coconut source)
            if TYPE_CHECKING:  #132 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #132 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_sentinel  #132 (line in Coconut source)
                _coconut_match_set_name_layer = _coconut_sentinel  #132 (line in Coconut source)
                step = _coconut_sentinel  #132 (line in Coconut source)
                layer = _coconut_sentinel  #132 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Step):  #132 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_case_match_to_0  #132 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_0, Step, 'Step', 1)  #132 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #132 (line in Coconut source)
                    _coconut_match_set_name_layer = _coconut_match_temp_3[0]  #132 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #132 (line in Coconut source)
            if _coconut_case_match_check_0:  #132 (line in Coconut source)
                step = _coconut_match_set_name_step  #132 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #132 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #132 (line in Coconut source)
                return step if conts == () else Step(fmap(_coconut_complex_partial(_After, {1: conts}, 2, ()), layer))  #133 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #134 (line in Coconut source)
            if TYPE_CHECKING:  #134 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #134 (line in Coconut source)
                _coconut_match_set_name_effect_ = _coconut_sentinel  #134 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_sentinel  #134 (line in Coconut source)
                effect_ = _coconut_sentinel  #134 (line in Coconut source)
                action = _coconut_sentinel  #134 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Effect):  #134 (line in Coconut source)
                _coconut_match_set_name_effect_ = _coconut_case_match_to_0  #134 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_case_match_to_0, Effect, 'Effect', 1)  #134 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #134 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_4[0]  #134 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #134 (line in Coconut source)
            if _coconut_case_match_check_0:  #134 (line in Coconut source)
                effect_ = _coconut_match_set_name_effect_  #134 (line in Coconut source)
                action = _coconut_match_set_name_action  #134 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #134 (line in Coconut source)
                return effect_ if conts == () else Effect(fmap(_coconut_complex_partial(_After, {1: conts}, 2, ()), action))  #135 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #125 (line in Coconut source)
            if TYPE_CHECKING:  #125 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Delay) or _coconut.isinstance(_coconut_case_match_to_0, _After) or _coconut.isinstance(_coconut_case_match_to_0, Return) or _coconut.isinstance(_coconut_case_match_to_0, Step) or _coconut.isinstance(_coconut_case_match_to_0, Effect):  #125 (line in Coconut source)
                    _coconut.match_already_handled()  #125 (line in Coconut source)
                else:  #125 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #125 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #125 (line in Coconut source)
        return None  #117 (line in Coconut source)
_coconut_recursive_func_0 = expose  #117 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(expose)  #117 (line in Coconut source)


if TYPE_CHECKING:  #138 (line in Coconut source)
    @_coconut_tco  #138 (line in Coconut source)
    def _continue(done: Return[T.Any, T.Any], result: T.Any, conts: T.Any) -> _coconut.typing.Union[Step[T.Any, T.Any], Effect[T.Any, T.Any], Return[T.Any, T.Any]]:  #138 (line in Coconut source)
        """A stream that begins when another is done."""  #138 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((conts,)))  #147 (line in Coconut source)
        if _coconut.isinstance(conts, _coconut.abc.Sequence) and not _coconut.isinstance(conts, (_coconut.str, _coconut.bytes)) and _coconut.len(conts) == 0:  #147 (line in Coconut source)
            return done  #147 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((conts,)))  #148 (line in Coconut source)
        _coconut_case_item_0 = conts  #148 (line in Coconut source)
        if _coconut.bool():  #148 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #148 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #148 (line in Coconut source)
            _coconut_case_item_1 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #148 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, tuple)  #151 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #148 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #148 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #148 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #148 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 0  #148 (line in Coconut source)
            _coconut_case_cont_0 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #148 (line in Coconut source)
            _coconut_case_rest_0 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #148 (line in Coconut source)
            return _continue(done, result, (_coconut_case_cont_0, _coconut_case_rest_0))  #152 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((conts,)))  #153 (line in Coconut source)
        _coconut_case_item_3 = conts  #153 (line in Coconut source)
        if _coconut.bool():  #153 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #153 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #153 (line in Coconut source)
            _coconut_case_item_4 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #153 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, tuple)  #156 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #153 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #153 (line in Coconut source)
            _coconut_case_cont_1 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #153 (line in Coconut source)
            more = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #153 (line in Coconut source)
            _coconut_case_rest_1 = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #153 (line in Coconut source)
            return _continue(done, result, (_coconut_case_cont_1, (more, _coconut_case_rest_1)))  #157 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((conts,)))  #158 (line in Coconut source)
        if _coconut.isinstance(conts, _coconut.abc.Sequence) and not _coconut.isinstance(conts, (_coconut.str, _coconut.bytes)) and _coconut.len(conts) == 2:  #158 (line in Coconut source)
            _coconut_case_cont_2 = _coconut_sentinel  #158 (line in Coconut source)
            _coconut_case_rest_2 = conts[1]  # pyright: ignore[reportGeneralTypeIssues]  #158 (line in Coconut source)
            return expose(_coconut_case_cont_2(result), _coconut_case_rest_2)  #158 (line in Coconut source)


        raise _coconut.NotImplementedError  #138 (line in Coconut source)
else:  #138 (line in Coconut source)
    @_coconut_tco  #138 (line in Coconut source)
    @_coconut_match_params('3 done, result, conts', {"done": 'Return[T.Any, T.Any]', "result": 'T.Any', "conts": 'T.Any', "return": '_coconut.typing.Union[Step[T.Any, T.Any], Effect[T.Any, T.Any], Return[T.Any, T.Any]]'})  #138 (line in Coconut source)
    def _continue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #138 (line in Coconut source)
        """A stream that begins when another is done."""  #138 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #138 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #138 (line in Coconut source)
        while True:  #138 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #138 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #138 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #138 (line in Coconut source)
            if not _coconut_match_check_0:  #147 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("done" not in _coconut_match_kwargs):  #147 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_args[0]  #147 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[2]  #147 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 0):  #147 (line in Coconut source)
                        if not _coconut_match_kwargs:  #147 (line in Coconut source)
                            _coconut_match_check_0 = True  #147 (line in Coconut source)
                if _coconut_match_check_0:  #147 (line in Coconut source)
                    done = _coconut_match_set_name_done  #147 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #147 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(done, _, ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #147 (line in Coconut source)

                    return done  #147 (line in Coconut source)

            if not _coconut_match_check_0:  #148 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("done" not in _coconut_match_kwargs) and ("result" not in _coconut_match_kwargs):  #148 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_args[0]  #148 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_args[1]  #148 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[2]  #148 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2) and (  #148 (line in Coconut source)
                        (isinstance)(_coconut_match_temp_6[0], tuple)):  #151 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6[0]  #148 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_6[1]  #148 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2):  #148 (line in Coconut source)
                            _coconut_match_set_name_cont = _coconut_match_temp_7[0]  #148 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_temp_7[1]  #148 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 0):  #148 (line in Coconut source)
                                if not _coconut_match_kwargs:  #148 (line in Coconut source)
                                    _coconut_match_check_0 = True  #148 (line in Coconut source)
                if _coconut_match_check_0:  #148 (line in Coconut source)
                    done = _coconut_match_set_name_done  #148 (line in Coconut source)
                    result = _coconut_match_set_name_result  #148 (line in Coconut source)
                    cont = _coconut_match_set_name_cont  #148 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #148 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #148 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(done, result, ((cont, ()) `isinstance` tuple, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #148 (line in Coconut source)

                    try:  #152 (line in Coconut source)
                        _coconut_tre_check_0 = _continue is _coconut_recursive_func_1  #152 (line in Coconut source)
                    except _coconut.NameError:  #152 (line in Coconut source)
                        _coconut_tre_check_0 = False  #152 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #152 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(done, result, (cont, rest))  #148 (line in Coconut source)
                        continue  #148 (line in Coconut source)
                    else:  #152 (line in Coconut source)
                        return _coconut_tail_call_of(_continue)(done, result, (cont, rest))  #152 (line in Coconut source)


            if not _coconut_match_check_0:  #153 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("done" not in _coconut_match_kwargs) and ("result" not in _coconut_match_kwargs):  #153 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_args[0]  #153 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_args[1]  #153 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[2]  #153 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 2) and (  #153 (line in Coconut source)
                        (isinstance)(_coconut_match_temp_9[0], tuple)):  #156 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[0]  #153 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_9[1]  #153 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2):  #153 (line in Coconut source)
                            _coconut_match_set_name_cont = _coconut_match_temp_10[0]  #153 (line in Coconut source)
                            _coconut_match_set_name_more = _coconut_match_temp_10[1]  #153 (line in Coconut source)
                            if not _coconut_match_kwargs:  #153 (line in Coconut source)
                                _coconut_match_check_0 = True  #153 (line in Coconut source)
                if _coconut_match_check_0:  #153 (line in Coconut source)
                    done = _coconut_match_set_name_done  #153 (line in Coconut source)
                    result = _coconut_match_set_name_result  #153 (line in Coconut source)
                    cont = _coconut_match_set_name_cont  #153 (line in Coconut source)
                    more = _coconut_match_set_name_more  #153 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #153 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #153 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(done, result, ((cont, more) `isinstance` tuple, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #153 (line in Coconut source)

                    try:  #157 (line in Coconut source)
                        _coconut_tre_check_0 = _continue is _coconut_recursive_func_1  #157 (line in Coconut source)
                    except _coconut.NameError:  #157 (line in Coconut source)
                        _coconut_tre_check_0 = False  #157 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #157 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(done, result, (cont, (more, rest)))  #153 (line in Coconut source)
                        continue  #153 (line in Coconut source)
                    else:  #157 (line in Coconut source)
                        return _coconut_tail_call_of(_continue)(done, result, (cont, (more, rest)))  #157 (line in Coconut source)


            if not _coconut_match_check_0:  #158 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("result" not in _coconut_match_kwargs):  #158 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_args[1]  #158 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[2]  #158 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2):  #158 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_match_temp_11[0]  #158 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_11[1]  #158 (line in Coconut source)
                        if not _coconut_match_kwargs:  #158 (line in Coconut source)
                            _coconut_match_check_0 = True  #158 (line in Coconut source)
                if _coconut_match_check_0:  #158 (line in Coconut source)
                    result = _coconut_match_set_name_result  #158 (line in Coconut source)
                    cont = _coconut_match_set_name_cont  #158 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #158 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #158 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, result, (cont, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #158 (line in Coconut source)

                    return _coconut_tail_call_of(expose)(cont(result), rest)  #158 (line in Coconut source)



            if _coconut_match_check_0 is False:  #138 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _continue', _coconut_match_args, _coconut_match_kwargs)  #138 (line in Coconut source)
            return None  #138 (line in Coconut source)

    _coconut_recursive_func_1 = _continue  #138 (line in Coconut source)



if TYPE_CHECKING:  #161 (line in Coconut source)
    @_coconut_tco  #161 (line in Coconut source)
    def _changed(rec: _coconut.typing.Callable[[T.Any], _Any], on_step: _coconut.typing.Callable[[T.Any], _Any], on_effect: _coconut.typing.Callable[[T.Any], _Any], stream: _Any) -> _Any:  #161 (line in Coconut source)

        if _coconut.isinstance(stream, Step):  #168 (line in Coconut source)
            layer = stream.layer  #168 (line in Coconut source)
            return on_step(fmap(rec, layer))  #168 (line in Coconut source)
        if _coconut.isinstance(stream, Effect):  #169 (line in Coconut source)
            action = stream.action  #169 (line in Coconut source)
            return on_effect(action)  #169 (line in Coconut source)
        return stream  #170 (line in Coconut source)


else:  #161 (line in Coconut source)
    @_coconut_tco  #161 (line in Coconut source)
    @_coconut_match_params('0 rec, on_step, on_effect, stream', {"rec": '_coconut.typing.Callable[[T.Any], _Any]', "on_step": '_coconut.typing.Callable[[T.Any], _Any]', "on_effect": '_coconut.typing.Callable[[T.Any], _Any]', "stream": '_Any', "return": '_Any'})  #161 (line in Coconut source)
    def _changed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #161 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #161 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #161 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #161 (line in Coconut source)
        if not _coconut_match_check_1:  #168 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("rec" not in _coconut_match_kwargs) and ("on_step" not in _coconut_match_kwargs):  #168 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_match_args[0]  #168 (line in Coconut source)
                _coconut_match_set_name_on_step = _coconut_match_args[1]  #168 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[3]  #168 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Step):  #168 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, Step, 'Step', 1)  #168 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #168 (line in Coconut source)
                        _coconut_match_set_name_layer = _coconut_match_temp_13[0]  #168 (line in Coconut source)
                        if not _coconut_match_kwargs:  #168 (line in Coconut source)
                            _coconut_match_check_1 = True  #168 (line in Coconut source)
            if _coconut_match_check_1:  #168 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #168 (line in Coconut source)
                on_step = _coconut_match_set_name_on_step  #168 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #168 (line in Coconut source)

                return _coconut_tail_call_of(on_step)(fmap(rec, layer))  #168 (line in Coconut source)

        if not _coconut_match_check_1:  #169 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("on_effect" not in _coconut_match_kwargs):  #169 (line in Coconut source)
                _coconut_match_set_name_on_effect = _coconut_match_args[2]  #169 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[3]  #169 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Effect):  #169 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, Effect, 'Effect', 1)  #169 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #169 (line in Coconut source)
                        _coconut_match_set_name_action = _coconut_match_temp_15[0]  #169 (line in Coconut source)
                        if not _coconut_match_kwargs:  #169 (line in Coconut source)
                            _coconut_match_check_1 = True  #169 (line in Coconut source)
            if _coconut_match_check_1:  #169 (line in Coconut source)
                on_effect = _coconut_match_set_name_on_effect  #169 (line in Coconut source)
                action = _coconut_match_set_name_action  #169 (line in Coconut source)

                return _coconut_tail_call_of(on_effect)(action)  #169 (line in Coconut source)

        if not _coconut_match_check_1:  #170 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("stream" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("stream")  #170 (line in Coconut source)
                _coconut_match_set_name_stream = _coconut_match_temp_16  #170 (line in Coconut source)
                if not _coconut_match_kwargs:  #170 (line in Coconut source)
                    _coconut_match_check_1 = True  #170 (line in Coconut source)
            if _coconut_match_check_1:  #170 (line in Coconut source)
                stream = _coconut_match_set_name_stream  #170 (line in Coconut source)

                return stream  #170 (line in Coconut source)



        if _coconut_match_check_1 is False:  #161 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _changed', _coconut_match_args, _coconut_match_kwargs)  #161 (line in Coconut source)




def through(  #173 (line in Coconut source)
    rec: _coconut.typing.Callable[[T.Any], T.Any],  #174 (line in Coconut source)
    on_step: _coconut.typing.Callable[[T.Any], T.Any],  #175 (line in Coconut source)
    stream: T.Any,  #176 (line in Coconut source)
    on_effect: _coconut.typing.Optional[(_coconut.typing.Callable[[T.Any], T.Any])]=None  #177 (line in Coconut source)
    ) -> _Any:  #178 (line in Coconut source)
    """
    A stream made from the first part of another, and rec (usually the
    function that's calling this) of the rest: on_step gets a step whose rest
    has already been through rec, and on_effect an action whose rest hasn't.
    """  #183 (line in Coconut source)
    return Delay(  #184 (line in Coconut source)
        lambda: _changed(  #185 (line in Coconut source)
            rec, on_step, ((lambda m: Effect(fmap(rec, m))) if on_effect is None else on_effect), expose(stream)))  #186 (line in Coconut source)


# Constructing streams:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(through)  #173 (line in Coconut source)


def effect(m: T.Any) -> _Any:  #194 (line in Coconut source)
    """
    effect :: (Monad m, Functor f) => m (Stream f m r) -> Stream f m r
    -- a stream that an action results in
    """  #198 (line in Coconut source)
    return Effect(m)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(effect)  #194 (line in Coconut source)


def wrap(layer: T.Any) -> _Any:  #202 (line in Coconut source)
    """
    wrap :: (Monad m, Functor f) => f (Stream f m r) -> Stream f m r
    -- a step, given with the stream that comes after it
    """  #206 (line in Coconut source)
    return Step(layer)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrap)  #202 (line in Coconut source)


def yields(layer: T.Any) -> _Any:  #210 (line in Coconut source)
    """
    yields :: (Monad m, Functor f) => f r -> Stream f m r
    -- one step
    """  #214 (line in Coconut source)
    return Step(fmap(Return, layer))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(yields)  #210 (line in Coconut source)


def unfold(func: _coconut.typing.Callable[[T.Any], T.Any], seed: T.Any) -> _Any:  #218 (line in Coconut source)
    """
    unfold :: (Monad m, Functor f) => (s -> m (Either r (f s))) -> s -> Stream f m r
    """  #221 (line in Coconut source)
    return Delay(lambda: Effect(fmap(_coconut_partial(_unfolded, func), func(seed))))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfold)  #218 (line in Coconut source)


if TYPE_CHECKING:  #225 (line in Coconut source)
    def _unfolded(func: _coconut.typing.Callable[[T.Any], T.Any], result: Either[T.Any, T.Any]) -> _Any:  #225 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #225 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #225 (line in Coconut source)
                pass  #225 (line in Coconut source)
            else:  #225 (line in Coconut source)
                _coconut.match_must_be_total(result)  #225 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #227 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #228 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #227 (line in Coconut source)
            r = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #227 (line in Coconut source)
            return Return(r)  #227 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #228 (line in Coconut source)
            layer = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #228 (line in Coconut source)
            return Step(fmap(_coconut_partial(unfold, func), layer))  #228 (line in Coconut source)


        raise _coconut.NotImplementedError  #225 (line in Coconut source)
else:  #225 (line in Coconut source)
    @_coconut_match_params('2 func, result', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "result": 'Either[T.Any, T.Any]', "return": '_Any'})  #225 (line in Coconut source)
    def _unfolded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #225 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #225 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #225 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #225 (line in Coconut source)
        if not _coconut_match_check_2:  #227 (line in Coconut source)
            if _coconut_match_args_len == 2:  #227 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1]  #227 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Left):  #227 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Left, 'Left', 1)  # type: _coconut_matched_fields  #227 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #227 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_18[0]  #227 (line in Coconut source)
                        if not _coconut_match_kwargs:  #227 (line in Coconut source)
                            _coconut_match_check_2 = True  #227 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #227 (line in Coconut source)
                        _coconut_match_check_2 = None  #227 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_17, Left, 'Left', 1, ())  #227 (line in Coconut source)
            if _coconut_match_check_2:  #227 (line in Coconut source)
                r = _coconut_match_set_name_r  #227 (line in Coconut source)

                return Return(r)  #227 (line in Coconut source)

        if not _coconut_match_check_2:  #228 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #228 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #228 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #228 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Right):  #228 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Right, 'Right', 1)  # type: _coconut_matched_fields  #228 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #228 (line in Coconut source)
                        _coconut_match_set_name_layer = _coconut_match_temp_20[0]  #228 (line in Coconut source)
                        if not _coconut_match_kwargs:  #228 (line in Coconut source)
                            _coconut_match_check_2 = True  #228 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #228 (line in Coconut source)
                        _coconut_match_check_2 = None  #228 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_19, Right, 'Right', 1, ())  #228 (line in Coconut source)
            if _coconut_match_check_2:  #228 (line in Coconut source)
                func = _coconut_match_set_name_func  #228 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #228 (line in Coconut source)

                return Step(fmap(_coconut_partial(unfold, func), layer))  #228 (line in Coconut source)



        if not _coconut_match_check_2:  #225 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unfolded', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #225 (line in Coconut source)




def repeats(layer: T.Any) -> _Any:  #231 (line in Coconut source)
    """
    repeats :: (Monad m, Functor f) => f () -> Stream f m r
    -- the same step forever
    """  #235 (line in Coconut source)
    return Delay(lambda: Step(fmap(lambda _: repeats(layer), layer)))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeats)  #231 (line in Coconut source)


def repeatsM(m: T.Any) -> _Any:  #239 (line in Coconut source)
    """
    repeatsM :: (Monad m, Functor f) => m (f ()) -> Stream f m r
    -- the steps that an action results in, running it again and again
    """  #243 (line in Coconut source)
    return Delay(lambda: Effect(fmap(lambda layer: Step(fmap(lambda _: repeatsM(m), layer)), m)))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeatsM)  #239 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def replicates(n: int, layer: T.Any) -> _Any:  #247 (line in Coconut source)
    """
    replicates :: (Monad m, Functor f) => Int -> f () -> Stream f m ()
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(takes)(n, repeats(layer))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicates)  #247 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def cycles(stream: T.Any) -> _Any:  #254 (line in Coconut source)
    """
    cycles :: (Monad m, Functor f) => Stream f m () -> Stream f m r
    -- a stream, again and again
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of((bind))(asStream(stream), (lambda _: cycles(stream)))  #259 (line in Coconut source)


#: never :: (Monad m, Applicative f) => Stream f m r
#: -- empty steps, forever
if not TYPE_CHECKING: _coconut_lazy_annotate_def(cycles)  #254 (line in Coconut source)


never: _Any = Delay(lambda: Step(pure(never)))  #264 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #264 (line in Coconut source)


def delays(seconds: float) -> _Any:  #267 (line in Coconut source)
    """
    delays :: (MonadIO m, Applicative f) => Double -> Stream f m r
    -- empty steps, a while apart
    """  #271 (line in Coconut source)
    return Delay(  #272 (line in Coconut source)
        lambda: Effect(  #273 (line in Coconut source)
            fmap(  #274 (line in Coconut source)
                lambda _: Step(pure(delays(seconds))),  #275 (line in Coconut source)
                liftIO(threadDelay(int(seconds * 10**6))))))  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delays)  #267 (line in Coconut source)


def untilJust(m: T.Any) -> _Any:  #282 (line in Coconut source)
    """
    untilJust :: (Monad m, Applicative f) => m (Maybe r) -> Stream f m r
    -- runs an action until it results in a Just, with an empty step after
    --  each time that it doesn't
    """  #287 (line in Coconut source)
    return Delay(  #288 (line in Coconut source)
        lambda: Effect(  #289 (line in Coconut source)
            fmap(  #290 (line in Coconut source)
                lambda found: Return(found.x) if (isinstance)(found, Just) else Step(  #291 (line in Coconut source)
                    pure(untilJust(m))),  #292 (line in Coconut source)
                m)))  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(untilJust)  #282 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def streamBuild(phi: _coconut.typing.Callable[[T.Any, T.Any, T.Any], _Any]) -> _Any:  #300 (line in Coconut source)
    """
    streamBuild :: (forall b. (r -> b) -> (m b -> b) -> (f b -> b) -> b) -> Stream f m r
    -- phi is given Return, Effect, and Step
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(phi)(Return, Effect, Step)  #305 (line in Coconut source)


# Eliminating them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(streamBuild)  #300 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def inspect(stream: T.Any) -> T.Any:  #311 (line in Coconut source)
    """
    inspect :: Monad m => Stream f m r -> m (Either r (f (Stream f m r)))
    -- runs a stream until its first step, or its result
    """  #315 (line in Coconut source)
    _coconut_case_match_to_1 = expose(stream)  #316 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #317 (line in Coconut source)
    if TYPE_CHECKING:  #317 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #317 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #317 (line in Coconut source)
        r = _coconut_sentinel  #317 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Return):  #317 (line in Coconut source)
        _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_case_match_to_1, Return, 'Return', 1)  #317 (line in Coconut source)
        if _coconut_match_temp_21 is not None:  #317 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_21[0]  #317 (line in Coconut source)
            _coconut_case_match_check_1 = True  #317 (line in Coconut source)
    if _coconut_case_match_check_1:  #317 (line in Coconut source)
        r = _coconut_match_set_name_r  #317 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #317 (line in Coconut source)
        return _coconut_tail_call_of(pure)(Left(r))  #318 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #319 (line in Coconut source)
        if TYPE_CHECKING:  #319 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #319 (line in Coconut source)
            _coconut_match_set_name_layer = _coconut_sentinel  #319 (line in Coconut source)
            layer = _coconut_sentinel  #319 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Step):  #319 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_case_match_to_1, Step, 'Step', 1)  #319 (line in Coconut source)
            if _coconut_match_temp_22 is not None:  #319 (line in Coconut source)
                _coconut_match_set_name_layer = _coconut_match_temp_22[0]  #319 (line in Coconut source)
                _coconut_case_match_check_1 = True  #319 (line in Coconut source)
        if _coconut_case_match_check_1:  #319 (line in Coconut source)
            layer = _coconut_match_set_name_layer  #319 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #319 (line in Coconut source)
            return _coconut_tail_call_of(pure)(Right(layer))  #320 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #321 (line in Coconut source)
        if TYPE_CHECKING:  #321 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #321 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #321 (line in Coconut source)
            m = _coconut_sentinel  #321 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Effect):  #321 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_case_match_to_1, Effect, 'Effect', 1)  #321 (line in Coconut source)
            if _coconut_match_temp_23 is not None:  #321 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_23[0]  #321 (line in Coconut source)
                _coconut_case_match_check_1 = True  #321 (line in Coconut source)
        if _coconut_case_match_check_1:  #321 (line in Coconut source)
            m = _coconut_match_set_name_m  #321 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #321 (line in Coconut source)
            return _coconut_tail_call_of(onwards)(m, inspect)  #322 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #316 (line in Coconut source)
        if TYPE_CHECKING:  #316 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #316 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Return) or _coconut.isinstance(_coconut_case_match_to_1, Step) or _coconut.isinstance(_coconut_case_match_to_1, Effect):  #316 (line in Coconut source)
                _coconut.match_already_handled()  #316 (line in Coconut source)
            else:  #316 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #316 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #316 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(inspect)  #311 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def destroy(  #325 (line in Coconut source)
    stream: T.Any,  #326 (line in Coconut source)
    construct: _coconut.typing.Callable[[T.Any], T.Any],  #327 (line in Coconut source)
    the_effect: _coconut.typing.Callable[[T.Any], T.Any],  #328 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any]  #329 (line in Coconut source)
    ) -> T.Any:  #330 (line in Coconut source)
    """
    destroy :: (Functor f, Monad m) => Stream f m r -> (f b -> b) -> (m b -> b) -> (r -> b) -> b
    -- replaces a stream's constructors
    """  #334 (line in Coconut source)
    rec = _coconut_complex_partial(destroy, {1: construct, 2: the_effect, 3: done}, 4, ())  #335 (line in Coconut source)
    _coconut_case_match_to_2 = expose(stream)  #336 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #337 (line in Coconut source)
    if TYPE_CHECKING:  #337 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #337 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #337 (line in Coconut source)
        r = _coconut_sentinel  #337 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Return):  #337 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_match_data_fields(_coconut_case_match_to_2, Return, 'Return', 1)  #337 (line in Coconut source)
        if _coconut_match_temp_24 is not None:  #337 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_24[0]  #337 (line in Coconut source)
            _coconut_case_match_check_2 = True  #337 (line in Coconut source)
    if _coconut_case_match_check_2:  #337 (line in Coconut source)
        r = _coconut_match_set_name_r  #337 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #337 (line in Coconut source)
        return _coconut_tail_call_of(done)(r)  #338 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #339 (line in Coconut source)
        if TYPE_CHECKING:  #339 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #339 (line in Coconut source)
            _coconut_match_set_name_layer = _coconut_sentinel  #339 (line in Coconut source)
            layer = _coconut_sentinel  #339 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Step):  #339 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_match_data_fields(_coconut_case_match_to_2, Step, 'Step', 1)  #339 (line in Coconut source)
            if _coconut_match_temp_25 is not None:  #339 (line in Coconut source)
                _coconut_match_set_name_layer = _coconut_match_temp_25[0]  #339 (line in Coconut source)
                _coconut_case_match_check_2 = True  #339 (line in Coconut source)
        if _coconut_case_match_check_2:  #339 (line in Coconut source)
            layer = _coconut_match_set_name_layer  #339 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #339 (line in Coconut source)
            return _coconut_tail_call_of(construct)(fmap(rec, layer))  #340 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #341 (line in Coconut source)
        if TYPE_CHECKING:  #341 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #341 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #341 (line in Coconut source)
            m = _coconut_sentinel  #341 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Effect):  #341 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_case_match_to_2, Effect, 'Effect', 1)  #341 (line in Coconut source)
            if _coconut_match_temp_26 is not None:  #341 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_26[0]  #341 (line in Coconut source)
                _coconut_case_match_check_2 = True  #341 (line in Coconut source)
        if _coconut_case_match_check_2:  #341 (line in Coconut source)
            m = _coconut_match_set_name_m  #341 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #341 (line in Coconut source)
            return _coconut_tail_call_of(the_effect)(fmap(rec, m))  #342 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #336 (line in Coconut source)
        if TYPE_CHECKING:  #336 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #336 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Return) or _coconut.isinstance(_coconut_case_match_to_2, Step) or _coconut.isinstance(_coconut_case_match_to_2, Effect):  #336 (line in Coconut source)
                _coconut.match_already_handled()  #336 (line in Coconut source)
            else:  #336 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #336 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #336 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(destroy)  #325 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def streamFold(  #345 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any],  #346 (line in Coconut source)
    the_effect: _coconut.typing.Callable[[T.Any], T.Any],  #347 (line in Coconut source)
    construct: _coconut.typing.Callable[[T.Any], T.Any],  #348 (line in Coconut source)
    stream: T.Any  #349 (line in Coconut source)
    ) -> T.Any:  #350 (line in Coconut source)
    """
    streamFold :: (Functor f, Monad m) => (r -> b) -> (m b -> b) -> (f b -> b) -> Stream f m r -> b
    """  #353 (line in Coconut source)
    return _coconut_tail_call_of(destroy)(stream, construct, the_effect, done)  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(streamFold)  #345 (line in Coconut source)


@_coconut_tco  #357 (line in Coconut source)
def iterT(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> T.Any:  #357 (line in Coconut source)
    """
    iterT :: (Functor f, Monad m) => (f (m a) -> m a) -> Stream f m a -> m a
    """  #360 (line in Coconut source)
    _coconut_case_match_to_3 = expose(stream)  #361 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #362 (line in Coconut source)
    if TYPE_CHECKING:  #362 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #362 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #362 (line in Coconut source)
        r = _coconut_sentinel  #362 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Return):  #362 (line in Coconut source)
        _coconut_match_temp_27 = _coconut_match_data_fields(_coconut_case_match_to_3, Return, 'Return', 1)  #362 (line in Coconut source)
        if _coconut_match_temp_27 is not None:  #362 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_27[0]  #362 (line in Coconut source)
            _coconut_case_match_check_3 = True  #362 (line in Coconut source)
    if _coconut_case_match_check_3:  #362 (line in Coconut source)
        r = _coconut_match_set_name_r  #362 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #362 (line in Coconut source)
        return _coconut_tail_call_of(pure)(r)  #363 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #364 (line in Coconut source)
        if TYPE_CHECKING:  #364 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #364 (line in Coconut source)
            _coconut_match_set_name_layer = _coconut_sentinel  #364 (line in Coconut source)
            layer = _coconut_sentinel  #364 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Step):  #364 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_match_data_fields(_coconut_case_match_to_3, Step, 'Step', 1)  #364 (line in Coconut source)
            if _coconut_match_temp_28 is not None:  #364 (line in Coconut source)
                _coconut_match_set_name_layer = _coconut_match_temp_28[0]  #364 (line in Coconut source)
                _coconut_case_match_check_3 = True  #364 (line in Coconut source)
        if _coconut_case_match_check_3:  #364 (line in Coconut source)
            layer = _coconut_match_set_name_layer  #364 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #364 (line in Coconut source)
            return _coconut_tail_call_of(func)(fmap(_coconut_partial(iterT, func), layer))  #365 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #366 (line in Coconut source)
        if TYPE_CHECKING:  #366 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #366 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #366 (line in Coconut source)
            m = _coconut_sentinel  #366 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Effect):  #366 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_match_data_fields(_coconut_case_match_to_3, Effect, 'Effect', 1)  #366 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #366 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_29[0]  #366 (line in Coconut source)
                _coconut_case_match_check_3 = True  #366 (line in Coconut source)
        if _coconut_case_match_check_3:  #366 (line in Coconut source)
            m = _coconut_match_set_name_m  #366 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #366 (line in Coconut source)
            return _coconut_tail_call_of(onwards)(m, _coconut_partial(iterT, func))  #367 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #361 (line in Coconut source)
        if TYPE_CHECKING:  #361 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #361 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, Return) or _coconut.isinstance(_coconut_case_match_to_3, Step) or _coconut.isinstance(_coconut_case_match_to_3, Effect):  #361 (line in Coconut source)
                _coconut.match_already_handled()  #361 (line in Coconut source)
            else:  #361 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #361 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #361 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterT)  #357 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def iterTM(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> T.Any:  #370 (line in Coconut source)
    """
    iterTM :: (Functor f, Monad m, MonadTrans t, Monad (t m)) => (f (t m a) -> t m a) -> Stream f m a -> t m a
    """  #373 (line in Coconut source)
    _coconut_case_match_to_4 = expose(stream)  #374 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #375 (line in Coconut source)
    if TYPE_CHECKING:  #375 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #375 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #375 (line in Coconut source)
        r = _coconut_sentinel  #375 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Return):  #375 (line in Coconut source)
        _coconut_match_temp_30 = _coconut_match_data_fields(_coconut_case_match_to_4, Return, 'Return', 1)  #375 (line in Coconut source)
        if _coconut_match_temp_30 is not None:  #375 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_30[0]  #375 (line in Coconut source)
            _coconut_case_match_check_4 = True  #375 (line in Coconut source)
    if _coconut_case_match_check_4:  #375 (line in Coconut source)
        r = _coconut_match_set_name_r  #375 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #375 (line in Coconut source)
        return _coconut_tail_call_of(pure)(r)  #376 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #377 (line in Coconut source)
        if TYPE_CHECKING:  #377 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #377 (line in Coconut source)
            _coconut_match_set_name_layer = _coconut_sentinel  #377 (line in Coconut source)
            layer = _coconut_sentinel  #377 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Step):  #377 (line in Coconut source)
            _coconut_match_temp_31 = _coconut_match_data_fields(_coconut_case_match_to_4, Step, 'Step', 1)  #377 (line in Coconut source)
            if _coconut_match_temp_31 is not None:  #377 (line in Coconut source)
                _coconut_match_set_name_layer = _coconut_match_temp_31[0]  #377 (line in Coconut source)
                _coconut_case_match_check_4 = True  #377 (line in Coconut source)
        if _coconut_case_match_check_4:  #377 (line in Coconut source)
            layer = _coconut_match_set_name_layer  #377 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #377 (line in Coconut source)
            return _coconut_tail_call_of(func)(fmap(_coconut_partial(iterTM, func), layer))  #378 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #379 (line in Coconut source)
        if TYPE_CHECKING:  #379 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #379 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #379 (line in Coconut source)
            m = _coconut_sentinel  #379 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Effect):  #379 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_match_data_fields(_coconut_case_match_to_4, Effect, 'Effect', 1)  #379 (line in Coconut source)
            if _coconut_match_temp_32 is not None:  #379 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_32[0]  #379 (line in Coconut source)
                _coconut_case_match_check_4 = True  #379 (line in Coconut source)
        if _coconut_case_match_check_4:  #379 (line in Coconut source)
            m = _coconut_match_set_name_m  #379 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #379 (line in Coconut source)
            return _coconut_tail_call_of(onwards)(lift(m), _coconut_partial(iterTM, func))  #380 (line in Coconut source)


    if _coconut_case_match_check_4 is False:  #374 (line in Coconut source)
        if TYPE_CHECKING:  #374 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #374 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, Return) or _coconut.isinstance(_coconut_case_match_to_4, Step) or _coconut.isinstance(_coconut_case_match_to_4, Effect):  #374 (line in Coconut source)
                _coconut.match_already_handled()  #374 (line in Coconut source)
            else:  #374 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_4)  #374 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #374 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterTM)  #370 (line in Coconut source)


@_coconut_tco  #383 (line in Coconut source)
def run(stream: T.Any) -> T.Any:  #383 (line in Coconut source)
    """
    run :: Monad m => Stream m m r -> m r
    -- runs a stream whose steps are actions too
    """  #387 (line in Coconut source)
    _coconut_case_match_to_5 = expose(stream)  #388 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #389 (line in Coconut source)
    if TYPE_CHECKING:  #389 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #389 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #389 (line in Coconut source)
        r = _coconut_sentinel  #389 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Return):  #389 (line in Coconut source)
        _coconut_match_temp_33 = _coconut_match_data_fields(_coconut_case_match_to_5, Return, 'Return', 1)  #389 (line in Coconut source)
        if _coconut_match_temp_33 is not None:  #389 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_33[0]  #389 (line in Coconut source)
            _coconut_case_match_check_5 = True  #389 (line in Coconut source)
    if _coconut_case_match_check_5:  #389 (line in Coconut source)
        r = _coconut_match_set_name_r  #389 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #389 (line in Coconut source)
        return _coconut_tail_call_of(pure)(r)  #390 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #391 (line in Coconut source)
        if TYPE_CHECKING:  #391 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #391 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #391 (line in Coconut source)
            m = _coconut_sentinel  #391 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Step):  #391 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_match_data_fields(_coconut_case_match_to_5, Step, 'Step', 1)  #391 (line in Coconut source)
            if _coconut_match_temp_34 is not None:  #391 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_34[0]  #391 (line in Coconut source)
                _coconut_case_match_check_5 = True  #391 (line in Coconut source)
        if _coconut_case_match_check_5:  #391 (line in Coconut source)
            m = _coconut_match_set_name_m  #391 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #391 (line in Coconut source)
            return _coconut_tail_call_of(onwards)(m, run)  #392 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #393 (line in Coconut source)
        if TYPE_CHECKING:  #393 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #393 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #393 (line in Coconut source)
            m = _coconut_sentinel  #393 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Effect):  #393 (line in Coconut source)
            _coconut_match_temp_35 = _coconut_match_data_fields(_coconut_case_match_to_5, Effect, 'Effect', 1)  #393 (line in Coconut source)
            if _coconut_match_temp_35 is not None:  #393 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_35[0]  #393 (line in Coconut source)
                _coconut_case_match_check_5 = True  #393 (line in Coconut source)
        if _coconut_case_match_check_5:  #393 (line in Coconut source)
            m = _coconut_match_set_name_m  #393 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #393 (line in Coconut source)
            return _coconut_tail_call_of(onwards)(m, run)  #394 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #388 (line in Coconut source)
        if TYPE_CHECKING:  #388 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #388 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, Return) or _coconut.isinstance(_coconut_case_match_to_5, Step) or _coconut.isinstance(_coconut_case_match_to_5, Effect):  #388 (line in Coconut source)
                _coconut.match_already_handled()  #388 (line in Coconut source)
            else:  #388 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #388 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #388 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #383 (line in Coconut source)


@_coconut_tco  #397 (line in Coconut source)
def mapsM_(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> T.Any:  #397 (line in Coconut source)
    """
    mapsM_ :: (Functor f, Monad m) => (forall x. f x -> m x) -> Stream f m r -> m r
    -- runs an action for each step
    """  #401 (line in Coconut source)
    return _coconut_tail_call_of(run)(maps(func, stream))  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapsM_)  #397 (line in Coconut source)


def concats(stream: T.Any) -> _Any:  #405 (line in Coconut source)
    """
    concats :: (Monad m, Functor f) => Stream (Stream f m) m r -> Stream f m r
    -- joins a stream of streams
    """  #409 (line in Coconut source)
    return Delay(lambda: _concats(expose(stream)))  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concats)  #405 (line in Coconut source)


if TYPE_CHECKING:  #413 (line in Coconut source)
    @_coconut_tco  #413 (line in Coconut source)
    def _concats(stream: _Any) -> _Any:  #413 (line in Coconut source)

        if _coconut.isinstance(stream, Step):  #415 (line in Coconut source)
            inner = stream.layer  #415 (line in Coconut source)
            return (bind)(asStream(inner), concats)  #415 (line in Coconut source)
        if _coconut.isinstance(stream, Effect):  #416 (line in Coconut source)
            m = stream.action  #416 (line in Coconut source)
            return Effect(fmap(concats, m))  #416 (line in Coconut source)
        done = stream  #417 (line in Coconut source)
        return done  #417 (line in Coconut source)


else:  #413 (line in Coconut source)
    @_coconut_tco  #413 (line in Coconut source)
    @_coconut_match_params('1 stream', {"stream": '_Any', "return": '_Any'})  #413 (line in Coconut source)
    def _concats(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #413 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #413 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #413 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #413 (line in Coconut source)
        if not _coconut_match_check_3:  #415 (line in Coconut source)
            if _coconut_match_args_len == 1:  #415 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #415 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, Step):  #415 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_data_fields(_coconut_match_temp_36, Step, 'Step', 1)  #415 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #415 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_37[0]  #415 (line in Coconut source)
                        if not _coconut_match_kwargs:  #415 (line in Coconut source)
                            _coconut_match_check_3 = True  #415 (line in Coconut source)
            if _coconut_match_check_3:  #415 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #415 (line in Coconut source)

                return _coconut_tail_call_of((bind))(asStream(inner), concats)  #415 (line in Coconut source)

        if not _coconut_match_check_3:  #416 (line in Coconut source)
            if _coconut_match_args_len == 1:  #416 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #416 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, Effect):  #416 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_data_fields(_coconut_match_temp_38, Effect, 'Effect', 1)  #416 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #416 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_39[0]  #416 (line in Coconut source)
                        if not _coconut_match_kwargs:  #416 (line in Coconut source)
                            _coconut_match_check_3 = True  #416 (line in Coconut source)
            if _coconut_match_check_3:  #416 (line in Coconut source)
                m = _coconut_match_set_name_m  #416 (line in Coconut source)

                return Effect(fmap(concats, m))  #416 (line in Coconut source)

        if not _coconut_match_check_3:  #417 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("done" in _coconut_match_kwargs)):  #417 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("done")  #417 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_40  #417 (line in Coconut source)
                if not _coconut_match_kwargs:  #417 (line in Coconut source)
                    _coconut_match_check_3 = True  #417 (line in Coconut source)
            if _coconut_match_check_3:  #417 (line in Coconut source)
                done = _coconut_match_set_name_done  #417 (line in Coconut source)

                return done  #417 (line in Coconut source)



        if _coconut_match_check_3 is False:  #413 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _concats', _coconut_match_args, _coconut_match_kwargs)  #413 (line in Coconut source)




@_coconut_tco  #420 (line in Coconut source)
def intercalates(sep: T.Any, stream: T.Any) -> T.Any:  #420 (line in Coconut source)
    """
    intercalates :: (Monad m, Monad (t m), MonadTrans t) => t m x -> Stream (t m) m r -> t m r
    -- concats, with a stream (or an action of another transformer) between
    --  each and the next
    """  #425 (line in Coconut source)
    _coconut_case_match_to_6 = expose(stream)  #426 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #427 (line in Coconut source)
    if TYPE_CHECKING:  #427 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #427 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #427 (line in Coconut source)
        r = _coconut_sentinel  #427 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, Return):  #427 (line in Coconut source)
        _coconut_match_temp_41 = _coconut_match_data_fields(_coconut_case_match_to_6, Return, 'Return', 1)  #427 (line in Coconut source)
        if _coconut_match_temp_41 is not None:  #427 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_41[0]  #427 (line in Coconut source)
            _coconut_case_match_check_6 = True  #427 (line in Coconut source)
    if _coconut_case_match_check_6:  #427 (line in Coconut source)
        r = _coconut_match_set_name_r  #427 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #427 (line in Coconut source)
        return _coconut_tail_call_of(pure)(r)  #428 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #429 (line in Coconut source)
        if TYPE_CHECKING:  #429 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #429 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #429 (line in Coconut source)
            inner = _coconut_sentinel  #429 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Step):  #429 (line in Coconut source)
            _coconut_match_temp_42 = _coconut_match_data_fields(_coconut_case_match_to_6, Step, 'Step', 1)  #429 (line in Coconut source)
            if _coconut_match_temp_42 is not None:  #429 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_42[0]  #429 (line in Coconut source)
                _coconut_case_match_check_6 = True  #429 (line in Coconut source)
        if _coconut_case_match_check_6:  #429 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #429 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #429 (line in Coconut source)
            return _coconut_tail_call_of((bind))(inner, _coconut_partial(_intercalate_rest, sep))  #430 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #431 (line in Coconut source)
        if TYPE_CHECKING:  #431 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #431 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #431 (line in Coconut source)
            m = _coconut_sentinel  #431 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Effect):  #431 (line in Coconut source)
            _coconut_match_temp_43 = _coconut_match_data_fields(_coconut_case_match_to_6, Effect, 'Effect', 1)  #431 (line in Coconut source)
            if _coconut_match_temp_43 is not None:  #431 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_43[0]  #431 (line in Coconut source)
                _coconut_case_match_check_6 = True  #431 (line in Coconut source)
        if _coconut_case_match_check_6:  #431 (line in Coconut source)
            m = _coconut_match_set_name_m  #431 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #431 (line in Coconut source)
            return _coconut_tail_call_of((bind))(lift(m), _coconut_partial(intercalates, sep))  #432 (line in Coconut source)


    if _coconut_case_match_check_6 is False:  #426 (line in Coconut source)
        if TYPE_CHECKING:  #426 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #426 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, Return) or _coconut.isinstance(_coconut_case_match_to_6, Step) or _coconut.isinstance(_coconut_case_match_to_6, Effect):  #426 (line in Coconut source)
                _coconut.match_already_handled()  #426 (line in Coconut source)
            else:  #426 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_6)  #426 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_6)  #426 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(intercalates)  #420 (line in Coconut source)


@_coconut_tco  #435 (line in Coconut source)
def _intercalate_rest(sep: T.Any, stream: T.Any) -> T.Any:  #435 (line in Coconut source)
    _coconut_case_match_to_7 = expose(stream)  #436 (line in Coconut source)
    _coconut_case_match_check_7 = False  # type: _coconut.bool  #437 (line in Coconut source)
    if TYPE_CHECKING:  #437 (line in Coconut source)
        _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #437 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #437 (line in Coconut source)
        r = _coconut_sentinel  #437 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_7, Return):  #437 (line in Coconut source)
        _coconut_match_temp_44 = _coconut_match_data_fields(_coconut_case_match_to_7, Return, 'Return', 1)  #437 (line in Coconut source)
        if _coconut_match_temp_44 is not None:  #437 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_44[0]  #437 (line in Coconut source)
            _coconut_case_match_check_7 = True  #437 (line in Coconut source)
    if _coconut_case_match_check_7:  #437 (line in Coconut source)
        r = _coconut_match_set_name_r  #437 (line in Coconut source)
    if _coconut_case_match_check_7 is True:  #437 (line in Coconut source)
        return _coconut_tail_call_of(pure)(r)  #438 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #439 (line in Coconut source)
        if TYPE_CHECKING:  #439 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #439 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #439 (line in Coconut source)
            inner = _coconut_sentinel  #439 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Step):  #439 (line in Coconut source)
            _coconut_match_temp_45 = _coconut_match_data_fields(_coconut_case_match_to_7, Step, 'Step', 1)  #439 (line in Coconut source)
            if _coconut_match_temp_45 is not None:  #439 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_45[0]  #439 (line in Coconut source)
                _coconut_case_match_check_7 = True  #439 (line in Coconut source)
        if _coconut_case_match_check_7:  #439 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #439 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #439 (line in Coconut source)
            return _coconut_tail_call_of((bind))(((bind)(sep, (lambda _: inner))), _coconut_partial(_intercalate_rest, sep))  #440 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #441 (line in Coconut source)
        if TYPE_CHECKING:  #441 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #441 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #441 (line in Coconut source)
            m = _coconut_sentinel  #441 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Effect):  #441 (line in Coconut source)
            _coconut_match_temp_46 = _coconut_match_data_fields(_coconut_case_match_to_7, Effect, 'Effect', 1)  #441 (line in Coconut source)
            if _coconut_match_temp_46 is not None:  #441 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_46[0]  #441 (line in Coconut source)
                _coconut_case_match_check_7 = True  #441 (line in Coconut source)
        if _coconut_case_match_check_7:  #441 (line in Coconut source)
            m = _coconut_match_set_name_m  #441 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #441 (line in Coconut source)
            return _coconut_tail_call_of((bind))(lift(m), _coconut_partial(_intercalate_rest, sep))  #442 (line in Coconut source)


    # Transforming them:


    if _coconut_case_match_check_7 is False:  #436 (line in Coconut source)
        if TYPE_CHECKING:  #436 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #436 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, Return) or _coconut.isinstance(_coconut_case_match_to_7, Step) or _coconut.isinstance(_coconut_case_match_to_7, Effect):  #436 (line in Coconut source)
                _coconut.match_already_handled()  #436 (line in Coconut source)
            else:  #436 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_7)  #436 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_7)  #436 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_intercalate_rest)  #435 (line in Coconut source)


@_coconut_tco  #448 (line in Coconut source)
def maps(phi: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #448 (line in Coconut source)
    """
    maps :: (Monad m, Functor f) => (forall x. f x -> g x) -> Stream f m r -> Stream g m r
    -- changes each step
    """  #452 (line in Coconut source)
    return _coconut_tail_call_of(through)(_coconut_partial(maps, phi), _coconut_base_compose(phi, (Step, 0, False)), stream)  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maps)  #448 (line in Coconut source)


@_coconut_tco  #456 (line in Coconut source)
def mapsM(phi: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #456 (line in Coconut source)
    """
    mapsM :: (Monad m, Functor f) => (forall x. f x -> m (g x)) -> Stream f m r -> Stream g m r
    -- changes each step with an action
    """  #460 (line in Coconut source)
    return _coconut_tail_call_of(through)(_coconut_partial(mapsM, phi), lambda layer: Effect(fmap(Step, phi(layer))), stream)  #461 (line in Coconut source)


#: mapped :: (Monad m, Functor f) => (forall x. f x -> m (g x)) -> Stream f m r -> Stream g m r
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapsM)  #456 (line in Coconut source)


mapped = mapsM  #465 (line in Coconut source)

# (these only differ from the ones above in which functor they need to be able to map over)
mapsPost = maps  #468 (line in Coconut source)
mapsMPost = mapsM  #469 (line in Coconut source)
mappedPost = mapsM  #470 (line in Coconut source)
hoistUnexposed = hoist  #471 (line in Coconut source)


@_coconut_tco  #474 (line in Coconut source)
def _embed(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #474 (line in Coconut source)
    return _coconut_tail_call_of(through)(_coconut_partial(_embed, func), Step, stream, lambda m: (bind)(func(m), _coconut_partial(_embed, func)))  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_embed)  #474 (line in Coconut source)


@_coconut_tco  #478 (line in Coconut source)
def decompose(stream: T.Any) -> _Any:  #478 (line in Coconut source)
    """
    decompose :: (Monad m, Functor f) => Stream (Compose m f) m r -> Stream f m r
    """  #481 (line in Coconut source)
    return _coconut_tail_call_of(mapsM)(((lambda _coconut_obj: _coconut_obj.getCompose) if TYPE_CHECKING else _coconut.operator.attrgetter("getCompose")), stream)  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decompose)  #478 (line in Coconut source)


@_coconut_tco  #485 (line in Coconut source)
def distribute(stream: T.Any) -> T.Any:  #485 (line in Coconut source)
    """
    distribute :: (Monad m, Functor f, MonadTrans t, MFunctor t, Monad (t (Stream f m))) => Stream f (t m) r -> t (Stream f m) r
    -- moves the stream inside of the transformer that its actions are in
    """  #489 (line in Coconut source)
    _coconut_case_match_to_8 = expose(stream)  #490 (line in Coconut source)
    _coconut_case_match_check_8 = False  # type: _coconut.bool  #491 (line in Coconut source)
    if TYPE_CHECKING:  #491 (line in Coconut source)
        _coconut_case_match_to_8_orig = _coconut_case_match_to_8  #491 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #491 (line in Coconut source)
        r = _coconut_sentinel  #491 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_8, Return):  #491 (line in Coconut source)
        _coconut_match_temp_47 = _coconut_match_data_fields(_coconut_case_match_to_8, Return, 'Return', 1)  #491 (line in Coconut source)
        if _coconut_match_temp_47 is not None:  #491 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_47[0]  #491 (line in Coconut source)
            _coconut_case_match_check_8 = True  #491 (line in Coconut source)
    if _coconut_case_match_check_8:  #491 (line in Coconut source)
        r = _coconut_match_set_name_r  #491 (line in Coconut source)
    if _coconut_case_match_check_8 is True:  #491 (line in Coconut source)
        return _coconut_tail_call_of(lift)(Return(r))  #492 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #493 (line in Coconut source)
        if TYPE_CHECKING:  #493 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #493 (line in Coconut source)
            _coconut_match_set_name_layer = _coconut_sentinel  #493 (line in Coconut source)
            layer = _coconut_sentinel  #493 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_8, Step):  #493 (line in Coconut source)
            _coconut_match_temp_48 = _coconut_match_data_fields(_coconut_case_match_to_8, Step, 'Step', 1)  #493 (line in Coconut source)
            if _coconut_match_temp_48 is not None:  #493 (line in Coconut source)
                _coconut_match_set_name_layer = _coconut_match_temp_48[0]  #493 (line in Coconut source)
                _coconut_case_match_check_8 = True  #493 (line in Coconut source)
        if _coconut_case_match_check_8:  #493 (line in Coconut source)
            layer = _coconut_match_set_name_layer  #493 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #493 (line in Coconut source)
            return _coconut_tail_call_of(join)(lift(Step(fmap(_coconut_base_compose(distribute, (Return, 0, False)), layer))))  #494 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #495 (line in Coconut source)
        if TYPE_CHECKING:  #495 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #495 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #495 (line in Coconut source)
            m = _coconut_sentinel  #495 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_8, Effect):  #495 (line in Coconut source)
            _coconut_match_temp_49 = _coconut_match_data_fields(_coconut_case_match_to_8, Effect, 'Effect', 1)  #495 (line in Coconut source)
            if _coconut_match_temp_49 is not None:  #495 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_49[0]  #495 (line in Coconut source)
                _coconut_case_match_check_8 = True  #495 (line in Coconut source)
        if _coconut_case_match_check_8:  #495 (line in Coconut source)
            m = _coconut_match_set_name_m  #495 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #495 (line in Coconut source)
            return _coconut_tail_call_of((bind))(hoist(lift, m), distribute)  #496 (line in Coconut source)


    # Splitting them:


    if _coconut_case_match_check_8 is False:  #490 (line in Coconut source)
        if TYPE_CHECKING:  #490 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #490 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_8, Return) or _coconut.isinstance(_coconut_case_match_to_8, Step) or _coconut.isinstance(_coconut_case_match_to_8, Effect):  #490 (line in Coconut source)
                _coconut.match_already_handled()  #490 (line in Coconut source)
            else:  #490 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_8)  #490 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_8)  #490 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(distribute)  #485 (line in Coconut source)


def splitsAt(n: int, stream: T.Any) -> _Any:  #502 (line in Coconut source)
    """
    splitsAt :: (Monad m, Functor f) => Int -> Stream f m r -> Stream f m (Stream f m r)
    -- the first n steps, resulting in the rest
    """  #506 (line in Coconut source)
    return Return(asStream(stream)) if n <= 0 else Delay(lambda: _splits_at(n, expose(stream)))  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitsAt)  #502 (line in Coconut source)


if TYPE_CHECKING:  #510 (line in Coconut source)
    def _splits_at(n: int, stream: _Any) -> _Any:  #510 (line in Coconut source)

        if _coconut.isinstance(stream, Step):  #512 (line in Coconut source)
            layer = stream.layer  #512 (line in Coconut source)
            return Step(fmap(_coconut_partial(splitsAt, n - 1), layer))  #512 (line in Coconut source)
        if _coconut.isinstance(stream, Effect):  #513 (line in Coconut source)
            m = stream.action  #513 (line in Coconut source)
            return Effect(fmap(_coconut_partial(splitsAt, n), m))  #513 (line in Coconut source)
        done = stream  #514 (line in Coconut source)
        return Return(done)  #514 (line in Coconut source)


else:  #510 (line in Coconut source)
    @_coconut_match_params('2 n, stream', {"n": 'int', "stream": '_Any', "return": '_Any'})  #510 (line in Coconut source)
    def _splits_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #510 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #510 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #510 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #510 (line in Coconut source)
        if not _coconut_match_check_4:  #512 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #512 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #512 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1]  #512 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, Step):  #512 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_data_fields(_coconut_match_temp_50, Step, 'Step', 1)  #512 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #512 (line in Coconut source)
                        _coconut_match_set_name_layer = _coconut_match_temp_51[0]  #512 (line in Coconut source)
                        if not _coconut_match_kwargs:  #512 (line in Coconut source)
                            _coconut_match_check_4 = True  #512 (line in Coconut source)
            if _coconut_match_check_4:  #512 (line in Coconut source)
                n = _coconut_match_set_name_n  #512 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #512 (line in Coconut source)

                return Step(fmap(_coconut_partial(splitsAt, n - 1), layer))  #512 (line in Coconut source)

        if not _coconut_match_check_4:  #513 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #513 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #513 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1]  #513 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_52, Effect):  #513 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_data_fields(_coconut_match_temp_52, Effect, 'Effect', 1)  #513 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #513 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_53[0]  #513 (line in Coconut source)
                        if not _coconut_match_kwargs:  #513 (line in Coconut source)
                            _coconut_match_check_4 = True  #513 (line in Coconut source)
            if _coconut_match_check_4:  #513 (line in Coconut source)
                n = _coconut_match_set_name_n  #513 (line in Coconut source)
                m = _coconut_match_set_name_m  #513 (line in Coconut source)

                return Effect(fmap(_coconut_partial(splitsAt, n), m))  #513 (line in Coconut source)

        if not _coconut_match_check_4:  #514 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #514 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #514 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_54  #514 (line in Coconut source)
                if not _coconut_match_kwargs:  #514 (line in Coconut source)
                    _coconut_match_check_4 = True  #514 (line in Coconut source)
            if _coconut_match_check_4:  #514 (line in Coconut source)
                done = _coconut_match_set_name_done  #514 (line in Coconut source)

                return Return(done)  #514 (line in Coconut source)



        if _coconut_match_check_4 is False:  #510 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _splits_at', _coconut_match_args, _coconut_match_kwargs)  #510 (line in Coconut source)




@_coconut_tco  #517 (line in Coconut source)
def takes(n: int, stream: T.Any) -> _Any:  #517 (line in Coconut source)
    """
    takes :: (Monad m, Functor f) => Int -> Stream f m r -> Stream f m ()
    """  #520 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(const(()), splitsAt(n, stream))  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takes)  #517 (line in Coconut source)


def chunksOf(n: int, stream: T.Any) -> _Any:  #524 (line in Coconut source)
    """
    chunksOf :: (Monad m, Functor f) => Int -> Stream f m r -> Stream (Stream f m) m r
    -- a stream of streams, each of n steps
    """  #528 (line in Coconut source)
    return Delay(lambda: _chunks_of(n, expose(stream)))  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunksOf)  #524 (line in Coconut source)


if TYPE_CHECKING:  #532 (line in Coconut source)
    def _chunks_of(n: int, stream: _Any) -> _Any:  #532 (line in Coconut source)

        if _coconut.isinstance(stream, Step):  #534 (line in Coconut source)
            layer = stream.layer  #534 (line in Coconut source)
            return Step(  #534 (line in Coconut source)
                fmap(_coconut_partial(chunksOf, n), Step(fmap(_coconut_partial(splitsAt, n - 1), layer))))  #535 (line in Coconut source)
        if _coconut.isinstance(stream, Effect):  #537 (line in Coconut source)
            m = stream.action  #537 (line in Coconut source)
            return Effect(fmap(_coconut_partial(chunksOf, n), m))  #537 (line in Coconut source)
        done = stream  #538 (line in Coconut source)
        return done  #538 (line in Coconut source)


else:  #532 (line in Coconut source)
    @_coconut_match_params('2 n, stream', {"n": 'int', "stream": '_Any', "return": '_Any'})  #532 (line in Coconut source)
    def _chunks_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #532 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #532 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #532 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #532 (line in Coconut source)
        if not _coconut_match_check_5:  #534 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #534 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #534 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1]  #534 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, Step):  #534 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_data_fields(_coconut_match_temp_55, Step, 'Step', 1)  #534 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #534 (line in Coconut source)
                        _coconut_match_set_name_layer = _coconut_match_temp_56[0]  #534 (line in Coconut source)
                        if not _coconut_match_kwargs:  #534 (line in Coconut source)
                            _coconut_match_check_5 = True  #534 (line in Coconut source)
            if _coconut_match_check_5:  #534 (line in Coconut source)
                n = _coconut_match_set_name_n  #534 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #534 (line in Coconut source)

                return Step(  #534 (line in Coconut source)
                    fmap(_coconut_partial(chunksOf, n), Step(fmap(_coconut_partial(splitsAt, n - 1), layer))))  #535 (line in Coconut source)

        if not _coconut_match_check_5:  #537 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #537 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #537 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1]  #537 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, Effect):  #537 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_data_fields(_coconut_match_temp_57, Effect, 'Effect', 1)  #537 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #537 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_58[0]  #537 (line in Coconut source)
                        if not _coconut_match_kwargs:  #537 (line in Coconut source)
                            _coconut_match_check_5 = True  #537 (line in Coconut source)
            if _coconut_match_check_5:  #537 (line in Coconut source)
                n = _coconut_match_set_name_n  #537 (line in Coconut source)
                m = _coconut_match_set_name_m  #537 (line in Coconut source)

                return Effect(fmap(_coconut_partial(chunksOf, n), m))  #537 (line in Coconut source)

        if not _coconut_match_check_5:  #538 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #538 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #538 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_59  #538 (line in Coconut source)
                if not _coconut_match_kwargs:  #538 (line in Coconut source)
                    _coconut_match_check_5 = True  #538 (line in Coconut source)
            if _coconut_match_check_5:  #538 (line in Coconut source)
                done = _coconut_match_set_name_done  #538 (line in Coconut source)

                return done  #538 (line in Coconut source)



        if _coconut_match_check_5 is False:  #532 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _chunks_of', _coconut_match_args, _coconut_match_kwargs)  #532 (line in Coconut source)




def cutoff(n: int, stream: T.Any) -> _Any:  #541 (line in Coconut source)
    """
    cutoff :: (Monad m, Functor f) => Int -> Stream f m r -> Stream f m (Maybe r)
    -- at most n steps, resulting in Nothing if there were more
    """  #545 (line in Coconut source)
    return Return(nothing) if n == 0 else Delay(lambda: _cutoff(n, expose(stream)))  #546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cutoff)  #541 (line in Coconut source)


if TYPE_CHECKING:  #549 (line in Coconut source)
    @_coconut_tco  #549 (line in Coconut source)
    def _cutoff(n: int, stream: _Any) -> _Any:  #549 (line in Coconut source)

        if _coconut.isinstance(stream, Step):  #551 (line in Coconut source)
            layer = stream.layer  #551 (line in Coconut source)
            return Step(fmap(_coconut_partial(cutoff, n - 1), layer))  #551 (line in Coconut source)
        if _coconut.isinstance(stream, Effect):  #552 (line in Coconut source)
            m = stream.action  #552 (line in Coconut source)
            return Effect(fmap(_coconut_partial(cutoff, n), m))  #552 (line in Coconut source)
        done = stream  #553 (line in Coconut source)
        return fmap(Just, done)  #553 (line in Coconut source)


else:  #549 (line in Coconut source)
    @_coconut_tco  #549 (line in Coconut source)
    @_coconut_match_params('2 n, stream', {"n": 'int', "stream": '_Any', "return": '_Any'})  #549 (line in Coconut source)
    def _cutoff(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #549 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #549 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #549 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #549 (line in Coconut source)
        if not _coconut_match_check_6:  #551 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #551 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #551 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1]  #551 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, Step):  #551 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_data_fields(_coconut_match_temp_60, Step, 'Step', 1)  #551 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #551 (line in Coconut source)
                        _coconut_match_set_name_layer = _coconut_match_temp_61[0]  #551 (line in Coconut source)
                        if not _coconut_match_kwargs:  #551 (line in Coconut source)
                            _coconut_match_check_6 = True  #551 (line in Coconut source)
            if _coconut_match_check_6:  #551 (line in Coconut source)
                n = _coconut_match_set_name_n  #551 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #551 (line in Coconut source)

                return Step(fmap(_coconut_partial(cutoff, n - 1), layer))  #551 (line in Coconut source)

        if not _coconut_match_check_6:  #552 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #552 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #552 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1]  #552 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_62, Effect):  #552 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_data_fields(_coconut_match_temp_62, Effect, 'Effect', 1)  #552 (line in Coconut source)
                    if _coconut_match_temp_63 is not None:  #552 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_63[0]  #552 (line in Coconut source)
                        if not _coconut_match_kwargs:  #552 (line in Coconut source)
                            _coconut_match_check_6 = True  #552 (line in Coconut source)
            if _coconut_match_check_6:  #552 (line in Coconut source)
                n = _coconut_match_set_name_n  #552 (line in Coconut source)
                m = _coconut_match_set_name_m  #552 (line in Coconut source)

                return Effect(fmap(_coconut_partial(cutoff, n), m))  #552 (line in Coconut source)

        if not _coconut_match_check_6:  #553 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #553 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #553 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_64  #553 (line in Coconut source)
                if not _coconut_match_kwargs:  #553 (line in Coconut source)
                    _coconut_match_check_6 = True  #553 (line in Coconut source)
            if _coconut_match_check_6:  #553 (line in Coconut source)
                done = _coconut_match_set_name_done  #553 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(Just, done)  #553 (line in Coconut source)



        if _coconut_match_check_6 is False:  #549 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _cutoff', _coconut_match_args, _coconut_match_kwargs)  #549 (line in Coconut source)




def groups(stream: T.Any) -> _Any:  #556 (line in Coconut source)
    """
    groups :: (Monad m, Functor f, Functor g) => Stream (Sum f g) m r -> Stream (Sum (Stream f m) (Stream g m)) m r
    -- puts consecutive steps of the same kind together
    """  #560 (line in Coconut source)
    return Delay(lambda: _groups(expose(stream)))  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groups)  #556 (line in Coconut source)


if TYPE_CHECKING:  #564 (line in Coconut source)
    def _groups(stream: _Any) -> _Any:  #564 (line in Coconut source)

        if _coconut.isinstance(stream, Step) and _coconut.bool():  #566 (line in Coconut source)
            side = _coconut_sentinel  #566 (line in Coconut source)
            whole = stream  #566 (line in Coconut source)
            return Step(  #566 (line in Coconut source)
                type(side)(fmap(groups, _only(type(side), whole))))  #567 (line in Coconut source)
        if _coconut.isinstance(stream, Effect):  #569 (line in Coconut source)
            m = stream.action  #569 (line in Coconut source)
            return Effect(fmap(groups, m))  #569 (line in Coconut source)
        done = _coconut_sentinel  #570 (line in Coconut source)
        return done  #570 (line in Coconut source)


else:  #564 (line in Coconut source)
    @_coconut_match_params('1 stream', {"stream": '_Any', "return": '_Any'})  #564 (line in Coconut source)
    def _groups(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #564 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #564 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #564 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #564 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #564 (line in Coconut source)
        if not _coconut_match_check_7:  #566 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #566 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("whole" in _coconut_match_kwargs)):  #566 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("whole")  #566 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_65, Step):  #566 (line in Coconut source)
                    _coconut_match_set_name_whole = _coconut_match_temp_65  #566 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_data_fields(_coconut_match_temp_65, Step, 'Step', 1)  #566 (line in Coconut source)
                    if (_coconut_match_temp_66 is not None) and ((isinstance)(_coconut_match_temp_66[0], (InL, InR))):  #566 (line in Coconut source)
                        _coconut_match_set_name_side = _coconut_match_temp_66[0]  #566 (line in Coconut source)
                        if not _coconut_match_kwargs:  #566 (line in Coconut source)
                            _coconut_match_check_7 = True  #566 (line in Coconut source)
            if _coconut_match_check_7:  #566 (line in Coconut source)
                whole = _coconut_match_set_name_whole  #566 (line in Coconut source)
                side = _coconut_match_set_name_side  #566 (line in Coconut source)

                return Step(  #566 (line in Coconut source)
                    type(side)(fmap(groups, _only(type(side), whole))))  #567 (line in Coconut source)

        if not _coconut_match_check_7:  #569 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #569 (line in Coconut source)
            if _coconut_match_args_len == 1:  #569 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0]  #569 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_67, Effect):  #569 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_data_fields(_coconut_match_temp_67, Effect, 'Effect', 1)  #569 (line in Coconut source)
                    if _coconut_match_temp_68 is not None:  #569 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_68[0]  #569 (line in Coconut source)
                        if not _coconut_match_kwargs:  #569 (line in Coconut source)
                            _coconut_match_check_7 = True  #569 (line in Coconut source)
            if _coconut_match_check_7:  #569 (line in Coconut source)
                m = _coconut_match_set_name_m  #569 (line in Coconut source)

                return Effect(fmap(groups, m))  #569 (line in Coconut source)

        if not _coconut_match_check_7:  #570 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #570 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("done" in _coconut_match_kwargs)):  #570 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("done")  #570 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_69  #570 (line in Coconut source)
                if not _coconut_match_kwargs:  #570 (line in Coconut source)
                    _coconut_match_check_7 = True  #570 (line in Coconut source)
            if _coconut_match_check_7:  #570 (line in Coconut source)
                done = _coconut_match_set_name_done  #570 (line in Coconut source)

                return done  #570 (line in Coconut source)



        if _coconut_match_check_7 is False:  #564 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _groups', _coconut_match_args, _coconut_match_kwargs)  #564 (line in Coconut source)




def _only(side: type, stream: T.Any) -> _Any:  #573 (line in Coconut source)
    """The steps of a stream up to the first that's of the other kind, resulting in the rest."""  #574 (line in Coconut source)
    return Delay(lambda: _of_side(side, expose(stream)))  #575 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_only)  #573 (line in Coconut source)


if TYPE_CHECKING:  #578 (line in Coconut source)
    def _of_side(side: type, stream: _Any) -> _Any:  #578 (line in Coconut source)

        if _coconut.isinstance(stream, Step):  #582 (line in Coconut source)
            layer = stream.layer  #582 (line in Coconut source)
            if (isinstance)(layer, side):  #582 (line in Coconut source)
                return Step(fmap(_coconut_partial(_only, side), layer.x))  #583 (line in Coconut source)
        if _coconut.isinstance(stream, Effect):  #584 (line in Coconut source)
            m = stream.action  #584 (line in Coconut source)
            return Effect(fmap(_coconut_partial(_only, side), m))  #584 (line in Coconut source)
        rest = _coconut_sentinel  #585 (line in Coconut source)
        return Return(rest)  #585 (line in Coconut source)


# Zipping and unzipping them:


else:  #578 (line in Coconut source)
    @_coconut_match_params('2 side, stream', {"side": 'type', "stream": '_Any', "return": '_Any'})  #578 (line in Coconut source)
    def _of_side(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #578 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #578 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #578 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #578 (line in Coconut source)
        if not _coconut_match_check_8:  #580 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("side" not in _coconut_match_kwargs):  #580 (line in Coconut source)
                _coconut_match_set_name_side = _coconut_match_args[0]  #580 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1]  #580 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_70, Step):  #580 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_data_fields(_coconut_match_temp_70, Step, 'Step', 1)  #580 (line in Coconut source)
                    if _coconut_match_temp_71 is not None:  #580 (line in Coconut source)
                        _coconut_match_set_name_layer = _coconut_match_temp_71[0]  #580 (line in Coconut source)
                        if not _coconut_match_kwargs:  #580 (line in Coconut source)
                            _coconut_match_check_8 = True  #580 (line in Coconut source)
            if _coconut_match_check_8:  #580 (line in Coconut source)
                side = _coconut_match_set_name_side  #580 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #580 (line in Coconut source)
                if (isinstance)(layer, side):  #582 (line in Coconut source)

                    return Step(fmap(_coconut_partial(_only, side), layer.x))  #583 (line in Coconut source)
                else:  #582 (line in Coconut source)
                    _coconut_match_check_8 = False  #580 (line in Coconut source)

        if not _coconut_match_check_8:  #584 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("side" not in _coconut_match_kwargs):  #584 (line in Coconut source)
                _coconut_match_set_name_side = _coconut_match_args[0]  #584 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[1]  #584 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_72, Effect):  #584 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_data_fields(_coconut_match_temp_72, Effect, 'Effect', 1)  #584 (line in Coconut source)
                    if _coconut_match_temp_73 is not None:  #584 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_73[0]  #584 (line in Coconut source)
                        if not _coconut_match_kwargs:  #584 (line in Coconut source)
                            _coconut_match_check_8 = True  #584 (line in Coconut source)
            if _coconut_match_check_8:  #584 (line in Coconut source)
                side = _coconut_match_set_name_side  #584 (line in Coconut source)
                m = _coconut_match_set_name_m  #584 (line in Coconut source)

                return Effect(fmap(_coconut_partial(_only, side), m))  #584 (line in Coconut source)

        if not _coconut_match_check_8:  #585 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #585 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #585 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_74  #585 (line in Coconut source)
                if not _coconut_match_kwargs:  #585 (line in Coconut source)
                    _coconut_match_check_8 = True  #585 (line in Coconut source)
            if _coconut_match_check_8:  #585 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #585 (line in Coconut source)

                return Return(rest)  #585 (line in Coconut source)






        if _coconut_match_check_8 is False:  #578 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _of_side', _coconut_match_args, _coconut_match_kwargs)  #578 (line in Coconut source)




def zipsWith_(phi: T.Any, first: T.Any, second: T.Any) -> _Any:  #591 (line in Coconut source)
    """
    zipsWith' :: Monad m => (forall x y p. (x -> y -> p) -> f x -> g y -> h p) -> Stream f m r -> Stream g m r -> Stream h m r
    -- phi combines two steps, given a function that combines what comes after them
    """  #595 (line in Coconut source)
    return Delay(lambda: _zips_first(phi, expose(first), second))  #596 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipsWith_)  #591 (line in Coconut source)


if TYPE_CHECKING:  #599 (line in Coconut source)
    @_coconut_tco  #599 (line in Coconut source)
    def _zips_first(phi: T.Any, first: _Any, second: _Any) -> _Any:  #599 (line in Coconut source)

        if _coconut.isinstance(first, Step):  #601 (line in Coconut source)
            _coconut_case_first_0 = first  #601 (line in Coconut source)
            return _zips_second(phi, _coconut_case_first_0, expose(second))  #601 (line in Coconut source)
        if _coconut.isinstance(first, Effect):  #602 (line in Coconut source)
            m = first.action  #602 (line in Coconut source)
            return Effect(fmap(_coconut_complex_partial(zipsWith_, {0: phi, 2: second}, 3, ()), m))  #602 (line in Coconut source)
        done = first  #603 (line in Coconut source)
        return done  #603 (line in Coconut source)


else:  #599 (line in Coconut source)
    @_coconut_tco  #599 (line in Coconut source)
    @_coconut_match_params('0 phi, first, second', {"phi": 'T.Any', "first": '_Any', "second": '_Any', "return": '_Any'})  #599 (line in Coconut source)
    def _zips_first(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #599 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #599 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #599 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #599 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #599 (line in Coconut source)
        if not _coconut_match_check_9:  #601 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #601 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("phi" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("first" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("second" in _coconut_match_kwargs)):  #601 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("phi")  #601 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("first")  #601 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("second")  #601 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_76, Step):  #601 (line in Coconut source)
                    _coconut_match_set_name_phi = _coconut_match_temp_75  #601 (line in Coconut source)
                    _coconut_match_set_name_first = _coconut_match_temp_76  #601 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_data_fields(_coconut_match_temp_76, Step, 'Step', 1)  #601 (line in Coconut source)
                    _coconut_match_set_name_second = _coconut_match_temp_77  #601 (line in Coconut source)
                    if _coconut_match_temp_78 is not None:  #601 (line in Coconut source)
                        if not _coconut_match_kwargs:  #601 (line in Coconut source)
                            _coconut_match_check_9 = True  #601 (line in Coconut source)
            if _coconut_match_check_9:  #601 (line in Coconut source)
                phi = _coconut_match_set_name_phi  #601 (line in Coconut source)
                first = _coconut_match_set_name_first  #601 (line in Coconut source)
                second = _coconut_match_set_name_second  #601 (line in Coconut source)

                return _coconut_tail_call_of(_zips_second)(phi, first, expose(second))  #601 (line in Coconut source)

        if not _coconut_match_check_9:  #602 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #602 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("phi" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("second" in _coconut_match_kwargs)):  #602 (line in Coconut source)
                _coconut_match_set_name_phi = _coconut_match_args[0]  #602 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[1]  #602 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("second")  #602 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_79, Effect):  #602 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_data_fields(_coconut_match_temp_79, Effect, 'Effect', 1)  #602 (line in Coconut source)
                    _coconut_match_set_name_second = _coconut_match_temp_80  #602 (line in Coconut source)
                    if _coconut_match_temp_81 is not None:  #602 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_81[0]  #602 (line in Coconut source)
                        if not _coconut_match_kwargs:  #602 (line in Coconut source)
                            _coconut_match_check_9 = True  #602 (line in Coconut source)
            if _coconut_match_check_9:  #602 (line in Coconut source)
                phi = _coconut_match_set_name_phi  #602 (line in Coconut source)
                m = _coconut_match_set_name_m  #602 (line in Coconut source)
                second = _coconut_match_set_name_second  #602 (line in Coconut source)

                return Effect(fmap(_coconut_complex_partial(zipsWith_, {0: phi, 2: second}, 3, ()), m))  #602 (line in Coconut source)

        if not _coconut_match_check_9:  #603 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #603 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("done" not in _coconut_match_kwargs):  #603 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_args[1]  #603 (line in Coconut source)
                if not _coconut_match_kwargs:  #603 (line in Coconut source)
                    _coconut_match_check_9 = True  #603 (line in Coconut source)
            if _coconut_match_check_9:  #603 (line in Coconut source)
                done = _coconut_match_set_name_done  #603 (line in Coconut source)

                return done  #603 (line in Coconut source)



        if _coconut_match_check_9 is False:  #599 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _zips_first', _coconut_match_args, _coconut_match_kwargs)  #599 (line in Coconut source)




if TYPE_CHECKING:  #606 (line in Coconut source)
    def _zips_second(phi: T.Any, first: _Any, second: _Any) -> _Any:  #606 (line in Coconut source)

        if _coconut.isinstance(first, Step) and _coconut.isinstance(second, Step):  #608 (line in Coconut source)
            f = first.layer  #608 (line in Coconut source)
            g = second.layer  #608 (line in Coconut source)
            return Step(phi(_coconut_partial(zipsWith_, phi), f, g))  #608 (line in Coconut source)
        if _coconut.isinstance(second, Effect):  #609 (line in Coconut source)
            m = second.action  #609 (line in Coconut source)
            return Effect(fmap(_coconut_partial(zipsWith_, phi, first), m))  #609 (line in Coconut source)
        done = second  #610 (line in Coconut source)
        return done  #610 (line in Coconut source)


else:  #606 (line in Coconut source)
    @_coconut_match_params('3 phi, first, second', {"phi": 'T.Any', "first": '_Any', "second": '_Any', "return": '_Any'})  #606 (line in Coconut source)
    def _zips_second(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #606 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #606 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #606 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #606 (line in Coconut source)
        if not _coconut_match_check_10:  #608 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("phi" not in _coconut_match_kwargs):  #608 (line in Coconut source)
                _coconut_match_set_name_phi = _coconut_match_args[0]  #608 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[1]  #608 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[2]  #608 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_82, Step)) and (_coconut.isinstance(_coconut_match_temp_83, Step)):  #608 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_data_fields(_coconut_match_temp_82, Step, 'Step', 1)  #608 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_data_fields(_coconut_match_temp_83, Step, 'Step', 1)  #608 (line in Coconut source)
                    if (_coconut_match_temp_84 is not None) and (_coconut_match_temp_85 is not None):  #608 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_84[0]  #608 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_85[0]  #608 (line in Coconut source)
                        if not _coconut_match_kwargs:  #608 (line in Coconut source)
                            _coconut_match_check_10 = True  #608 (line in Coconut source)
            if _coconut_match_check_10:  #608 (line in Coconut source)
                phi = _coconut_match_set_name_phi  #608 (line in Coconut source)
                f = _coconut_match_set_name_f  #608 (line in Coconut source)
                g = _coconut_match_set_name_g  #608 (line in Coconut source)

                return Step(phi(_coconut_partial(zipsWith_, phi), f, g))  #608 (line in Coconut source)

        if not _coconut_match_check_10:  #609 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("phi" not in _coconut_match_kwargs) and ("first" not in _coconut_match_kwargs):  #609 (line in Coconut source)
                _coconut_match_set_name_phi = _coconut_match_args[0]  #609 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_match_args[1]  #609 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[2]  #609 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_86, Effect):  #609 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_data_fields(_coconut_match_temp_86, Effect, 'Effect', 1)  #609 (line in Coconut source)
                    if _coconut_match_temp_87 is not None:  #609 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_87[0]  #609 (line in Coconut source)
                        if not _coconut_match_kwargs:  #609 (line in Coconut source)
                            _coconut_match_check_10 = True  #609 (line in Coconut source)
            if _coconut_match_check_10:  #609 (line in Coconut source)
                phi = _coconut_match_set_name_phi  #609 (line in Coconut source)
                first = _coconut_match_set_name_first  #609 (line in Coconut source)
                m = _coconut_match_set_name_m  #609 (line in Coconut source)

                return Effect(fmap(_coconut_partial(zipsWith_, phi, first), m))  #609 (line in Coconut source)

        if not _coconut_match_check_10:  #610 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #610 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #610 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_88  #610 (line in Coconut source)
                if not _coconut_match_kwargs:  #610 (line in Coconut source)
                    _coconut_match_check_10 = True  #610 (line in Coconut source)
            if _coconut_match_check_10:  #610 (line in Coconut source)
                done = _coconut_match_set_name_done  #610 (line in Coconut source)

                return done  #610 (line in Coconut source)



        if _coconut_match_check_10 is False:  #606 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _zips_second', _coconut_match_args, _coconut_match_kwargs)  #606 (line in Coconut source)




@_coconut_tco  #613 (line in Coconut source)
def zipsWith(phi: _coconut.typing.Callable[[T.Any, T.Any], T.Any], first: T.Any, second: T.Any) -> _Any:  #613 (line in Coconut source)
    """
    zipsWith :: (Monad m, Functor h) => (forall x y. f x -> g y -> h (x, y)) -> Stream f m r -> Stream g m r -> Stream h m r
    """  #616 (line in Coconut source)
    return _coconut_tail_call_of(zipsWith_)(lambda after, f, g: fmap(lambda both: after(*both), phi(f, g)), first, second)  #617 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipsWith)  #613 (line in Coconut source)


@_coconut_tco  #620 (line in Coconut source)
def zips(first: T.Any, second: T.Any) -> _Any:  #620 (line in Coconut source)
    """
    zips :: (Monad m, Functor f, Functor g) => Stream f m r -> Stream g m r -> Stream (Compose f g) m r
    """  #623 (line in Coconut source)
    return _coconut_tail_call_of(zipsWith_)(  #624 (line in Coconut source)
        lambda after, f, g: Compose(fmap(lambda x: fmap(_coconut_partial(after, x), g), f)), first, second)  #625 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zips)  #620 (line in Coconut source)


@_coconut_tco  #629 (line in Coconut source)
def interleaves(first: T.Any, second: T.Any) -> _Any:  #629 (line in Coconut source)
    """
    interleaves :: (Monad m, Applicative h) => Stream h m r -> Stream h m r -> Stream h m r
    -- combines the steps with liftA2, which is what alt does
    """  #633 (line in Coconut source)
    return _coconut_tail_call_of(zipsWith_)(liftA2, first, second)  #634 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interleaves)  #629 (line in Coconut source)


if TYPE_CHECKING:  #637 (line in Coconut source)
    @_coconut_tco  #637 (line in Coconut source)
    def switch(side: Sum) -> Sum:  #637 (line in Coconut source)
        """
    switch :: Sum f g r -> Sum g f r
    """  #637 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #637 (line in Coconut source)
            if _coconut.isinstance(side, _coconut.unhandled_data_type(InL, 1)[0] or InL) or _coconut.isinstance(side, _coconut.unhandled_data_type(InR, 1)[0] or InR):  #637 (line in Coconut source)
                pass  #637 (line in Coconut source)
            else:  #637 (line in Coconut source)
                _coconut.match_must_be_total(side)  #637 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, InL, 'InL', 1)  # type: _coconut_matched_fields  #642 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, InR, 'InR', 1)  # type: _coconut_matched_fields  #643 (line in Coconut source)
        if _coconut.isinstance(side, InL):  #642 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(InL)(side))[0]  #642 (line in Coconut source)
            return InR(_coconut_case_x_0)  #642 (line in Coconut source)
        if _coconut.isinstance(side, InR):  #643 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(InR)(side))[0]  #643 (line in Coconut source)
            return InL(_coconut_case_x_1)  #643 (line in Coconut source)


        # (a stream over another stream gives the outer one's steps as steps, and
        # the inner one's as actions, which is what lift makes them)
        raise _coconut.NotImplementedError  #637 (line in Coconut source)
else:  #637 (line in Coconut source)
    @_coconut_tco  #637 (line in Coconut source)
    @_coconut_match_params('1 side', {"side": 'Sum', "return": 'Sum'})  #637 (line in Coconut source)
    def switch(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #637 (line in Coconut source)
        """
    switch :: Sum f g r -> Sum g f r
    """  #637 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #637 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #637 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #637 (line in Coconut source)
        if not _coconut_match_check_11:  #642 (line in Coconut source)
            if _coconut_match_args_len == 1:  #642 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[0]  #642 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_89, InL):  #642 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_match_fields(_coconut_match_temp_89, InL, 'InL', 1)  # type: _coconut_matched_fields  #642 (line in Coconut source)
                    if _coconut_match_temp_90 is not None:  #642 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_90[0]  #642 (line in Coconut source)
                        if not _coconut_match_kwargs:  #642 (line in Coconut source)
                            _coconut_match_check_11 = True  #642 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_90 is None:  #642 (line in Coconut source)
                        _coconut_match_check_11 = None  #642 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_89, InL, 'InL', 1, ())  #642 (line in Coconut source)
            if _coconut_match_check_11:  #642 (line in Coconut source)
                x = _coconut_match_set_name_x  #642 (line in Coconut source)

                return _coconut_tail_call_of(InR)(x)  #642 (line in Coconut source)

        if not _coconut_match_check_11:  #643 (line in Coconut source)
            if _coconut_match_args_len == 1:  #643 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[0]  #643 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_91, InR):  #643 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_fields(_coconut_match_temp_91, InR, 'InR', 1)  # type: _coconut_matched_fields  #643 (line in Coconut source)
                    if _coconut_match_temp_92 is not None:  #643 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_92[0]  #643 (line in Coconut source)
                        if not _coconut_match_kwargs:  #643 (line in Coconut source)
                            _coconut_match_check_11 = True  #643 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_92 is None:  #643 (line in Coconut source)
                        _coconut_match_check_11 = None  #643 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_91, InR, 'InR', 1, ())  #643 (line in Coconut source)
            if _coconut_match_check_11:  #643 (line in Coconut source)
                x = _coconut_match_set_name_x  #643 (line in Coconut source)

                return _coconut_tail_call_of(InL)(x)  #643 (line in Coconut source)





        if not _coconut_match_check_11:  #637 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def switch', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_11 is None and _coconut_match_left_out_1)  #637 (line in Coconut source)




@_coconut_tco  #648 (line in Coconut source)
def _split_layers(on_step: _coconut.typing.Callable[[T.Any], _Any], stream: T.Any) -> _Any:  #648 (line in Coconut source)
    return _coconut_tail_call_of(through)(_coconut_partial(  #648 (line in Coconut source)
        _split_layers, on_step),  #649 (line in Coconut source)
        on_step,  #650 (line in Coconut source)
        stream,  #651 (line in Coconut source)
        lambda m: Effect(fmap(_coconut_partial(_split_layers, on_step), Effect(fmap(Return, m)))))  #652 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_layers)  #648 (line in Coconut source)


@_coconut_tco  #656 (line in Coconut source)
def separate(stream: T.Any) -> _Any:  #656 (line in Coconut source)
    """
    separate :: (Monad m, Functor f, Functor g) => Stream (Sum f g) m r -> Stream f (Stream g m) r
    -- one kind of step over a stream of the other, like partitionEithers
    """  #660 (line in Coconut source)
    return _coconut_tail_call_of(_split_layers)(  #661 (line in Coconut source)
        lambda side: Step(side.x) if (isinstance)(side, InL) else Effect(yields(side.x)), stream)  #662 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(separate)  #656 (line in Coconut source)


@_coconut_tco  #666 (line in Coconut source)
def unseparate(stream: T.Any) -> _Any:  #666 (line in Coconut source)
    """
    unseparate :: (Monad m, Functor f, Functor g) => Stream f (Stream g) m r -> Stream (Sum f g) m r
    """  #669 (line in Coconut source)
    return _coconut_tail_call_of(through)(  #670 (line in Coconut source)
        unseparate, _coconut_base_compose(InL, (Step, 0, False)), stream, lambda inner: (bind)(maps(InR, inner), unseparate))  #671 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unseparate)  #666 (line in Coconut source)


@_coconut_tco  #675 (line in Coconut source)
def unzips(stream: T.Any) -> _Any:  #675 (line in Coconut source)
    """
    unzips :: (Monad m, Functor f, Functor g) => Stream (Compose f g) m r -> Stream f (Stream g m) r
    """  #678 (line in Coconut source)
    return _coconut_tail_call_of(_split_layers)(lambda both: Step(fmap(_coconut_base_compose(yields, (Effect, 0, False)), both.getCompose)), stream)  #679 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzips)  #675 (line in Coconut source)


@_coconut_tco  #682 (line in Coconut source)
def expand(ext: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], T.Any], T.Any], stream: T.Any) -> _Any:  #682 (line in Coconut source)
    """
    expand :: (Monad m, Functor f) => (forall a b. (g a -> b) -> f a -> h b) -> Stream f m r -> Stream g (Stream h m) r
    -- divides each step between an outer and an inner stream: Streaming.Prelude's
    --  copy is expand((p, f) => Of(f.elem, p(Of(f.elem, f.rest))))
    """  #687 (line in Coconut source)
    return _coconut_tail_call_of(_split_layers)(lambda layer: Effect(Step(ext(_coconut_base_compose(Step, (Return, 0, False)), layer))), stream)  #688 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expand)  #682 (line in Coconut source)


expandPost = expand  #691 (line in Coconut source)


__all__ = [  #694 (line in Coconut source)
    "Stream",  #695 (line in Coconut source)
    "asStream",  #696 (line in Coconut source)
    "expose",  #697 (line in Coconut source)
    "through",  #698 (line in Coconut source)
    "onwards",  #699 (line in Coconut source)
    "effect",  #700 (line in Coconut source)
    "wrap",  #701 (line in Coconut source)
    "yields",  #702 (line in Coconut source)
    "unfold",  #703 (line in Coconut source)
    "repeats",  #704 (line in Coconut source)
    "repeatsM",  #705 (line in Coconut source)
    "replicates",  #706 (line in Coconut source)
    "cycles",  #707 (line in Coconut source)
    "never",  #708 (line in Coconut source)
    "delays",  #709 (line in Coconut source)
    "untilJust",  #710 (line in Coconut source)
    "streamBuild",  #711 (line in Coconut source)
    "inspect",  #712 (line in Coconut source)
    "destroy",  #713 (line in Coconut source)
    "streamFold",  #714 (line in Coconut source)
    "iterT",  #715 (line in Coconut source)
    "iterTM",  #716 (line in Coconut source)
    "run",  #717 (line in Coconut source)
    "mapsM_",  #718 (line in Coconut source)
    "concats",  #719 (line in Coconut source)
    "intercalates",  #720 (line in Coconut source)
    "maps",  #721 (line in Coconut source)
    "mapsM",  #722 (line in Coconut source)
    "mapped",  #723 (line in Coconut source)
    "mapsPost",  #724 (line in Coconut source)
    "mapsMPost",  #725 (line in Coconut source)
    "mappedPost",  #726 (line in Coconut source)
    "hoistUnexposed",  #727 (line in Coconut source)
    "decompose",  #728 (line in Coconut source)
    "distribute",  #729 (line in Coconut source)
    "splitsAt",  #730 (line in Coconut source)
    "takes",  #731 (line in Coconut source)
    "chunksOf",  #732 (line in Coconut source)
    "cutoff",  #733 (line in Coconut source)
    "groups",  #734 (line in Coconut source)
    "zipsWith_",  #735 (line in Coconut source)
    "zipsWith",  #736 (line in Coconut source)
    "zips",  #737 (line in Coconut source)
    "interleaves",  #738 (line in Coconut source)
    "switch",  #739 (line in Coconut source)
    "separate",  #740 (line in Coconut source)
    "unseparate",  #741 (line in Coconut source)
    "unzips",  #742 (line in Coconut source)
    "expand",  #743 (line in Coconut source)
    "expandPost",  #744 (line in Coconut source)
    "Step",  #745 (line in Coconut source)
    "Effect",  #746 (line in Coconut source)
    "Return",  #747 (line in Coconut source)
    "Delay"]  #748 (line in Coconut source)
