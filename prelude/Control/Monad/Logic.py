#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe0088170

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Control/Monad/Logic.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Logic: backtracking with fair choice (the logict package).

A Logic computation is a lazy stream of results. As in the list monad,
bind (>>=) explores depth first and alt (<|>, mplus) gives all of the left
side's results first; their fair versions, >>- (fairBind) and interleave,
alternate between the branches instead, so they still find answers when
one branch is infinite:

    nats = choose(count())
    observeMany(4, interleave(nats, choose("ab"))) == [0, "a", 1, "b"]

    @do
    def pythagorean():
        c = yield nats
        b = yield choose(range(1, c))
        a = yield choose(range(1, b))
        yield guard(a**2 + b**2 == c**2)
        return (a, b, c)
    observeMany(2, pythagorean()) == [(3, 4, 5), (6, 8, 10)]

Results are computed on demand, so infinite searches are fine as long as
you only ask for finitely many results (observe, observeMany, or the
lazy iterator results(m): results(m)$[:10], for x in results(m)).

Logic is also LogicT: lift(action) runs an action of another monad during
the search, and observeT, observeManyT, and observeAllT give the results as
an action of that monad.
Since Python is strict, a recursively defined search needs delay to stop
it from unfolding forever; with delay, the search runs in constant stack space
however deep it goes.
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



if TYPE_CHECKING:  #34 (line in Coconut source)
    import typing as T  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    try:  #34 (line in Coconut source)
        T = _coconut.typing  #34 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #34 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #34 (line in Coconut source)

from prelude.base.classes import fmap  #36 (line in Coconut source)
from prelude.base.classes import Monadic  #36 (line in Coconut source)
from prelude.base.classes import alt  #36 (line in Coconut source)
from prelude.base.classes import asTypeOf  #36 (line in Coconut source)
from prelude.base.classes import bind  #36 (line in Coconut source)
from prelude.base.classes import empty  #36 (line in Coconut source)
from prelude.base.classes import fail  #36 (line in Coconut source)
from prelude.base.classes import liftIO  #36 (line in Coconut source)
from prelude.base.classes import pure  #36 (line in Coconut source)
from prelude.base.classes import guard  #36 (line in Coconut source)
from prelude.base.instances import defines  #39 (line in Coconut source)
from prelude.base.instances import method  #39 (line in Coconut source)
from prelude.base.types import Maybe  #40 (line in Coconut source)
from prelude.base.types import Just  #40 (line in Coconut source)
from prelude.base.types import nothing  #40 (line in Coconut source)
from prelude.base.types import error  #40 (line in Coconut source)


#: what _pull returns when a computation has no more results
_end: T.Any = sentinel("_end")  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #47 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #80 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #83 (line in Coconut source)
if TYPE_CHECKING:  #47 (line in Coconut source)
    class _coconut_type_first_Logic(_coconut.type_first['Logic']): pass  # pyright: ignore[reportMissingTypeArgument]  #47 (line in Coconut source)
class _coconut_union_Logic(_coconut.union_base, Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #47 (line in Coconut source)
    """
    newtype Logic a
    -- a Monad, MonadPlus, MonadFail (fail is mzero), and Monoid (mappend
    --  is mplus); build one from pure, empty, choose, delay, and the
    --  functions below, and get its results with observe* or results
    --  (or toList)
    """  #54 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    if TYPE_CHECKING:  #47 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Logic[_coconut.typing.Any]], ...]]'  #47 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Logic[_coconut.typing.Any]]]'  #47 (line in Coconut source)
    else:  #47 (line in Coconut source)
        _coconut_union_variants = ('_Source', '_Iter', '_Pure', '_Empty', '_Delay', '_Alt', '_Interleave', '_Bind', '_FairBind', '_Split', '_Lift')  #47 (line in Coconut source)

    @staticmethod  #68 (line in Coconut source)
    def __pure__(x: T.Any) -> Logic:  #69 (line in Coconut source)
        return _Pure(x)  #69 (line in Coconut source)


    @staticmethod  #71 (line in Coconut source)
    def __fail__(msg: str) -> Logic:  #72 (line in Coconut source)
        return _Empty()  #72 (line in Coconut source)


    @staticmethod  #74 (line in Coconut source)
    def __empty__() -> Logic:  #75 (line in Coconut source)
        return _Empty()  #75 (line in Coconut source)


    @staticmethod  #77 (line in Coconut source)
    def __mempty__() -> Logic:  #78 (line in Coconut source)
        return _Empty()  #78 (line in Coconut source)


    def __fmap__(self: _coconut.typing.Union[_Source[_coconut_typevar_A_0], _Iter[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Empty[_coconut_typevar_A_0], _Delay[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Interleave[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _FairBind[_coconut_typevar_A_0], _Split[_coconut_typevar_A_0], _Lift[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Logic[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #80 (line in Coconut source)
        return _Bind(self, _coconut_base_compose(func, (_Pure, 0, False)))  #81 (line in Coconut source)


    def __bind__(self: _coconut.typing.Union[_Source[_coconut_typevar_A_0], _Iter[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Empty[_coconut_typevar_A_0], _Delay[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Interleave[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _FairBind[_coconut_typevar_A_0], _Split[_coconut_typevar_A_0], _Lift[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], Logic[_coconut_typevar_B_1]]) -> Logic[_coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #83 (line in Coconut source)
        return _Bind(self, func)  #84 (line in Coconut source)


    def __alt__(self: _coconut.typing.Union[_Source[_coconut_typevar_A_0], _Iter[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Empty[_coconut_typevar_A_0], _Delay[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Interleave[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _FairBind[_coconut_typevar_A_0], _Split[_coconut_typevar_A_0], _Lift[_coconut_typevar_A_0]], other: T.Any) -> Logic:  # pyright: ignore[reportGeneralTypeIssues]  #86 (line in Coconut source)
        return _Alt(self, asLogic(other))  #87 (line in Coconut source)


    @_coconut_tco  #89 (line in Coconut source)
    def __mappend__(self: _coconut.typing.Union[_Source[_coconut_typevar_A_0], _Iter[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Empty[_coconut_typevar_A_0], _Delay[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Interleave[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _FairBind[_coconut_typevar_A_0], _Split[_coconut_typevar_A_0], _Lift[_coconut_typevar_A_0]], other: T.Any) -> Logic:  # pyright: ignore[reportGeneralTypeIssues]  #89 (line in Coconut source)
        return _coconut_tail_call_of(self.__alt__)(other)  #89 (line in Coconut source)


    @staticmethod  #91 (line in Coconut source)
    def __lift__(m: T.Any) -> Logic:  #92 (line in Coconut source)
        return _Lift(m)  #92 (line in Coconut source)


    @staticmethod  #94 (line in Coconut source)
    def __liftIO__(io: T.Any) -> Logic:  #95 (line in Coconut source)
        return _Lift(liftIO(io))  #95 (line in Coconut source)


    @_coconut_tco  #97 (line in Coconut source)
    def __toList__(self: _coconut.typing.Union[_Source[_coconut_typevar_A_0], _Iter[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Empty[_coconut_typevar_A_0], _Delay[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Interleave[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _FairBind[_coconut_typevar_A_0], _Split[_coconut_typevar_A_0], _Lift[_coconut_typevar_A_0]]) -> T.Iterator[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #97 (line in Coconut source)
        return _coconut_tail_call_of(results)(self)  #97 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #47 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Logic = _coconut.class_named(_coconut_py_str('Logic'))(_coconut_union_Logic)  #47 (line in Coconut source)
if TYPE_CHECKING:  #55 (line in Coconut source)
    class _coconut_data_tuple__Source(_coconut.typing.Tuple['_coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #55 (line in Coconut source)
        pass  #55 (line in Coconut source)
    class _coconut_data_fields__Source(_coconut_type_first_Logic, _coconut_data_tuple__Source[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #55 (line in Coconut source)
        __match_args__ = ('make',)  #55 (line in Coconut source)
        def __new__(cls, make: '_coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]') -> '_Source[_coconut.typing.Any]':  #55 (line in Coconut source)
            raise _coconut.NotImplementedError()  #55 (line in Coconut source)
        @_coconut.property  #55 (line in Coconut source)
        def make(self) -> '_coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]':  #55 (line in Coconut source)
            raise _coconut.NotImplementedError()  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    class _coconut_data_fields__Source(_coconut.NamedTuple("_Source", [("make", '_coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #55 (line in Coconut source)
        __slots__ = ()  #55 (line in Coconut source)
class _Source(_coconut_union_Logic[_coconut_typevar_A_0], _coconut_data_fields__Source[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('make',)  #55 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #55 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #55 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        make: _coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (make,) = _coconut.data_field_getters(1)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #55 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #55 (line in Coconut source)
        __iter_getitem__ = None  #55 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('make',))  #55 (line in Coconut source)
if TYPE_CHECKING:  #56 (line in Coconut source)
    class _coconut_data_tuple__Iter(_coconut.typing.Tuple['T.Iterator[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #56 (line in Coconut source)
        pass  #56 (line in Coconut source)
    class _coconut_data_fields__Iter(_coconut_type_first_Logic, _coconut_data_tuple__Iter[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #56 (line in Coconut source)
        __match_args__ = ('it',)  #56 (line in Coconut source)
        def __new__(cls, it: 'T.Iterator[T.Any]') -> '_Iter[_coconut.typing.Any]':  #56 (line in Coconut source)
            raise _coconut.NotImplementedError()  #56 (line in Coconut source)
        @_coconut.property  #56 (line in Coconut source)
        def it(self) -> 'T.Iterator[T.Any]':  #56 (line in Coconut source)
            raise _coconut.NotImplementedError()  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    class _coconut_data_fields__Iter(_coconut.NamedTuple("_Iter", [("it", 'T.Iterator[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #56 (line in Coconut source)
        __slots__ = ()  #56 (line in Coconut source)
class _Iter(_coconut_union_Logic[_coconut_typevar_A_0], _coconut_data_fields__Iter[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('it',)  #56 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #56 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #56 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        it: T.Iterator[T.Any]  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (it,) = _coconut.data_field_getters(1)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #56 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #56 (line in Coconut source)
        __iter_getitem__ = None  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('it',))  #56 (line in Coconut source)
if TYPE_CHECKING:  #57 (line in Coconut source)
    class _coconut_data_tuple__Pure(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #57 (line in Coconut source)
        pass  #57 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut_type_first_Logic, _coconut_data_tuple__Pure[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #57 (line in Coconut source)
        __match_args__ = ('x',)  #57 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Pure[_coconut.typing.Any]':  #57 (line in Coconut source)
            raise _coconut.NotImplementedError()  #57 (line in Coconut source)
        @_coconut.property  #57 (line in Coconut source)
        def x(self) -> 'T.Any':  #57 (line in Coconut source)
            raise _coconut.NotImplementedError()  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut.NamedTuple("_Pure", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #57 (line in Coconut source)
        __slots__ = ()  #57 (line in Coconut source)
class _Pure(_coconut_union_Logic[_coconut_typevar_A_0], _coconut_data_fields__Pure[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('x',)  #57 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #57 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #57 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        x: T.Any  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #57 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #57 (line in Coconut source)
        __iter_getitem__ = None  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #57 (line in Coconut source)
class _Empty(_coconut_union_Logic[_coconut_typevar_A_0], _coconut.collections.namedtuple("_Empty", ()), _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ()  #58 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #58 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #58 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #58 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #58 (line in Coconut source)
        __iter_getitem__ = None  #58 (line in Coconut source)

if TYPE_CHECKING:  #59 (line in Coconut source)
    class _coconut_data_tuple__Delay(_coconut.typing.Tuple['_coconut.typing.Callable[[], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #59 (line in Coconut source)
        pass  #59 (line in Coconut source)
    class _coconut_data_fields__Delay(_coconut_type_first_Logic, _coconut_data_tuple__Delay[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #59 (line in Coconut source)
        __match_args__ = ('thunk',)  #59 (line in Coconut source)
        def __new__(cls, thunk: '_coconut.typing.Callable[[], T.Any]') -> '_Delay[_coconut.typing.Any]':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def thunk(self) -> '_coconut.typing.Callable[[], T.Any]':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    class _coconut_data_fields__Delay(_coconut.NamedTuple("_Delay", [("thunk", '_coconut.typing.Callable[[], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #59 (line in Coconut source)
        __slots__ = ()  #59 (line in Coconut source)
class _Delay(_coconut_union_Logic[_coconut_typevar_A_0], _coconut_data_fields__Delay[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('thunk',)  #59 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #59 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #59 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        thunk: _coconut.typing.Callable[[], T.Any]  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (thunk,) = _coconut.data_field_getters(1)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #59 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #59 (line in Coconut source)
        __iter_getitem__ = None  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('thunk',))  #59 (line in Coconut source)
if TYPE_CHECKING:  #60 (line in Coconut source)
    class _coconut_data_tuple__Alt(_coconut.typing.Tuple[_coconut.typing.Union['Logic', '_coconut_never_type_Logic'], 'Logic'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #60 (line in Coconut source)
        pass  #60 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut_type_first_Logic, _coconut_data_tuple__Alt[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #60 (line in Coconut source)
        __match_args__ = ('left', 'right')  #60 (line in Coconut source)
        def __new__(cls, left: 'Logic', right: 'Logic') -> '_Alt[_coconut.typing.Any]':  #60 (line in Coconut source)
            raise _coconut.NotImplementedError()  #60 (line in Coconut source)
        @_coconut.property  #60 (line in Coconut source)
        def left(self) -> 'Logic':  #60 (line in Coconut source)
            raise _coconut.NotImplementedError()  #60 (line in Coconut source)
        @_coconut.property  #60 (line in Coconut source)
        def right(self) -> 'Logic':  #60 (line in Coconut source)
            raise _coconut.NotImplementedError()  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.NamedTuple("_Alt", [("left", 'Logic'), ("right", 'Logic')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #60 (line in Coconut source)
        __slots__ = ()  #60 (line in Coconut source)
class _Alt(_coconut_union_Logic[_coconut_typevar_A_0], _coconut_data_fields__Alt[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('left', 'right')  #60 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #60 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #60 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        left: Logic  #60 (line in Coconut source)
        right: Logic  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #60 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #60 (line in Coconut source)
        __iter_getitem__ = None  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #60 (line in Coconut source)
if TYPE_CHECKING:  #61 (line in Coconut source)
    class _coconut_data_tuple__Interleave(_coconut.typing.Tuple[_coconut.typing.Union['Logic', '_coconut_never_type_Logic'], 'Logic'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #61 (line in Coconut source)
        pass  #61 (line in Coconut source)
    class _coconut_data_fields__Interleave(_coconut_type_first_Logic, _coconut_data_tuple__Interleave[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #61 (line in Coconut source)
        __match_args__ = ('left', 'right')  #61 (line in Coconut source)
        def __new__(cls, left: 'Logic', right: 'Logic') -> '_Interleave[_coconut.typing.Any]':  #61 (line in Coconut source)
            raise _coconut.NotImplementedError()  #61 (line in Coconut source)
        @_coconut.property  #61 (line in Coconut source)
        def left(self) -> 'Logic':  #61 (line in Coconut source)
            raise _coconut.NotImplementedError()  #61 (line in Coconut source)
        @_coconut.property  #61 (line in Coconut source)
        def right(self) -> 'Logic':  #61 (line in Coconut source)
            raise _coconut.NotImplementedError()  #61 (line in Coconut source)
else:  #61 (line in Coconut source)
    class _coconut_data_fields__Interleave(_coconut.NamedTuple("_Interleave", [("left", 'Logic'), ("right", 'Logic')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #61 (line in Coconut source)
        __slots__ = ()  #61 (line in Coconut source)
class _Interleave(_coconut_union_Logic[_coconut_typevar_A_0], _coconut_data_fields__Interleave[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('left', 'right')  #61 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #61 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #61 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        left: Logic  #61 (line in Coconut source)
        right: Logic  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #61 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #61 (line in Coconut source)
        __iter_getitem__ = None  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #61 (line in Coconut source)
if TYPE_CHECKING:  #62 (line in Coconut source)
    class _coconut_data_tuple__Bind(_coconut.typing.Tuple['Logic', '_coconut.typing.Callable[[T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #62 (line in Coconut source)
        pass  #62 (line in Coconut source)
    class _coconut_data_fields__Bind(_coconut_type_first_Logic, _coconut_data_tuple__Bind[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #62 (line in Coconut source)
        __match_args__ = ('m', 'func')  #62 (line in Coconut source)
        def __new__(cls, m: 'Logic', func: '_coconut.typing.Callable[[T.Any], T.Any]') -> '_Bind[_coconut.typing.Any]':  #62 (line in Coconut source)
            raise _coconut.NotImplementedError()  #62 (line in Coconut source)
        @_coconut.property  #62 (line in Coconut source)
        def m(self) -> 'Logic':  #62 (line in Coconut source)
            raise _coconut.NotImplementedError()  #62 (line in Coconut source)
        @_coconut.property  #62 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #62 (line in Coconut source)
            raise _coconut.NotImplementedError()  #62 (line in Coconut source)
else:  #62 (line in Coconut source)
    class _coconut_data_fields__Bind(_coconut.NamedTuple("_Bind", [("m", 'Logic'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #62 (line in Coconut source)
        __slots__ = ()  #62 (line in Coconut source)
class _Bind(_coconut_union_Logic[_coconut_typevar_A_0], _coconut_data_fields__Bind[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('m', 'func')  #62 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #62 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #62 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        m: Logic  #62 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m, func,) = _coconut.data_field_getters(2)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #62 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #62 (line in Coconut source)
        __iter_getitem__ = None  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('m', 'func'))  #62 (line in Coconut source)
if TYPE_CHECKING:  #63 (line in Coconut source)
    class _coconut_data_tuple__FairBind(_coconut.typing.Tuple['Logic', '_coconut.typing.Callable[[T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #63 (line in Coconut source)
        pass  #63 (line in Coconut source)
    class _coconut_data_fields__FairBind(_coconut_type_first_Logic, _coconut_data_tuple__FairBind[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #63 (line in Coconut source)
        __match_args__ = ('m', 'func')  #63 (line in Coconut source)
        def __new__(cls, m: 'Logic', func: '_coconut.typing.Callable[[T.Any], T.Any]') -> '_FairBind[_coconut.typing.Any]':  #63 (line in Coconut source)
            raise _coconut.NotImplementedError()  #63 (line in Coconut source)
        @_coconut.property  #63 (line in Coconut source)
        def m(self) -> 'Logic':  #63 (line in Coconut source)
            raise _coconut.NotImplementedError()  #63 (line in Coconut source)
        @_coconut.property  #63 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #63 (line in Coconut source)
            raise _coconut.NotImplementedError()  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    class _coconut_data_fields__FairBind(_coconut.NamedTuple("_FairBind", [("m", 'Logic'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #63 (line in Coconut source)
        __slots__ = ()  #63 (line in Coconut source)
class _FairBind(_coconut_union_Logic[_coconut_typevar_A_0], _coconut_data_fields__FairBind[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('m', 'func')  #63 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #63 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #63 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        m: Logic  #63 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m, func,) = _coconut.data_field_getters(2)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #63 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #63 (line in Coconut source)
        __iter_getitem__ = None  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('m', 'func'))  #63 (line in Coconut source)
if TYPE_CHECKING:  #64 (line in Coconut source)
    class _coconut_data_tuple__Split(_coconut.typing.Tuple[_coconut.typing.Union['Logic', '_coconut_never_type_Logic']], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #64 (line in Coconut source)
        pass  #64 (line in Coconut source)
    class _coconut_data_fields__Split(_coconut_type_first_Logic, _coconut_data_tuple__Split[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #64 (line in Coconut source)
        __match_args__ = ('m',)  #64 (line in Coconut source)
        def __new__(cls, m: 'Logic') -> '_Split[_coconut.typing.Any]':  #64 (line in Coconut source)
            raise _coconut.NotImplementedError()  #64 (line in Coconut source)
        @_coconut.property  #64 (line in Coconut source)
        def m(self) -> 'Logic':  #64 (line in Coconut source)
            raise _coconut.NotImplementedError()  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    class _coconut_data_fields__Split(_coconut.NamedTuple("_Split", [("m", 'Logic')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #64 (line in Coconut source)
        __slots__ = ()  #64 (line in Coconut source)
class _Split(_coconut_union_Logic[_coconut_typevar_A_0], _coconut_data_fields__Split[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('m',)  #64 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #64 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #64 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        m: Logic  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m,) = _coconut.data_field_getters(1)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #64 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #64 (line in Coconut source)
        __iter_getitem__ = None  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('m',))  #64 (line in Coconut source)
if TYPE_CHECKING:  #65 (line in Coconut source)
    class _coconut_data_tuple__Lift(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #65 (line in Coconut source)
        pass  #65 (line in Coconut source)
    class _coconut_data_fields__Lift(_coconut_type_first_Logic, _coconut_data_tuple__Lift[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #65 (line in Coconut source)
        __match_args__ = ('action',)  #65 (line in Coconut source)
        def __new__(cls, action: 'T.Any') -> '_Lift[_coconut.typing.Any]':  #65 (line in Coconut source)
            raise _coconut.NotImplementedError()  #65 (line in Coconut source)
        @_coconut.property  #65 (line in Coconut source)
        def action(self) -> 'T.Any':  #65 (line in Coconut source)
            raise _coconut.NotImplementedError()  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    class _coconut_data_fields__Lift(_coconut.NamedTuple("_Lift", [("action", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #65 (line in Coconut source)
        __slots__ = ()  #65 (line in Coconut source)
class _Lift(_coconut_union_Logic[_coconut_typevar_A_0], _coconut_data_fields__Lift[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #65 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('action',)  #65 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #65 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #65 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        action: T.Any  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #65 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #65 (line in Coconut source)
        __iter_getitem__ = None  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #65 (line in Coconut source)

if TYPE_CHECKING:  #47 (line in Coconut source)
    _coconut_never_type_Logic: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple__Source[_coconut.typing.Any], _coconut_data_tuple__Iter[_coconut.typing.Any], _coconut_data_tuple__Pure[_coconut.typing.Any], _coconut_data_tuple__Delay[_coconut.typing.Any], _coconut_data_tuple__Alt[_coconut.typing.Any], _coconut_data_tuple__Interleave[_coconut.typing.Any], _coconut_data_tuple__Bind[_coconut.typing.Any], _coconut_data_tuple__FairBind[_coconut.typing.Any], _coconut_data_tuple__Split[_coconut.typing.Any], _coconut_data_tuple__Lift[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #47 (line in Coconut source)
    Logic: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_Logic, _Source[_coconut_typevar_A_0], _Iter[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Empty[_coconut_typevar_A_0], _Delay[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Interleave[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _FairBind[_coconut_typevar_A_0], _Split[_coconut_typevar_A_0], _Lift[_coconut_typevar_A_0]]  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    _coconut_union_Logic.__union_variants__ = (_Source, _Iter, _Pure, _Empty, _Delay, _Alt, _Interleave, _Bind, _FairBind, _Split, _Lift)  #47 (line in Coconut source)
    _coconut_union_Logic.__union__ = _coconut_union_Logic  #47 (line in Coconut source)
    Logic = _coconut_union_Logic  #47 (line in Coconut source)

_mzero: Logic = _Empty()  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #103 (line in Coconut source)

def choose(xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> Logic[_coconut_typevar_A_1]:  #103 (line in Coconut source)
    """
    choose :: [a] -> Logic a
    -- the elements of xs as results (each run iterates over xs afresh; a
    --  one-shot iterator like count() is cached with reiterable, so that
    --  every run and branch sees all of it)
    """  #109 (line in Coconut source)
    return _Source(const(reiterable(xs) if iter(xs) is xs else xs))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choose)  #103 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #113 (line in Coconut source)

@_coconut_tco  #117 (line in Coconut source)
def asLogic(m: Logic[_coconut_typevar_A_2]) -> Logic[_coconut_typevar_A_2]:  #113 (line in Coconut source)
    """
    asLogic :: Logic a -> Logic a
    -- resolves placeholders like pure(x) and empty to Logic
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(m, _mzero)  #118 (line in Coconut source)


# The interpreter: _pull(node, stack) finds node's next result, returning
# (result, the computation of the remaining results), or (_end, _Empty())
# if there are none. It descends into the first subcomputation, pushing a
# frame that says what to do with the subcomputation's answer, then (in
# _answer) pops the frames off again. Both are tail recursive, so Coconut's
# TCO runs them as a loop, and the stack is a linked list of tuples.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asLogic)  #113 (line in Coconut source)


class _coconut_union__Frame(_coconut.union_base):  #129 (line in Coconut source)
    __slots__ = ()  #129 (line in Coconut source)
    if TYPE_CHECKING:  #129 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_AltK], _coconut.typing.Type[_InterleaveK], _coconut.typing.Type[_BindK], _coconut.typing.Type[_FairBindK], _coconut.typing.Type[_SplitK]], ...]]'  #129 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Frame]]'  #129 (line in Coconut source)
    else:  #129 (line in Coconut source)
        _coconut_union_variants = ('_AltK', '_InterleaveK', '_BindK', '_FairBindK', '_SplitK')  #129 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Frame = _coconut.class_named(_coconut_py_str('_Frame'))(_coconut_union__Frame)  #129 (line in Coconut source)
class _AltK(_coconut_union__Frame, _coconut.NamedTuple("_AltK", [("right", 'Logic')]), _coconut.union_variant):  #130 (line in Coconut source)
    __slots__ = ()  #130 (line in Coconut source)
    _coconut_is_data = True  #130 (line in Coconut source)
    __match_args__ = ('right',)  #130 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #130 (line in Coconut source)
    def __eq__(self, other):  #130 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #130 (line in Coconut source)
    def __hash__(self):  #130 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #130 (line in Coconut source)
    if not TYPE_CHECKING:  #130 (line in Coconut source)
        right: Logic  #130 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #130 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #130 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #130 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #130 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #130 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (right,) = _coconut.data_field_getters(1)  #130 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #130 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('right',))  #130 (line in Coconut source)
class _InterleaveK(_coconut_union__Frame, _coconut.NamedTuple("_InterleaveK", [("right", 'Logic')]), _coconut.union_variant):  #131 (line in Coconut source)
    __slots__ = ()  #131 (line in Coconut source)
    _coconut_is_data = True  #131 (line in Coconut source)
    __match_args__ = ('right',)  #131 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #131 (line in Coconut source)
    def __eq__(self, other):  #131 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #131 (line in Coconut source)
    def __hash__(self):  #131 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #131 (line in Coconut source)
    if not TYPE_CHECKING:  #131 (line in Coconut source)
        right: Logic  #131 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #131 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #131 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #131 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #131 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #131 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (right,) = _coconut.data_field_getters(1)  #131 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #131 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('right',))  #131 (line in Coconut source)
class _BindK(_coconut_union__Frame, _coconut.NamedTuple("_BindK", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #132 (line in Coconut source)
    __slots__ = ()  #132 (line in Coconut source)
    _coconut_is_data = True  #132 (line in Coconut source)
    __match_args__ = ('func',)  #132 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #132 (line in Coconut source)
    def __eq__(self, other):  #132 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #132 (line in Coconut source)
    def __hash__(self):  #132 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #132 (line in Coconut source)
    if not TYPE_CHECKING:  #132 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #132 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #132 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #132 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #132 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #132 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #132 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #132 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #132 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #132 (line in Coconut source)
class _FairBindK(_coconut_union__Frame, _coconut.NamedTuple("_FairBindK", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #133 (line in Coconut source)
    __slots__ = ()  #133 (line in Coconut source)
    _coconut_is_data = True  #133 (line in Coconut source)
    __match_args__ = ('func',)  #133 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #133 (line in Coconut source)
    def __eq__(self, other):  #133 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #133 (line in Coconut source)
    def __hash__(self):  #133 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #133 (line in Coconut source)
    if not TYPE_CHECKING:  #133 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #133 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #133 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #133 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #133 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #133 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #133 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #133 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #133 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #133 (line in Coconut source)
class _SplitK(_coconut_union__Frame, _coconut.collections.namedtuple("_SplitK", ()), _coconut.union_variant):  #134 (line in Coconut source)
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



if TYPE_CHECKING:  #129 (line in Coconut source)
    _Frame: _coconut.typing.TypeAlias = _AltK | _InterleaveK | _BindK | _FairBindK | _SplitK  #129 (line in Coconut source)
else:  #129 (line in Coconut source)
    _coconut_union__Frame.__union_variants__ = (_AltK, _InterleaveK, _BindK, _FairBindK, _SplitK)  #129 (line in Coconut source)
    _coconut_union__Frame.__union__ = _coconut_union__Frame  #129 (line in Coconut source)
    _Frame = _coconut_union__Frame  #129 (line in Coconut source)

if TYPE_CHECKING:  #137 (line in Coconut source)
    _Stack = _coconut.TypeAliasType("_Stack", 'T.Tuple[T.Any, ...]')  # type: _coconut.typing.TypeAlias  #137 (line in Coconut source)
else:  #137 (line in Coconut source)
    _Stack = _coconut_type_alias('_Stack', 'T.Tuple[T.Any, ...]', _coconut.globals())  #137 (line in Coconut source)



class _Lifted(_coconut.NamedTuple("_Lifted", [("action", 'T.Any'), ("stack", '_Stack')])):  #140 (line in Coconut source)
    """
    What _pull returns as the result when it gets to an action of another
    monad: _answer(the action's result, _Empty(), stack) goes on from there.
    """  #144 (line in Coconut source)


    __slots__ = ()  #140 (line in Coconut source)
    _coconut_is_data = True  #140 (line in Coconut source)
    __match_args__ = ('action', 'stack')  #140 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #140 (line in Coconut source)
    def __eq__(self, other):  #140 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #140 (line in Coconut source)
    def __hash__(self):  #140 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #140 (line in Coconut source)
    if not TYPE_CHECKING:  #140 (line in Coconut source)
        action: T.Any  #140 (line in Coconut source)
        stack: _Stack  #140 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #140 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #140 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #140 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #140 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #140 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action, stack,) = _coconut.data_field_getters(2)  #140 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #140 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action', 'stack'))  #140 (line in Coconut source)

@_coconut_tco  #147 (line in Coconut source)
def _pull(node: Logic, stack: _Stack) -> (_coconut.typing.Tuple[T.Any, Logic]):  #147 (line in Coconut source)
    while True:  #147 (line in Coconut source)
        _coconut_case_match_to_0 = node  #148 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #149 (line in Coconut source)
        if TYPE_CHECKING:  #149 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #149 (line in Coconut source)
            _coconut_match_set_name_make = _coconut.unmatched  #149 (line in Coconut source)
            make = _coconut.unmatched  #149 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Source):  #149 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, _Source, '_Source', 1)  #149 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #149 (line in Coconut source)
                _coconut_match_set_name_make = _coconut_match_temp_0[0]  #149 (line in Coconut source)
                _coconut_case_match_check_0 = True  #149 (line in Coconut source)
        if _coconut_case_match_check_0:  #149 (line in Coconut source)
            make = _coconut_match_set_name_make  #149 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #149 (line in Coconut source)
            try:  #150 (line in Coconut source)
                _coconut_tre_check_0 = _pull is _coconut_recursive_func_0  #150 (line in Coconut source)
            except _coconut.NameError:  #150 (line in Coconut source)
                _coconut_tre_check_0 = False  #150 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #150 (line in Coconut source)
                (node, stack,) = (_Iter(iter(make())), stack,)  #150 (line in Coconut source)
                continue  #150 (line in Coconut source)
            else:  #150 (line in Coconut source)
                return _coconut_tail_call_of(_pull)(_Iter(iter(make())), stack)  #150 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #151 (line in Coconut source)
            if TYPE_CHECKING:  #151 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #151 (line in Coconut source)
                assert not _coconut.isinstance(node, _Source)  #151 (line in Coconut source)
                _coconut_match_set_name_it = _coconut.unmatched  #151 (line in Coconut source)
                it = _coconut.unmatched  #151 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Iter):  #151 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, _Iter, '_Iter', 1)  #151 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #151 (line in Coconut source)
                    _coconut_match_set_name_it = _coconut_match_temp_1[0]  #151 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #151 (line in Coconut source)
            if _coconut_case_match_check_0:  #151 (line in Coconut source)
                it = _coconut_match_set_name_it  #151 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #151 (line in Coconut source)
                if TYPE_CHECKING:  #151 (line in Coconut source)
                    assert _coconut.isinstance(node, _Iter)  #151 (line in Coconut source)
                y = next(it, _end)  #152 (line in Coconut source)
                return _coconut_tail_call_of(_answer)(y, _Empty() if y is _end else node, stack)  #153 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #154 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #154 (line in Coconut source)
                x = _coconut.unmatched  #154 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Pure):  #154 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, _Pure, '_Pure', 1)  #154 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #154 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2[0]  #154 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #154 (line in Coconut source)
            if _coconut_case_match_check_0:  #154 (line in Coconut source)
                x = _coconut_match_set_name_x  #154 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #154 (line in Coconut source)
                return _coconut_tail_call_of(_answer)(x, _Empty(), stack)  #155 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #156 (line in Coconut source)
            if TYPE_CHECKING:  #156 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #156 (line in Coconut source)
                assert not _coconut.isinstance(node, (_Iter, _Pure))  #156 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Empty):  #156 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_0, _Empty, '_Empty', 0)  #156 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #156 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #156 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #156 (line in Coconut source)
                if TYPE_CHECKING:  #156 (line in Coconut source)
                    assert _coconut.isinstance(node, _Empty)  #156 (line in Coconut source)
                return _coconut_tail_call_of(_answer)(_end, node, stack)  #157 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #158 (line in Coconut source)
            if TYPE_CHECKING:  #158 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #158 (line in Coconut source)
                _coconut_match_set_name_thunk = _coconut.unmatched  #158 (line in Coconut source)
                thunk = _coconut.unmatched  #158 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Delay):  #158 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_case_match_to_0, _Delay, '_Delay', 1)  #158 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #158 (line in Coconut source)
                    _coconut_match_set_name_thunk = _coconut_match_temp_4[0]  #158 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #158 (line in Coconut source)
            if _coconut_case_match_check_0:  #158 (line in Coconut source)
                thunk = _coconut_match_set_name_thunk  #158 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #158 (line in Coconut source)
                try:  #159 (line in Coconut source)
                    _coconut_tre_check_0 = _pull is _coconut_recursive_func_0  #159 (line in Coconut source)
                except _coconut.NameError:  #159 (line in Coconut source)
                    _coconut_tre_check_0 = False  #159 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #159 (line in Coconut source)
                    (node, stack,) = (asLogic(thunk()), stack,)  #159 (line in Coconut source)
                    continue  #159 (line in Coconut source)
                else:  #159 (line in Coconut source)
                    return _coconut_tail_call_of(_pull)(asLogic(thunk()), stack)  #159 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #160 (line in Coconut source)
                _coconut_match_set_name_left = _coconut.unmatched  #160 (line in Coconut source)
                _coconut_match_set_name_right = _coconut.unmatched  #160 (line in Coconut source)
                left = _coconut.unmatched  #160 (line in Coconut source)
                right = _coconut.unmatched  #160 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Alt):  #160 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_case_match_to_0, _Alt, '_Alt', 2)  #160 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #160 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_5[0]  #160 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_5[1]  #160 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #160 (line in Coconut source)
            if _coconut_case_match_check_0:  #160 (line in Coconut source)
                left = _coconut_match_set_name_left  #160 (line in Coconut source)
                right = _coconut_match_set_name_right  #160 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #160 (line in Coconut source)
                try:  #161 (line in Coconut source)
                    _coconut_tre_check_0 = _pull is _coconut_recursive_func_0  #161 (line in Coconut source)
                except _coconut.NameError:  #161 (line in Coconut source)
                    _coconut_tre_check_0 = False  #161 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #161 (line in Coconut source)
                    (node, stack,) = (left, (_AltK(right), stack),)  #161 (line in Coconut source)
                    continue  #161 (line in Coconut source)
                else:  #161 (line in Coconut source)
                    return _coconut_tail_call_of(_pull)(left, (_AltK(right), stack))  #161 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #162 (line in Coconut source)
                _coconut_match_set_name_first = _coconut.unmatched  #162 (line in Coconut source)
                _coconut_match_set_name_second = _coconut.unmatched  #162 (line in Coconut source)
                first = _coconut.unmatched  #162 (line in Coconut source)
                second = _coconut.unmatched  #162 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Interleave):  #162 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_case_match_to_0, _Interleave, '_Interleave', 2)  #162 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #162 (line in Coconut source)
                    _coconut_match_set_name_first = _coconut_match_temp_6[0]  #162 (line in Coconut source)
                    _coconut_match_set_name_second = _coconut_match_temp_6[1]  #162 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #162 (line in Coconut source)
            if _coconut_case_match_check_0:  #162 (line in Coconut source)
                first = _coconut_match_set_name_first  #162 (line in Coconut source)
                second = _coconut_match_set_name_second  #162 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #162 (line in Coconut source)
                try:  #163 (line in Coconut source)
                    _coconut_tre_check_0 = _pull is _coconut_recursive_func_0  #163 (line in Coconut source)
                except _coconut.NameError:  #163 (line in Coconut source)
                    _coconut_tre_check_0 = False  #163 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #163 (line in Coconut source)
                    (node, stack,) = (first, (_InterleaveK(second), stack),)  #163 (line in Coconut source)
                    continue  #163 (line in Coconut source)
                else:  #163 (line in Coconut source)
                    return _coconut_tail_call_of(_pull)(first, (_InterleaveK(second), stack))  #163 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #164 (line in Coconut source)
            if TYPE_CHECKING:  #164 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #164 (line in Coconut source)
                _coconut_match_set_name_m = _coconut.unmatched  #164 (line in Coconut source)
                _coconut_match_set_name_func = _coconut.unmatched  #164 (line in Coconut source)
                m = _coconut.unmatched  #164 (line in Coconut source)
                func = _coconut.unmatched  #164 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Bind):  #164 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_case_match_to_0, _Bind, '_Bind', 2)  #164 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #164 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_7[0]  #164 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_7[1]  #164 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #164 (line in Coconut source)
            if _coconut_case_match_check_0:  #164 (line in Coconut source)
                m = _coconut_match_set_name_m  #164 (line in Coconut source)
                func = _coconut_match_set_name_func  #164 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #164 (line in Coconut source)
                try:  #165 (line in Coconut source)
                    _coconut_tre_check_0 = _pull is _coconut_recursive_func_0  #165 (line in Coconut source)
                except _coconut.NameError:  #165 (line in Coconut source)
                    _coconut_tre_check_0 = False  #165 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #165 (line in Coconut source)
                    (node, stack,) = (m, (_BindK(func), stack),)  #165 (line in Coconut source)
                    continue  #165 (line in Coconut source)
                else:  #165 (line in Coconut source)
                    return _coconut_tail_call_of(_pull)(m, (_BindK(func), stack))  #165 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #166 (line in Coconut source)
            if TYPE_CHECKING:  #166 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #166 (line in Coconut source)
                _coconut_match_set_name_fair_m = _coconut.unmatched  #166 (line in Coconut source)
                _coconut_match_set_name_fair_func = _coconut.unmatched  #166 (line in Coconut source)
                fair_m = _coconut.unmatched  #166 (line in Coconut source)
                fair_func = _coconut.unmatched  #166 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _FairBind):  #166 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_case_match_to_0, _FairBind, '_FairBind', 2)  #166 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #166 (line in Coconut source)
                    _coconut_match_set_name_fair_m = _coconut_match_temp_8[0]  #166 (line in Coconut source)
                    _coconut_match_set_name_fair_func = _coconut_match_temp_8[1]  #166 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #166 (line in Coconut source)
            if _coconut_case_match_check_0:  #166 (line in Coconut source)
                fair_m = _coconut_match_set_name_fair_m  #166 (line in Coconut source)
                fair_func = _coconut_match_set_name_fair_func  #166 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #166 (line in Coconut source)
                try:  #167 (line in Coconut source)
                    _coconut_tre_check_0 = _pull is _coconut_recursive_func_0  #167 (line in Coconut source)
                except _coconut.NameError:  #167 (line in Coconut source)
                    _coconut_tre_check_0 = False  #167 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #167 (line in Coconut source)
                    (node, stack,) = (fair_m, (_FairBindK(fair_func), stack),)  #167 (line in Coconut source)
                    continue  #167 (line in Coconut source)
                else:  #167 (line in Coconut source)
                    return _coconut_tail_call_of(_pull)(fair_m, (_FairBindK(fair_func), stack))  #167 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #168 (line in Coconut source)
            if TYPE_CHECKING:  #168 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #168 (line in Coconut source)
                _coconut_match_set_name_split_m = _coconut.unmatched  #168 (line in Coconut source)
                split_m = _coconut.unmatched  #168 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Split):  #168 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_case_match_to_0, _Split, '_Split', 1)  #168 (line in Coconut source)
                if _coconut_match_temp_9 is not None:  #168 (line in Coconut source)
                    _coconut_match_set_name_split_m = _coconut_match_temp_9[0]  #168 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #168 (line in Coconut source)
            if _coconut_case_match_check_0:  #168 (line in Coconut source)
                split_m = _coconut_match_set_name_split_m  #168 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #168 (line in Coconut source)
                try:  #169 (line in Coconut source)
                    _coconut_tre_check_0 = _pull is _coconut_recursive_func_0  #169 (line in Coconut source)
                except _coconut.NameError:  #169 (line in Coconut source)
                    _coconut_tre_check_0 = False  #169 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #169 (line in Coconut source)
                    (node, stack,) = (split_m, (_SplitK(), stack),)  #169 (line in Coconut source)
                    continue  #169 (line in Coconut source)
                else:  #169 (line in Coconut source)
                    return _coconut_tail_call_of(_pull)(split_m, (_SplitK(), stack))  #169 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #170 (line in Coconut source)
            if TYPE_CHECKING:  #170 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #170 (line in Coconut source)
                _coconut_match_set_name_action = _coconut.unmatched  #170 (line in Coconut source)
                action = _coconut.unmatched  #170 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Lift):  #170 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_case_match_to_0, _Lift, '_Lift', 1)  #170 (line in Coconut source)
                if _coconut_match_temp_10 is not None:  #170 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_10[0]  #170 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #170 (line in Coconut source)
            if _coconut_case_match_check_0:  #170 (line in Coconut source)
                action = _coconut_match_set_name_action  #170 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #170 (line in Coconut source)
                return (_Lifted(action, stack), _Empty())  #171 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #148 (line in Coconut source)
            if TYPE_CHECKING:  #148 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #148 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _Source) or _coconut.isinstance(_coconut_case_match_to_0, _Iter) or _coconut.isinstance(_coconut_case_match_to_0, _Pure) or _coconut.isinstance(_coconut_case_match_to_0, _Empty) or _coconut.isinstance(_coconut_case_match_to_0, _Delay) or _coconut.isinstance(_coconut_case_match_to_0, _Alt) or _coconut.isinstance(_coconut_case_match_to_0, _Interleave) or _coconut.isinstance(_coconut_case_match_to_0, _Bind) or _coconut.isinstance(_coconut_case_match_to_0, _FairBind) or _coconut.isinstance(_coconut_case_match_to_0, _Split) or _coconut.isinstance(_coconut_case_match_to_0, _Lift):  #148 (line in Coconut source)
                    _coconut.match_already_handled()  #148 (line in Coconut source)
                else:  #148 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #148 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #148 (line in Coconut source)
                assert not _coconut.isinstance(node, (_Empty, _Delay, _Alt, _Interleave, _Bind, _FairBind, _Split, _Lift))  #148 (line in Coconut source)

        raise TypeError(f"not a Logic computation: {node!r}")  #172 (line in Coconut source)
        return None  #147 (line in Coconut source)


_coconut_recursive_func_0 = _pull  #147 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pull)  #147 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def _answer(x: T.Any, rest: Logic, stack: _Stack) -> (_coconut.typing.Tuple[T.Any, Logic]):  #175 (line in Coconut source)
    while True:  #175 (line in Coconut source)
        if not stack:  #176 (line in Coconut source)
            return (x, rest)  #177 (line in Coconut source)
        frame, above = stack  #178 (line in Coconut source)
        if x is _end:  #179 (line in Coconut source)
            # an exhausted left side of <|> or interleave leaves the right side;
            #  an exhausted m leaves m >>= f with nothing
            _coconut_case_match_to_1 = frame  #182 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #183 (line in Coconut source)
            if TYPE_CHECKING:  #183 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #183 (line in Coconut source)
                _coconut_match_set_name_right = _coconut.unmatched  #183 (line in Coconut source)
                right = _coconut.unmatched  #183 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _AltK):  #183 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _AltK and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _AltK, '_AltK', 1)  #183 (line in Coconut source)
                if _coconut_match_temp_11 is not None:  #183 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_11[0]  #183 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #183 (line in Coconut source)
            if _coconut_case_match_check_1:  #183 (line in Coconut source)
                right = _coconut_match_set_name_right  #183 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #183 (line in Coconut source)
                return _coconut_tail_call_of(_pull)(right, above)  #184 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #185 (line in Coconut source)
                if TYPE_CHECKING:  #185 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #185 (line in Coconut source)
                    _coconut_match_set_name_second = _coconut.unmatched  #185 (line in Coconut source)
                    second = _coconut.unmatched  #185 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _InterleaveK):  #185 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _InterleaveK and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _InterleaveK, '_InterleaveK', 1)  #185 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #185 (line in Coconut source)
                        _coconut_match_set_name_second = _coconut_match_temp_12[0]  #185 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #185 (line in Coconut source)
                if _coconut_case_match_check_1:  #185 (line in Coconut source)
                    second = _coconut_match_set_name_second  #185 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #185 (line in Coconut source)
                    return _coconut_tail_call_of(_pull)(second, above)  #186 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #187 (line in Coconut source)
                if TYPE_CHECKING:  #187 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #187 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _SplitK):  #187 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _SplitK and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, _SplitK, '_SplitK', 0)  #187 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #187 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #187 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #187 (line in Coconut source)
                    try:  #188 (line in Coconut source)
                        _coconut_tre_check_0 = _answer is _coconut_recursive_func_1  #188 (line in Coconut source)
                    except _coconut.NameError:  #188 (line in Coconut source)
                        _coconut_tre_check_0 = False  #188 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #188 (line in Coconut source)
                        (x, rest, stack,) = (nothing, _Empty(), above,)  #188 (line in Coconut source)
                        continue  #188 (line in Coconut source)
                    else:  #188 (line in Coconut source)
                        return _coconut_tail_call_of(_answer)(nothing, _Empty(), above)  #188 (line in Coconut source)

            if _coconut_case_match_check_1 is False:  #182 (line in Coconut source)
                if TYPE_CHECKING:  #182 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #182 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, _AltK) or _coconut.isinstance(_coconut_case_match_to_1, _InterleaveK) or _coconut.isinstance(_coconut_case_match_to_1, _SplitK):  #182 (line in Coconut source)
                        _coconut.match_already_handled()  #182 (line in Coconut source)
                    else:  #182 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_1)  #182 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_1)  #182 (line in Coconut source)
                    assert not _coconut.isinstance(frame, (_AltK, _InterleaveK, _SplitK))  #182 (line in Coconut source)

            try:  #189 (line in Coconut source)
                _coconut_tre_check_0 = _answer is _coconut_recursive_func_1  #189 (line in Coconut source)
            except _coconut.NameError:  #189 (line in Coconut source)
                _coconut_tre_check_0 = False  #189 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #189 (line in Coconut source)
                (x, rest, stack,) = (x, rest, above,)  #189 (line in Coconut source)
                continue  #189 (line in Coconut source)
            else:  #189 (line in Coconut source)
                return _coconut_tail_call_of(_answer)(x, rest, above)  #189 (line in Coconut source)

        _coconut_case_match_to_2 = frame  #190 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #191 (line in Coconut source)
        if TYPE_CHECKING:  #191 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #191 (line in Coconut source)
            _coconut_match_set_name_alt_right = _coconut.unmatched  #191 (line in Coconut source)
            alt_right = _coconut.unmatched  #191 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _AltK):  #191 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _AltK and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, _AltK, '_AltK', 1)  #191 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #191 (line in Coconut source)
                _coconut_match_set_name_alt_right = _coconut_match_temp_14[0]  #191 (line in Coconut source)
                _coconut_case_match_check_2 = True  #191 (line in Coconut source)
        if _coconut_case_match_check_2:  #191 (line in Coconut source)
            alt_right = _coconut_match_set_name_alt_right  #191 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #191 (line in Coconut source)
            try:  #192 (line in Coconut source)
                _coconut_tre_check_0 = _answer is _coconut_recursive_func_1  #192 (line in Coconut source)
            except _coconut.NameError:  #192 (line in Coconut source)
                _coconut_tre_check_0 = False  #192 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #192 (line in Coconut source)
                (x, rest, stack,) = (x, _alt(rest, alt_right), above,)  #192 (line in Coconut source)
                continue  #192 (line in Coconut source)
            else:  #192 (line in Coconut source)
                return _coconut_tail_call_of(_answer)(x, _alt(rest, alt_right), above)  #192 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #193 (line in Coconut source)
            if TYPE_CHECKING:  #193 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #193 (line in Coconut source)
                _coconut_match_set_name_other = _coconut.unmatched  #193 (line in Coconut source)
                other = _coconut.unmatched  #193 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _InterleaveK):  #193 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _InterleaveK and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, _InterleaveK, '_InterleaveK', 1)  #193 (line in Coconut source)
                if _coconut_match_temp_15 is not None:  #193 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_match_temp_15[0]  #193 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #193 (line in Coconut source)
            if _coconut_case_match_check_2:  #193 (line in Coconut source)
                other = _coconut_match_set_name_other  #193 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #193 (line in Coconut source)
                # interleave m1 m2 = a <|> interleave m2 m1' where Just (a, m1') = msplit m1
                try:  #195 (line in Coconut source)
                    _coconut_tre_check_0 = _answer is _coconut_recursive_func_1  #195 (line in Coconut source)
                except _coconut.NameError:  #195 (line in Coconut source)
                    _coconut_tre_check_0 = False  #195 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #195 (line in Coconut source)
                    (x, rest, stack,) = (x, _interleave(other, rest), above,)  #195 (line in Coconut source)
                    continue  #195 (line in Coconut source)
                else:  #195 (line in Coconut source)
                    return _coconut_tail_call_of(_answer)(x, _interleave(other, rest), above)  #195 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #196 (line in Coconut source)
            if TYPE_CHECKING:  #196 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #196 (line in Coconut source)
                _coconut_match_set_name_func = _coconut.unmatched  #196 (line in Coconut source)
                func = _coconut.unmatched  #196 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _BindK):  #196 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _BindK and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, _BindK, '_BindK', 1)  #196 (line in Coconut source)
                if _coconut_match_temp_16 is not None:  #196 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_16[0]  #196 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #196 (line in Coconut source)
            if _coconut_case_match_check_2:  #196 (line in Coconut source)
                func = _coconut_match_set_name_func  #196 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #196 (line in Coconut source)
                # (a <|> m') >>= f = f a <|> (m' >>= f)
                return _coconut_tail_call_of(_pull)(_alt(asLogic(func(x)), _Bind(rest, func)), above)  #198 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #199 (line in Coconut source)
            if TYPE_CHECKING:  #199 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #199 (line in Coconut source)
                _coconut_match_set_name_fair_func = _coconut.unmatched  #199 (line in Coconut source)
                fair_func = _coconut.unmatched  #199 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _FairBindK):  #199 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _FairBindK and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, _FairBindK, '_FairBindK', 1)  #199 (line in Coconut source)
                if _coconut_match_temp_17 is not None:  #199 (line in Coconut source)
                    _coconut_match_set_name_fair_func = _coconut_match_temp_17[0]  #199 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #199 (line in Coconut source)
            if _coconut_case_match_check_2:  #199 (line in Coconut source)
                fair_func = _coconut_match_set_name_fair_func  #199 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #199 (line in Coconut source)
                # (a <|> m') >>- f = interleave (f a) (m' >>- f)
                return _coconut_tail_call_of(_pull)(  #201 (line in Coconut source)
                    _interleave(asLogic(fair_func(x)), _FairBind(rest, fair_func)), above)  #202 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #204 (line in Coconut source)
            if TYPE_CHECKING:  #204 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #204 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _SplitK):  #204 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _SplitK and _coconut.len(_coconut_case_match_to_2) == 0 else _coconut_match_data_fields(_coconut_case_match_to_2, _SplitK, '_SplitK', 0)  #204 (line in Coconut source)
                if _coconut_match_temp_18 is not None:  #204 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #204 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #204 (line in Coconut source)
                try:  #205 (line in Coconut source)
                    _coconut_tre_check_0 = _answer is _coconut_recursive_func_1  #205 (line in Coconut source)
                except _coconut.NameError:  #205 (line in Coconut source)
                    _coconut_tre_check_0 = False  #205 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #205 (line in Coconut source)
                    (x, rest, stack,) = (Just((x, rest)), _Empty(), above,)  #205 (line in Coconut source)
                    continue  #205 (line in Coconut source)
                else:  #205 (line in Coconut source)
                    return _coconut_tail_call_of(_answer)(Just((x, rest)), _Empty(), above)  #205 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #190 (line in Coconut source)
            if TYPE_CHECKING:  #190 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #190 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _AltK) or _coconut.isinstance(_coconut_case_match_to_2, _InterleaveK) or _coconut.isinstance(_coconut_case_match_to_2, _BindK) or _coconut.isinstance(_coconut_case_match_to_2, _FairBindK) or _coconut.isinstance(_coconut_case_match_to_2, _SplitK):  #190 (line in Coconut source)
                    _coconut.match_already_handled()  #190 (line in Coconut source)
                else:  #190 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #190 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #190 (line in Coconut source)
                assert not _coconut.isinstance(frame, (_AltK, _InterleaveK, _BindK, _FairBindK, _SplitK))  #190 (line in Coconut source)

        raise TypeError(f"not a Logic frame: {frame!r}")  #206 (line in Coconut source)
        return None  #175 (line in Coconut source)


_coconut_recursive_func_1 = _answer  #175 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer)  #175 (line in Coconut source)


def _alt(left: Logic, right: Logic) -> Logic:  #209 (line in Coconut source)
    return (right if (_coconut.isinstance)(left, _Empty)  #210 (line in Coconut source)
        else left if (_coconut.isinstance)(right, _Empty)  #211 (line in Coconut source)
        else _Alt(left, right))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alt)  #209 (line in Coconut source)


def _interleave(left: Logic, right: Logic) -> Logic:  #216 (line in Coconut source)
    return (right if (_coconut.isinstance)(left, _Empty)  #217 (line in Coconut source)
        else left if (_coconut.isinstance)(right, _Empty)  #218 (line in Coconut source)
        else _Interleave(left, right))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interleave)  #216 (line in Coconut source)


def _split(m: T.Any) -> (_coconut.typing.Tuple[T.Any, Logic]):  #223 (line in Coconut source)
    """_pull, for a Logic with no lifted actions."""  #224 (line in Coconut source)
    x, rest = _pull(asLogic(m), ())  #225 (line in Coconut source)
    if (_coconut.isinstance)(x, _Lifted):  #226 (line in Coconut source)
        raise TypeError(  #227 (line in Coconut source)
            "a Logic with lifted actions must be run with observeT, observeManyT, or observeAllT")  #228 (line in Coconut source)
    return (x, rest)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split)  #223 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #233 (line in Coconut source)

def results(m: Logic[_coconut_typevar_A_3]) -> T.Iterator[_coconut_typevar_A_3]:  #233 (line in Coconut source)
    """
    results :: Logic a -> [a]
    -- a lazy iterator over the results (also what toList and the other
    --  Foldable functions use)
    """  #238 (line in Coconut source)
    return T.cast(  #239 (line in Coconut source)
        T.Iterator[_coconut_typevar_A_3],  #240 (line in Coconut source)
            ((map)(_coconut.operator.itemgetter((0)),  #244 (line in Coconut source)
            (takewhile)(((lambda _: _[0] is not _end) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _[0] is not _end)),  #243 (line in Coconut source)
            _coconut_iter_getitem(iterate((lambda state: _split(state[1])), (None, asLogic(m))), _coconut.slice(1, None))))))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(results)  #233 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #249 (line in Coconut source)

def delay(thunk: _coconut.typing.Callable[[], Logic[_coconut_typevar_A_4]]) -> Logic[_coconut_typevar_A_4]:  #249 (line in Coconut source)
    """
    delay :: (() -> Logic a) -> Logic a
    -- the computation thunk() returns, computed only once its results are
    --  needed (Python is strict, so a recursive search like
    --  nats(n) = pure(n) <|> delay(() => nats(n + 1)) needs it to not
    --  unfold forever)
    """  #256 (line in Coconut source)
    return _Delay(thunk)  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delay)  #249 (line in Coconut source)


if TYPE_CHECKING:  #260 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #260 (line in Coconut source)
    _coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #260 (line in Coconut source)
    @_coconut.typing.overload  #260 (line in Coconut source)
    @_coconut_tco  #260 (line in Coconut source)
    def interleave(m1: Logic[_coconut_typevar_A_5], m2: Logic[_coconut_typevar_B_2]) -> Logic[_coconut.Union[_coconut_typevar_A_5, _coconut_typevar_B_2]]:  #260 (line in Coconut source)
        """
    interleave :: MonadLogic m => m a -> m a -> m a
    -- fair disjunction: alternates between the results of m1 and m2
    --  (__interleave__ in another MonadLogic)
    """  #260 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #260 (line in Coconut source)
    @_coconut.typing.overload  #260 (line in Coconut source)
    @_coconut_tco  #260 (line in Coconut source)
    def interleave(m1: T.Any, m2: T.Any) -> T.Any:  #260 (line in Coconut source)
        """
    interleave :: MonadLogic m => m a -> m a -> m a
    -- fair disjunction: alternates between the results of m1 and m2
    --  (__interleave__ in another MonadLogic)
    """  #260 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #260 (line in Coconut source)
    @_coconut_tco  #260 (line in Coconut source)
    def interleave(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #260 (line in Coconut source)
        """
    interleave :: MonadLogic m => m a -> m a -> m a
    -- fair disjunction: alternates between the results of m1 and m2
    --  (__interleave__ in another MonadLogic)
    """  #260 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #260 (line in Coconut source)
else:  #260 (line in Coconut source)
    @_coconut_tco  #260 (line in Coconut source)
    @_coconut_match_params('0 m1, m2')  #260 (line in Coconut source)
    def interleave(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #260 (line in Coconut source)
        """
    interleave :: MonadLogic m => m a -> m a -> m a
    -- fair disjunction: alternates between the results of m1 and m2
    --  (__interleave__ in another MonadLogic)
    """  #260 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #260 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #260 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #260 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #260 (line in Coconut source)
        if not _coconut_match_check_0:  #268 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #268 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m2" in _coconut_match_kwargs)):  #268 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m1")  #268 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m2")  #268 (line in Coconut source)
                if (defines)(_coconut_match_temp_19, "__interleave__"):  #268 (line in Coconut source)
                    _coconut_match_set_name_m1 = _coconut_match_temp_19  #268 (line in Coconut source)
                    _coconut_match_set_name_m2 = _coconut_match_temp_20  #268 (line in Coconut source)
                    if not _coconut_match_kwargs:  #268 (line in Coconut source)
                        _coconut_match_check_0 = True  #268 (line in Coconut source)
            if _coconut_match_check_0:  #268 (line in Coconut source)
                m1 = _coconut_match_set_name_m1  #268 (line in Coconut source)
                m2 = _coconut_match_set_name_m2  #268 (line in Coconut source)

                return _coconut_tail_call_of(method(m1, "__interleave__"))(m2)  #268 (line in Coconut source)

        if not _coconut_match_check_0:  #269 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #269 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m2" in _coconut_match_kwargs)):  #269 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m1")  #269 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m2")  #269 (line in Coconut source)
                _coconut_match_set_name_m1 = _coconut_match_temp_21  #269 (line in Coconut source)
                _coconut_match_set_name_m2 = _coconut_match_temp_22  #269 (line in Coconut source)
                if not _coconut_match_kwargs:  #269 (line in Coconut source)
                    _coconut_match_check_0 = True  #269 (line in Coconut source)
            if _coconut_match_check_0:  #269 (line in Coconut source)
                m1 = _coconut_match_set_name_m1  #269 (line in Coconut source)
                m2 = _coconut_match_set_name_m2  #269 (line in Coconut source)

                return _coconut_tail_call_of(_interleave)(asLogic(m1), asLogic(m2))  #269 (line in Coconut source)



        if _coconut_match_check_0 is False:  #260 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def interleave[A, B]', _coconut_match_args, _coconut_match_kwargs)  #260 (line in Coconut source)




if TYPE_CHECKING:  #272 (line in Coconut source)
    @_coconut.typing.overload  #272 (line in Coconut source)
    @_coconut_tco  #272 (line in Coconut source)
    def fairBind(m: Logic, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Logic:  #272 (line in Coconut source)
        """
    (>>-) :: MonadLogic m => m a -> (a -> m b) -> m b
    -- fair conjunction: like bind, but interleaves the results of func
    --  over m's results instead of exhausting func's first results first,
    --  so an infinite func(x) can't hide the others (__fairBind__ in
    --  another MonadLogic)
    """  #272 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #272 (line in Coconut source)
    @_coconut.typing.overload  #272 (line in Coconut source)
    @_coconut_tco  #272 (line in Coconut source)
    def fairBind(m: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #272 (line in Coconut source)
        """
    (>>-) :: MonadLogic m => m a -> (a -> m b) -> m b
    -- fair conjunction: like bind, but interleaves the results of func
    --  over m's results instead of exhausting func's first results first,
    --  so an infinite func(x) can't hide the others (__fairBind__ in
    --  another MonadLogic)
    """  #272 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #272 (line in Coconut source)
    @_coconut_tco  #272 (line in Coconut source)
    def fairBind(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #272 (line in Coconut source)
        """
    (>>-) :: MonadLogic m => m a -> (a -> m b) -> m b
    -- fair conjunction: like bind, but interleaves the results of func
    --  over m's results instead of exhausting func's first results first,
    --  so an infinite func(x) can't hide the others (__fairBind__ in
    --  another MonadLogic)
    """  #272 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #272 (line in Coconut source)
else:  #272 (line in Coconut source)
    @_coconut_tco  #272 (line in Coconut source)
    @_coconut_match_params('0 m, func')  #272 (line in Coconut source)
    def fairBind(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #272 (line in Coconut source)
        """
    (>>-) :: MonadLogic m => m a -> (a -> m b) -> m b
    -- fair conjunction: like bind, but interleaves the results of func
    --  over m's results instead of exhausting func's first results first,
    --  so an infinite func(x) can't hide the others (__fairBind__ in
    --  another MonadLogic)
    """  #272 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #272 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #272 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #272 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #272 (line in Coconut source)
        if not _coconut_match_check_1:  #282 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #282 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #282 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #282 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #282 (line in Coconut source)
                if (defines)(_coconut_match_temp_23, "__fairBind__"):  #282 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_23  #282 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_24  #282 (line in Coconut source)
                    if not _coconut_match_kwargs:  #282 (line in Coconut source)
                        _coconut_match_check_1 = True  #282 (line in Coconut source)
            if _coconut_match_check_1:  #282 (line in Coconut source)
                m = _coconut_match_set_name_m  #282 (line in Coconut source)
                func = _coconut_match_set_name_func  #282 (line in Coconut source)

                return _coconut_tail_call_of(method(m, "__fairBind__"))(func)  #282 (line in Coconut source)

        if not _coconut_match_check_1:  #283 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #283 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #283 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #283 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #283 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_25  #283 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_26  #283 (line in Coconut source)
                if not _coconut_match_kwargs:  #283 (line in Coconut source)
                    _coconut_match_check_1 = True  #283 (line in Coconut source)
            if _coconut_match_check_1:  #283 (line in Coconut source)
                m = _coconut_match_set_name_m  #283 (line in Coconut source)
                func = _coconut_match_set_name_func  #283 (line in Coconut source)

                return _FairBind(asLogic(m), func)  #283 (line in Coconut source)





        if _coconut_match_check_1 is False:  #272 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fairBind', _coconut_match_args, _coconut_match_kwargs)  #272 (line in Coconut source)




@_coconut_tco  #289 (line in Coconut source)
def _coconut_op_U3e_U3e_U2d(m, func) -> T.Any:  #289 (line in Coconut source)
    """
    (>>-) :: MonadLogic m => m a -> (a -> m b) -> m b
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of(fairBind)(m, func)  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U3e_U2d)  #289 (line in Coconut source)


if TYPE_CHECKING:  #296 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #296 (line in Coconut source)
    @_coconut.typing.overload  #296 (line in Coconut source)
    @_coconut_tco  #296 (line in Coconut source)
    def msplit(m: Logic[_coconut_typevar_A_6]) -> Logic[Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_6, Logic[_coconut_typevar_A_6]])]]:  #296 (line in Coconut source)
        """
    msplit :: MonadLogic m => m a -> m (Maybe (a, m a))
    -- one result: Just((m's first result, a computation of the rest)),
    --  or Nothing if m has no results (__msplit__ in another MonadLogic,
    --  which also gives it ifte, once, and lnot)
    """  #296 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #296 (line in Coconut source)
    @_coconut.typing.overload  #296 (line in Coconut source)
    @_coconut_tco  #296 (line in Coconut source)
    def msplit(m: T.Any) -> T.Any:  #296 (line in Coconut source)
        """
    msplit :: MonadLogic m => m a -> m (Maybe (a, m a))
    -- one result: Just((m's first result, a computation of the rest)),
    --  or Nothing if m has no results (__msplit__ in another MonadLogic,
    --  which also gives it ifte, once, and lnot)
    """  #296 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #296 (line in Coconut source)
    @_coconut_tco  #296 (line in Coconut source)
    def msplit(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #296 (line in Coconut source)
        """
    msplit :: MonadLogic m => m a -> m (Maybe (a, m a))
    -- one result: Just((m's first result, a computation of the rest)),
    --  or Nothing if m has no results (__msplit__ in another MonadLogic,
    --  which also gives it ifte, once, and lnot)
    """  #296 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #296 (line in Coconut source)
else:  #296 (line in Coconut source)
    @_coconut_tco  #296 (line in Coconut source)
    @_coconut_match_params('0 m')  #296 (line in Coconut source)
    def msplit(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #296 (line in Coconut source)
        """
    msplit :: MonadLogic m => m a -> m (Maybe (a, m a))
    -- one result: Just((m's first result, a computation of the rest)),
    --  or Nothing if m has no results (__msplit__ in another MonadLogic,
    --  which also gives it ifte, once, and lnot)
    """  #296 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #296 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #296 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #296 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #296 (line in Coconut source)
        if not _coconut_match_check_2:  #305 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #305 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #305 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #305 (line in Coconut source)
                if (defines)(_coconut_match_temp_27, "__msplit__"):  #305 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_27  #305 (line in Coconut source)
                    if not _coconut_match_kwargs:  #305 (line in Coconut source)
                        _coconut_match_check_2 = True  #305 (line in Coconut source)
            if _coconut_match_check_2:  #305 (line in Coconut source)
                m = _coconut_match_set_name_m  #305 (line in Coconut source)

                return _coconut_tail_call_of(method(m, "__msplit__"))()  #305 (line in Coconut source)

        if not _coconut_match_check_2:  #306 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #306 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #306 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #306 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_28  #306 (line in Coconut source)
                if not _coconut_match_kwargs:  #306 (line in Coconut source)
                    _coconut_match_check_2 = True  #306 (line in Coconut source)
            if _coconut_match_check_2:  #306 (line in Coconut source)
                m = _coconut_match_set_name_m  #306 (line in Coconut source)

                return _Split(asLogic(m))  #306 (line in Coconut source)



        if _coconut_match_check_2 is False:  #296 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def msplit[A]', _coconut_match_args, _coconut_match_kwargs)  #296 (line in Coconut source)




@_coconut_tco  #309 (line in Coconut source)
def ifte(cond: T.Any, then: _coconut.typing.Callable[[T.Any], T.Any], else_: T.Any) -> T.Any:  #309 (line in Coconut source)
    """
    ifte :: MonadLogic m => m a -> (a -> m b) -> m b -> m b
    -- logical conditional (soft cut): cond >>= then if cond has any
    --  results, otherwise else_
    """  #314 (line in Coconut source)
    return _coconut_tail_call_of((bind))(msplit(cond), (lambda split: (bind)(reflect(split), then) if split else else_))  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifte)  #309 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #318 (line in Coconut source)

@_coconut_tco  #322 (line in Coconut source)
def once(m: _coconut_typevar_M_0) -> _coconut_typevar_M_0:  #318 (line in Coconut source)
    """
    once :: MonadLogic m => m a -> m a
    -- only m's first result (pruning the rest of the search)
    """  #322 (line in Coconut source)
    return _coconut_tail_call_of((bind))(T.cast(T.Any, msplit(m)), (lambda split: pure(split.x[0]) if split else empty))  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(once)  #318 (line in Coconut source)


@_coconut_tco  #326 (line in Coconut source)
def lnot(m: T.Any) -> T.Any:  #326 (line in Coconut source)
    """
    lnot :: MonadLogic m => m a -> m ()
    -- logical negation: () if m has no results, otherwise no results
    """  #330 (line in Coconut source)
    return _coconut_tail_call_of((bind))(msplit(m), (lambda split: empty if split else pure(())))  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lnot)  #326 (line in Coconut source)


if TYPE_CHECKING:  #334 (line in Coconut source)
    @_coconut_tco  #334 (line in Coconut source)
    def reflect(result: T.Any) -> T.Any:  #334 (line in Coconut source)
        """
    reflect :: MonadLogic m => Maybe (a, m a) -> m a
    -- undoes msplit: msplit(m) >>= reflect has the same results as m
    """  #334 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #340 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #341 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Logic, _coconut.typing.cast(Logic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #340 (line in Coconut source)
        if _coconut.isinstance(result, Just) and _coconut.bool():  #340 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(result))[0]  #340 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #340 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #340 (line in Coconut source)
            _coconut_case_item_1 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #340 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_0)  #340 (line in Coconut source)
            _coconut_case_x_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #340 (line in Coconut source)
            _coconut_case_rest_0 = _coconut_case_item_1  #340 (line in Coconut source)
            return _alt(_Pure(_coconut_case_x_0), _coconut_case_rest_0)  #340 (line in Coconut source)
        if _coconut.isinstance(result, Just) and _coconut.bool():  #341 (line in Coconut source)
            _coconut_case_rest_1 = _coconut_sentinel  #341 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(result))[0]  #341 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #341 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #341 (line in Coconut source)
            _coconut_case_x_1 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #341 (line in Coconut source)
            return (alt)(method(_coconut_case_rest_1, "__pure__")(_coconut_case_x_1), _coconut_case_rest_1)  #341 (line in Coconut source)
        return empty  #342 (line in Coconut source)


else:  #334 (line in Coconut source)
    @_coconut_tco  #334 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'T.Any', "return": 'T.Any'})  #334 (line in Coconut source)
    def reflect(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #334 (line in Coconut source)
        """
    reflect :: MonadLogic m => Maybe (a, m a) -> m a
    -- undoes msplit: msplit(m) >>= reflect has the same results as m
    """  #334 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #334 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #334 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #334 (line in Coconut source)
        if not TYPE_CHECKING:  #334 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_sentinel  #334 (line in Coconut source)
        if not _coconut_match_check_3:  #340 (line in Coconut source)
            if _coconut_match_args_len == 1:  #340 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #340 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #340 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_30, Just, 'Just', 1)  # type: _coconut_matched_fields  #340 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #340 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_temp_29[0]  #340 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_31, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_31) == 2):  #340 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_31[0]  #340 (line in Coconut source)
                            if (_coconut.isinstance)(_coconut_match_temp_31[1], Logic):  #340 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_31[1]  #340 (line in Coconut source)
                                if not _coconut_match_kwargs:  #340 (line in Coconut source)
                                    _coconut_match_check_3 = True  #340 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #340 (line in Coconut source)
                        _coconut_match_check_3 = None  #340 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_30, Just, 'Just', 1, ())  #340 (line in Coconut source)
            if _coconut_match_check_3:  #340 (line in Coconut source)
                x = _coconut_match_set_name_x  #340 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #340 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)):  #340 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Just((x, rest `isinstance` Logic)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #340 (line in Coconut source)

                return _coconut_tail_call_of(_alt)(_Pure(x), rest)  #340 (line in Coconut source)

        if not _coconut_match_check_3:  #341 (line in Coconut source)
            if _coconut_match_args_len == 1:  #341 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #341 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_29 is _coconut_match_temp_32 or _coconut.isinstance(_coconut_match_temp_32, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #341 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_29 is not _coconut_match_temp_32 else _coconut_match_temp_32  # type: _coconut_matched_fields  #341 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #341 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_temp_33[0]  #341 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_34, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_34) == 2):  #341 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_34[0]  #341 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_34[1]  #341 (line in Coconut source)
                            if not _coconut_match_kwargs:  #341 (line in Coconut source)
                                _coconut_match_check_3 = True  #341 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #341 (line in Coconut source)
                        _coconut_match_check_3 = None  #341 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_32, Just, 'Just', 1, ())  #341 (line in Coconut source)
            if _coconut_match_check_3:  #341 (line in Coconut source)
                x = _coconut_match_set_name_x  #341 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #341 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #341 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Just((x, rest)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #341 (line in Coconut source)

                return _coconut_tail_call_of((alt))(method(rest, "__pure__")(x), rest)  #341 (line in Coconut source)

        if not _coconut_match_check_3:  #342 (line in Coconut source)
            if _coconut_match_args_len == 1:  #342 (line in Coconut source)
                if not _coconut_match_kwargs:  #342 (line in Coconut source)
                    _coconut_match_check_3 = True  #342 (line in Coconut source)
            if _coconut_match_check_3:  #342 (line in Coconut source)

                return empty  #342 (line in Coconut source)



        if not _coconut_match_check_3:  #334 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def reflect', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_0)  #334 (line in Coconut source)




_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #345 (line in Coconut source)

@_coconut_tco  #349 (line in Coconut source)
def observe(m: Logic[_coconut_typevar_A_7]) -> _coconut_typevar_A_7:  #345 (line in Coconut source)
    """
    observe :: Logic a -> a
    -- the first result (an error if there are none)
    """  #349 (line in Coconut source)
    return _coconut_tail_call_of(((lambda x: error("No answer.") if x is _end else x)))(_split(m)[0])  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observe)  #345 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #353 (line in Coconut source)

def observeMany(n: int, m: Logic[_coconut_typevar_A_8]) -> T.List[_coconut_typevar_A_8]:  #353 (line in Coconut source)
    """
    observeMany :: Int -> Logic a -> [a]
    -- the first n results (fewer if there aren't that many)
    """  #357 (line in Coconut source)
    return (list)(_coconut_iter_getitem(results(m), _coconut.slice(None, n)))  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observeMany)  #353 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #361 (line in Coconut source)

def observeAll(m: Logic[_coconut_typevar_A_9]) -> T.List[_coconut_typevar_A_9]:  #361 (line in Coconut source)
    """
    observeAll :: Logic a -> [a]
    -- all of the results (so m must have finitely many)
    """  #365 (line in Coconut source)
    return (list)(results(m))  #366 (line in Coconut source)


# LogicT:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(observeAll)  #361 (line in Coconut source)


LogicT = Logic  #371 (line in Coconut source)


@_coconut_tco  #374 (line in Coconut source)
def _pull_t(pulled: (_coconut.typing.Tuple[T.Any, Logic]), found: _coconut.typing.Callable[[T.Any, Logic], T.Any]) -> T.Any:  #374 (line in Coconut source)
    """found(the next result (or _end), the rest), after running the lifted actions before it."""  #375 (line in Coconut source)
    x, rest = pulled  #376 (line in Coconut source)
    _coconut_match_to_0 = x  #377 (line in Coconut source)
    _coconut_match_check_4 = False  #377 (line in Coconut source)
    if TYPE_CHECKING:  #377 (line in Coconut source)
        _coconut_match_set_name_action = _coconut.unmatched  #377 (line in Coconut source)
        _coconut_match_set_name_stack = _coconut.unmatched  #377 (line in Coconut source)
        action = _coconut.unmatched  #377 (line in Coconut source)
        stack = _coconut.unmatched  #377 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, _Lifted):  #377 (line in Coconut source)
        _coconut_match_temp_35 = _coconut_match_to_0 if _coconut_type(_coconut_match_to_0) is _Lifted and _coconut.len(_coconut_match_to_0) == 2 else _coconut_match_data_fields(_coconut_match_to_0, _Lifted, '_Lifted', 2)  #377 (line in Coconut source)
        if _coconut_match_temp_35 is not None:  #377 (line in Coconut source)
            _coconut_match_set_name_action = _coconut_match_temp_35[0]  #377 (line in Coconut source)
            _coconut_match_set_name_stack = _coconut_match_temp_35[1]  #377 (line in Coconut source)
            _coconut_match_check_4 = True  #377 (line in Coconut source)
    if _coconut_match_check_4:  #377 (line in Coconut source)
        action = _coconut_match_set_name_action  #377 (line in Coconut source)
        stack = _coconut_match_set_name_stack  #377 (line in Coconut source)
    if _coconut_match_check_4:  #377 (line in Coconut source)
        return _coconut_tail_call_of((bind))(action, (lambda y: _pull_t(_answer(y, _Empty(), stack), found)))  #378 (line in Coconut source)
    elif TYPE_CHECKING:  #378 (line in Coconut source)
        assert not _coconut.isinstance(x, _Lifted)  #378 (line in Coconut source)
    return _coconut_tail_call_of(found)(x, rest)  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pull_t)  #374 (line in Coconut source)


@_coconut_tco  #382 (line in Coconut source)
def observeT(m: Logic[T.Any]) -> T.Any:  #382 (line in Coconut source)
    """
    observeT :: MonadFail m => LogicT m a -> m a
    -- the first result, running only the lifted actions that come before it
    """  #386 (line in Coconut source)
    return _coconut_tail_call_of(_pull_t)(  #387 (line in Coconut source)
        _pull(asLogic(m), ()), lambda x, _: fail("No answer.") if x is _end else pure(x))  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observeT)  #382 (line in Coconut source)


if TYPE_CHECKING:  #392 (line in Coconut source)
    @_coconut_tco  #392 (line in Coconut source)
    def _observe_t(n: _coconut.typing.Optional[int], m: Logic[T.Any], seen: T.Any) -> T.Any:  #392 (line in Coconut source)
        """The results (at most n, if it isn't None), most recent first, as a cons list on seen."""  #392 (line in Coconut source)

        _coconut_case_seen_0 = seen  #395 (line in Coconut source)
        if n is not None and n <= 0:  #395 (line in Coconut source)
            return pure(_coconut_case_seen_0)  #395 (line in Coconut source)
        return _observe_pulled(n, _pull(m, ()), seen)  #396 (line in Coconut source)


else:  #392 (line in Coconut source)
    @_coconut_tco  #392 (line in Coconut source)
    @_coconut_match_params('0 n, m, seen', {"n": '_coconut.typing.Optional[int]', "m": 'Logic[T.Any]', "seen": 'T.Any', "return": 'T.Any'})  #392 (line in Coconut source)
    def _observe_t(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #392 (line in Coconut source)
        """The results (at most n, if it isn't None), most recent first, as a cons list on seen."""  #392 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #392 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #392 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #392 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #392 (line in Coconut source)
        if not _coconut_match_check_5:  #395 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #395 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("n" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("seen" in _coconut_match_kwargs)):  #395 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #395 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("seen")  #395 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_match_temp_36  #395 (line in Coconut source)
                if not _coconut_match_kwargs:  #395 (line in Coconut source)
                    _coconut_match_check_5 = True  #395 (line in Coconut source)
            if _coconut_match_check_5:  #395 (line in Coconut source)
                n = _coconut_match_set_name_n  #395 (line in Coconut source)
                seen = _coconut_match_set_name_seen  #395 (line in Coconut source)
                if n is not None and n <= 0:  #395 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(seen)  #395 (line in Coconut source)
                else:  #395 (line in Coconut source)
                    _coconut_match_check_5 = False  #395 (line in Coconut source)

        if not _coconut_match_check_5:  #396 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #396 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("seen" in _coconut_match_kwargs)):  #396 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #396 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #396 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("seen")  #396 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_37  #396 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_38  #396 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_match_temp_39  #396 (line in Coconut source)
                if not _coconut_match_kwargs:  #396 (line in Coconut source)
                    _coconut_match_check_5 = True  #396 (line in Coconut source)
            if _coconut_match_check_5:  #396 (line in Coconut source)
                n = _coconut_match_set_name_n  #396 (line in Coconut source)
                m = _coconut_match_set_name_m  #396 (line in Coconut source)
                seen = _coconut_match_set_name_seen  #396 (line in Coconut source)

                return _coconut_tail_call_of(_observe_pulled)(n, _pull(m, ()), seen)  #396 (line in Coconut source)



        if _coconut_match_check_5 is False:  #392 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _observe_t', _coconut_match_args, _coconut_match_kwargs)  #392 (line in Coconut source)




if TYPE_CHECKING:  #399 (line in Coconut source)
    @_coconut_tco  #399 (line in Coconut source)
    def _observe_pulled(n: _coconut.typing.Optional[int], pulled: (_coconut.typing.Tuple[T.Any, Logic]), seen: T.Any) -> T.Any:  #399 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #399 (line in Coconut source)
            if _coconut.isinstance(pulled, _coconut.tuple) and _coconut.len(pulled) == 2:  #399 (line in Coconut source)
                pass  #399 (line in Coconut source)
            else:  #399 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(pulled, pulled if not _coconut.isinstance(pulled, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #399 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((pulled,)))  #401 (line in Coconut source)
        if _coconut.isinstance(pulled, _coconut.abc.Sequence) and _coconut.len(pulled) == 2 and _coconut.bool():  #401 (line in Coconut source)
            _coconut_case_item_3 = pulled[0]  # pyright: ignore[reportGeneralTypeIssues]  #401 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _Lifted)  #401 (line in Coconut source)
            action = _coconut_case_item_3.action  #401 (line in Coconut source)
            stack = _coconut_case_item_3.stack  #401 (line in Coconut source)
            return (bind)(action,  #401 (line in Coconut source)
                (lambda y: _observe_pulled(n, _answer(y, _Empty(), stack), seen)))  #402 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((pulled,)))  #404 (line in Coconut source)
        _coconut_case_item_4 = pulled  #404 (line in Coconut source)
        if _coconut.bool():  #404 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #404 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence)  #404 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #404 (line in Coconut source)
            _coconut_case_seen_1 = seen  #404 (line in Coconut source)
            if _coconut_case_x_2 is _end:  #404 (line in Coconut source)
                return pure(_coconut_case_seen_1)  #404 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((pulled,)))  #405 (line in Coconut source)
        if _coconut.isinstance(pulled, _coconut.abc.Sequence) and _coconut.len(pulled) == 2:  #405 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #405 (line in Coconut source)
            rest = pulled[1]  # pyright: ignore[reportGeneralTypeIssues]  #405 (line in Coconut source)
            return _observe_t(  #405 (line in Coconut source)
                n - 1 if n is not None else None, rest, (_coconut_case_x_3, seen))  #406 (line in Coconut source)


        raise _coconut.NotImplementedError  #399 (line in Coconut source)
else:  #399 (line in Coconut source)
    @_coconut_tco  #399 (line in Coconut source)
    @_coconut_match_params('2 n, pulled, seen', {"n": '_coconut.typing.Optional[int]', "pulled": '(_coconut.typing.Tuple[T.Any, Logic])', "seen": 'T.Any', "return": 'T.Any'})  #399 (line in Coconut source)
    def _observe_pulled(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #399 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #399 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #399 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #399 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #399 (line in Coconut source)
        if not _coconut_match_check_6:  #401 (line in Coconut source)
            if not TYPE_CHECKING:  #401 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if 2 <= _coconut_match_args_len <= 3 else -1  #401 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #401 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #401 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("n" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("seen" in _coconut_match_kwargs)):  #401 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_args[0]  #401 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[1]  #401 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("seen")  #401 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list) or _coconut.isinstance(_coconut_match_temp_40, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_40, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_40) == 2):  #401 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_temp_40[0]  #401 (line in Coconut source)
                        _coconut_match_set_name_seen = _coconut_match_temp_41  #401 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_42, _Lifted):  #401 (line in Coconut source)
                            _coconut_match_temp_43 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is _Lifted and _coconut.len(_coconut_match_temp_42) == 2 else _coconut_match_data_fields(_coconut_match_temp_42, _Lifted, '_Lifted', 2)  #401 (line in Coconut source)
                            if _coconut_match_temp_43 is not None:  #401 (line in Coconut source)
                                _coconut_match_set_name_action = _coconut_match_temp_43[0]  #401 (line in Coconut source)
                                _coconut_match_set_name_stack = _coconut_match_temp_43[1]  #401 (line in Coconut source)
                                if not _coconut_match_kwargs:  #401 (line in Coconut source)
                                    _coconut_match_check_6 = True  #401 (line in Coconut source)
                if _coconut_match_check_6:  #401 (line in Coconut source)
                    n = _coconut_match_set_name_n  #401 (line in Coconut source)
                    action = _coconut_match_set_name_action  #401 (line in Coconut source)
                    stack = _coconut_match_set_name_stack  #401 (line in Coconut source)
                    seen = _coconut_match_set_name_seen  #401 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_40, _coconut.str_like_types)):  #401 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(n, (_Lifted(action, stack), _), seen)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #401 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(action,  #401 (line in Coconut source)
                        (lambda y: _observe_pulled(n, _answer(y, _Empty(), stack), seen)))  #402 (line in Coconut source)

        if not _coconut_match_check_6:  #404 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #404 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #404 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("seen" in _coconut_match_kwargs)):  #404 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[1]  #404 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("seen")  #404 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list) or _coconut.isinstance(_coconut_match_temp_44, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_44, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_44) == 2):  #404 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_44[0]  #404 (line in Coconut source)
                        _coconut_match_set_name_seen = _coconut_match_temp_45  #404 (line in Coconut source)
                        if not _coconut_match_kwargs:  #404 (line in Coconut source)
                            _coconut_match_check_6 = True  #404 (line in Coconut source)
                if _coconut_match_check_6:  #404 (line in Coconut source)
                    x = _coconut_match_set_name_x  #404 (line in Coconut source)
                    seen = _coconut_match_set_name_seen  #404 (line in Coconut source)
                    if x is _end:  #404 (line in Coconut source)
                        if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_44, _coconut.str_like_types)):  #404 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (x, _), seen if x is _end)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #404 (line in Coconut source)

                        return _coconut_tail_call_of(pure)(seen)  #404 (line in Coconut source)
                    else:  #404 (line in Coconut source)
                        _coconut_match_check_6 = False  #404 (line in Coconut source)
                        if not TYPE_CHECKING:  #404 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if 2 <= _coconut_match_args_len <= 3 else -1  #404 (line in Coconut source)

        if not _coconut_match_check_6:  #405 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #405 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #405 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("n" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("seen" in _coconut_match_kwargs)):  #405 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_args[0]  #405 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[1]  #405 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("seen")  #405 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list) or _coconut.isinstance(_coconut_match_temp_46, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_46, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_46) == 2):  #405 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_46[0]  #405 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_46[1]  #405 (line in Coconut source)
                        _coconut_match_set_name_seen = _coconut_match_temp_47  #405 (line in Coconut source)
                        if not _coconut_match_kwargs:  #405 (line in Coconut source)
                            _coconut_match_check_6 = True  #405 (line in Coconut source)
                if _coconut_match_check_6:  #405 (line in Coconut source)
                    n = _coconut_match_set_name_n  #405 (line in Coconut source)
                    x = _coconut_match_set_name_x  #405 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #405 (line in Coconut source)
                    seen = _coconut_match_set_name_seen  #405 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_46, _coconut.str_like_types)):  #405 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(n, (x, rest), seen)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #405 (line in Coconut source)

                    return _coconut_tail_call_of(_observe_t)(  #405 (line in Coconut source)
                        n - 1 if n is not None else None, rest, (x, seen))  #406 (line in Coconut source)



        if _coconut_match_check_6 is False:  #399 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _observe_pulled', _coconut_match_args, _coconut_match_kwargs)  #399 (line in Coconut source)




def _from_seen(seen: T.Any) -> T.List[T.Any]:  #410 (line in Coconut source)
    return (((list)(  #412 (line in Coconut source)
        unfold((lambda s: s or None), seen)))[_coconut.slice(None, None, -1)])  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_seen)  #410 (line in Coconut source)


@_coconut_tco  #417 (line in Coconut source)
def observeManyT(n: int, m: Logic[T.Any]) -> T.Any:  #417 (line in Coconut source)
    """
    observeManyT :: Monad m => Int -> LogicT m a -> m [a]
    -- the first n results
    """  #421 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_from_seen, _observe_t(n, asLogic(m), ()))  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observeManyT)  #417 (line in Coconut source)


@_coconut_tco  #425 (line in Coconut source)
def observeAllT(m: Logic[T.Any]) -> T.Any:  #425 (line in Coconut source)
    """
    observeAllT :: Applicative m => LogicT m a -> m [a]
    """  #428 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_from_seen, _observe_t(None, asLogic(m), ()))  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observeAllT)  #425 (line in Coconut source)


@_coconut_tco  #432 (line in Coconut source)
def runLogicT(m: Logic[T.Any], func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], end: T.Any) -> T.Any:  #432 (line in Coconut source)
    """
    runLogicT :: LogicT m a -> (a -> m r -> m r) -> m r -> m r
    -- folds the results from the right, in the monad m
    """  #436 (line in Coconut source)
    return _coconut_tail_call_of(_pull_t)(  #437 (line in Coconut source)
        _pull(asLogic(m), ()),  #438 (line in Coconut source)
        lambda x, rest: end if x is _end else func(  #439 (line in Coconut source)
            x, (bind)(pure(()), (lambda _: runLogicT(rest, func, end)))))  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runLogicT)  #432 (line in Coconut source)


def runLogic(m: Logic[T.Any], func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], end: T.Any) -> T.Any:  #445 (line in Coconut source)
    """
    runLogic :: Logic a -> (a -> r -> r) -> r -> r
    -- folds the results from the right
    """  #449 (line in Coconut source)
    return reduce(lambda acc, x: func(x, acc), reversed(observeAll(m)), end)  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runLogic)  #445 (line in Coconut source)


def hoistLogicT(nat: _coconut.typing.Callable[[T.Any], T.Any], m: Logic[T.Any]) -> Logic[T.Any]:  #453 (line in Coconut source)
    """
    hoistLogicT :: (Monad m, Monad n) => (forall x. m x -> n x) -> LogicT m a -> LogicT n a
    -- changes the monad of the lifted actions
    """  #457 (line in Coconut source)
    return _Delay(lambda: _hoist(nat, _pull(asLogic(m), ())))  #458 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistLogicT)  #453 (line in Coconut source)


if TYPE_CHECKING:  #461 (line in Coconut source)
    def _hoist(nat: _coconut.typing.Callable[[T.Any], T.Any], pulled: (_coconut.typing.Tuple[T.Any, Logic])) -> Logic[T.Any]:  #461 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #461 (line in Coconut source)
            if _coconut.isinstance(pulled, _coconut.tuple) and _coconut.len(pulled) == 2:  #461 (line in Coconut source)
                pass  #461 (line in Coconut source)
            else:  #461 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(pulled, pulled if not _coconut.isinstance(pulled, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #461 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((pulled,)))  #463 (line in Coconut source)
        if _coconut.isinstance(pulled, _coconut.abc.Sequence) and _coconut.len(pulled) == 2 and _coconut.bool():  #463 (line in Coconut source)
            _coconut_case_item_5 = pulled[0]  # pyright: ignore[reportGeneralTypeIssues]  #463 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _Lifted)  #463 (line in Coconut source)
            action = _coconut_case_item_5.action  #463 (line in Coconut source)
            stack = _coconut_case_item_5.stack  #463 (line in Coconut source)
            return _Bind(  #463 (line in Coconut source)
                _Lift(nat(action)), lambda y: _hoist(nat, _answer(y, _Empty(), stack)))  #464 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((pulled,)))  #466 (line in Coconut source)
        _coconut_case_item_6 = pulled  #466 (line in Coconut source)
        if _coconut.bool():  #466 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #466 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence)  #466 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 2  #466 (line in Coconut source)
            if _coconut_case_x_4 is _end:  #466 (line in Coconut source)
                return _Empty()  #466 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((pulled,)))  #467 (line in Coconut source)
        if _coconut.isinstance(pulled, _coconut.abc.Sequence) and _coconut.len(pulled) == 2:  #467 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #467 (line in Coconut source)
            rest = pulled[1]  # pyright: ignore[reportGeneralTypeIssues]  #467 (line in Coconut source)
            return _Alt(_Pure(_coconut_case_x_5), hoistLogicT(nat, rest))  #467 (line in Coconut source)


        raise _coconut.NotImplementedError  #461 (line in Coconut source)
else:  #461 (line in Coconut source)
    @_coconut_match_params('2 nat, pulled', {"nat": '_coconut.typing.Callable[[T.Any], T.Any]', "pulled": '(_coconut.typing.Tuple[T.Any, Logic])', "return": 'Logic[T.Any]'})  #461 (line in Coconut source)
    def _hoist(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #461 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #461 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #461 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #461 (line in Coconut source)
        if not _coconut_match_check_7:  #463 (line in Coconut source)
            if not TYPE_CHECKING:  #463 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #463 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #463 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("nat" not in _coconut_match_kwargs):  #463 (line in Coconut source)
                    _coconut_match_set_name_nat = _coconut_match_args[0]  #463 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[1]  #463 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list) or _coconut.isinstance(_coconut_match_temp_48, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_48, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_48) == 2):  #463 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_temp_48[0]  #463 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_49, _Lifted):  #463 (line in Coconut source)
                            _coconut_match_temp_50 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is _Lifted and _coconut.len(_coconut_match_temp_49) == 2 else _coconut_match_data_fields(_coconut_match_temp_49, _Lifted, '_Lifted', 2)  #463 (line in Coconut source)
                            if _coconut_match_temp_50 is not None:  #463 (line in Coconut source)
                                _coconut_match_set_name_action = _coconut_match_temp_50[0]  #463 (line in Coconut source)
                                _coconut_match_set_name_stack = _coconut_match_temp_50[1]  #463 (line in Coconut source)
                                if not _coconut_match_kwargs:  #463 (line in Coconut source)
                                    _coconut_match_check_7 = True  #463 (line in Coconut source)
                if _coconut_match_check_7:  #463 (line in Coconut source)
                    nat = _coconut_match_set_name_nat  #463 (line in Coconut source)
                    action = _coconut_match_set_name_action  #463 (line in Coconut source)
                    stack = _coconut_match_set_name_stack  #463 (line in Coconut source)
                    if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_48, _coconut.str_like_types)):  #463 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(nat, (_Lifted(action, stack), _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #463 (line in Coconut source)

                    return _Bind(  #463 (line in Coconut source)
                        _Lift(nat(action)), lambda y: _hoist(nat, _answer(y, _Empty(), stack)))  #464 (line in Coconut source)

        if not _coconut_match_check_7:  #466 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #466 (line in Coconut source)
                if _coconut_match_args_len == 2:  #466 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[1]  #466 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_51, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_51, _coconut.list) or _coconut.isinstance(_coconut_match_temp_51, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_51, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_51) == 2):  #466 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_51[0]  #466 (line in Coconut source)
                        if not _coconut_match_kwargs:  #466 (line in Coconut source)
                            _coconut_match_check_7 = True  #466 (line in Coconut source)
                if _coconut_match_check_7:  #466 (line in Coconut source)
                    x = _coconut_match_set_name_x  #466 (line in Coconut source)
                    if x is _end:  #466 (line in Coconut source)
                        if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_51, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_51, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_51, _coconut.str_like_types)):  #466 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (x, _) if x is _end)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #466 (line in Coconut source)

                        return _Empty()  #466 (line in Coconut source)
                    else:  #466 (line in Coconut source)
                        _coconut_match_check_7 = False  #466 (line in Coconut source)
                        if not TYPE_CHECKING:  #466 (line in Coconut source)
                            _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #466 (line in Coconut source)

        if not _coconut_match_check_7:  #467 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #467 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("nat" not in _coconut_match_kwargs):  #467 (line in Coconut source)
                    _coconut_match_set_name_nat = _coconut_match_args[0]  #467 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[1]  #467 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list) or _coconut.isinstance(_coconut_match_temp_52, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_52, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_52) == 2):  #467 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_52[0]  #467 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_52[1]  #467 (line in Coconut source)
                        if not _coconut_match_kwargs:  #467 (line in Coconut source)
                            _coconut_match_check_7 = True  #467 (line in Coconut source)
                if _coconut_match_check_7:  #467 (line in Coconut source)
                    nat = _coconut_match_set_name_nat  #467 (line in Coconut source)
                    x = _coconut_match_set_name_x  #467 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #467 (line in Coconut source)
                    if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_52, _coconut.str_like_types)):  #467 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(nat, (x, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #467 (line in Coconut source)

                    return _Alt(_Pure(x), hoistLogicT(nat, rest))  #467 (line in Coconut source)



        if _coconut_match_check_7 is False:  #461 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _hoist', _coconut_match_args, _coconut_match_kwargs)  #461 (line in Coconut source)




__all__ = [  #470 (line in Coconut source)
    "Logic",  #471 (line in Coconut source)
    "asLogic",  #472 (line in Coconut source)
    "choose",  #473 (line in Coconut source)
    "delay",  #474 (line in Coconut source)
    "interleave",  #475 (line in Coconut source)
    "fairBind", "_coconut_op_U3e_U3e_U2d",  #476 (line in Coconut source)
    "msplit",  #478 (line in Coconut source)
    "ifte",  #479 (line in Coconut source)
    "once",  #480 (line in Coconut source)
    "lnot",  #481 (line in Coconut source)
    "reflect",  #482 (line in Coconut source)
    "results",  #483 (line in Coconut source)
    "observe",  #484 (line in Coconut source)
    "observeMany",  #485 (line in Coconut source)
    "observeAll",  #486 (line in Coconut source)
    "guard",  #487 (line in Coconut source)
    "LogicT",  #488 (line in Coconut source)
    "observeT",  #489 (line in Coconut source)
    "observeManyT",  #490 (line in Coconut source)
    "observeAllT",  #491 (line in Coconut source)
    "runLogicT",  #492 (line in Coconut source)
    "runLogic",  #493 (line in Coconut source)
    "hoistLogicT"]  #494 (line in Coconut source)
