#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3a9e8913

# Compiled with Coconut version 3.4.0-post_dev11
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #34 (line in Coconut source)

from prelude.base.classes import fmap  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.base.classes import Monadic  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.base.classes import asTypeOf  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.base.classes import bind  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.base.classes import fail  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.base.classes import liftIO  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.base.classes import pure  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.base.classes import guard  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.base.types import Unit  #37 (line in Coconut source)
from prelude.base.types import Maybe  #37 (line in Coconut source)
from prelude.base.types import Just  #37 (line in Coconut source)
from prelude.base.types import nothing  #37 (line in Coconut source)
from prelude.base.types import error  #37 (line in Coconut source)


#: what _pull returns when a computation has no more results
_end: T.Any = sentinel("_end")  #41 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #41 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #44 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #77 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #80 (line in Coconut source)
class _coconut_union_Logic(_coconut.union_base, Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #44 (line in Coconut source)
    """
    newtype Logic a
    -- a Monad, MonadPlus, MonadFail (fail is mzero), and Monoid (mappend
    --  is mplus); build one from pure, empty, choose, delay, and the
    --  functions below, and get its results with observe* or results
    --  (or toList)
    """  #51 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    if TYPE_CHECKING:  #44 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Logic[_coconut.typing.Any]], ...]]'  #44 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Logic[_coconut.typing.Any]]]'  #44 (line in Coconut source)
    else:  #44 (line in Coconut source)
        _coconut_union_variants = ('_Source', '_Iter', '_Pure', '_Empty', '_Delay', '_Alt', '_Interleave', '_Bind', '_FairBind', '_Split', '_Lift')  #44 (line in Coconut source)

    @staticmethod  #65 (line in Coconut source)
    def __pure__(x: T.Any) -> Logic:  #66 (line in Coconut source)
        return _Pure(x)  #66 (line in Coconut source)


    @staticmethod  #68 (line in Coconut source)
    def __fail__(msg: str) -> Logic:  #69 (line in Coconut source)
        return _Empty()  #69 (line in Coconut source)


    @staticmethod  #71 (line in Coconut source)
    def __empty__() -> Logic:  #72 (line in Coconut source)
        return _Empty()  #72 (line in Coconut source)


    @staticmethod  #74 (line in Coconut source)
    def __mempty__() -> Logic:  #75 (line in Coconut source)
        return _Empty()  #75 (line in Coconut source)


    def __fmap__(self: _coconut.typing.Union[_Source[_coconut_typevar_A_0], _Iter[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Empty[_coconut_typevar_A_0], _Delay[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Interleave[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _FairBind[_coconut_typevar_A_0], _Split[_coconut_typevar_A_0], _Lift[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Logic[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #77 (line in Coconut source)
        return _Bind(self, _coconut_base_compose(func, (_Pure, 0, False)))  #78 (line in Coconut source)


    def __bind__(self: _coconut.typing.Union[_Source[_coconut_typevar_A_0], _Iter[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Empty[_coconut_typevar_A_0], _Delay[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Interleave[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _FairBind[_coconut_typevar_A_0], _Split[_coconut_typevar_A_0], _Lift[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], Logic[_coconut_typevar_B_1]]) -> Logic[_coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #80 (line in Coconut source)
        return _Bind(self, func)  #81 (line in Coconut source)


    def __alt__(self: _coconut.typing.Union[_Source[_coconut_typevar_A_0], _Iter[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Empty[_coconut_typevar_A_0], _Delay[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Interleave[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _FairBind[_coconut_typevar_A_0], _Split[_coconut_typevar_A_0], _Lift[_coconut_typevar_A_0]], other: T.Any) -> Logic:  # pyright: ignore[reportGeneralTypeIssues]  #83 (line in Coconut source)
        return _Alt(self, asLogic(other))  #84 (line in Coconut source)


    @_coconut_tco  #86 (line in Coconut source)
    def __mappend__(self: _coconut.typing.Union[_Source[_coconut_typevar_A_0], _Iter[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Empty[_coconut_typevar_A_0], _Delay[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Interleave[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _FairBind[_coconut_typevar_A_0], _Split[_coconut_typevar_A_0], _Lift[_coconut_typevar_A_0]], other: T.Any) -> Logic:  # pyright: ignore[reportGeneralTypeIssues]  #86 (line in Coconut source)
        return _coconut_tail_call_of(self.__alt__)(other)  #86 (line in Coconut source)


    @staticmethod  #88 (line in Coconut source)
    def __lift__(m: T.Any) -> Logic:  #89 (line in Coconut source)
        return _Lift(m)  #89 (line in Coconut source)


    @staticmethod  #91 (line in Coconut source)
    def __liftIO__(io: T.Any) -> Logic:  #92 (line in Coconut source)
        return _Lift(liftIO(io))  #92 (line in Coconut source)


    @_coconut_tco  #94 (line in Coconut source)
    def __toList__(self: _coconut.typing.Union[_Source[_coconut_typevar_A_0], _Iter[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Empty[_coconut_typevar_A_0], _Delay[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Interleave[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _FairBind[_coconut_typevar_A_0], _Split[_coconut_typevar_A_0], _Lift[_coconut_typevar_A_0]]) -> T.Iterator[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #94 (line in Coconut source)
        return _coconut_tail_call_of(results)(self)  #94 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #44 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Logic'))(_coconut_union_Logic)  #44 (line in Coconut source)
if TYPE_CHECKING:  #52 (line in Coconut source)
    class _coconut_data_fields__Source(_coconut.typing.Tuple['_coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #52 (line in Coconut source)
        __match_args__ = ('make',)  #52 (line in Coconut source)
        def __new__(cls, make: '_coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]') -> '_Source[_coconut.typing.Any]':  #52 (line in Coconut source)
            raise _coconut.NotImplementedError()  #52 (line in Coconut source)
        @_coconut.property  #52 (line in Coconut source)
        def make(self) -> '_coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]':  #52 (line in Coconut source)
            raise _coconut.NotImplementedError()  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    class _coconut_data_fields__Source(_coconut.typing.NamedTuple("_Source", [("make", '_coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #52 (line in Coconut source)
        __slots__ = ()  #52 (line in Coconut source)
class _Source(_coconut_union_Logic[_coconut_typevar_A_0], _coconut_data_fields__Source[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('make',)  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        make: _coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (make,) = _coconut.data_field_getters(1)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('make',))  #52 (line in Coconut source)
if TYPE_CHECKING:  #53 (line in Coconut source)
    class _coconut_data_fields__Iter(_coconut.typing.Tuple['T.Iterator[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #53 (line in Coconut source)
        __match_args__ = ('it',)  #53 (line in Coconut source)
        def __new__(cls, it: 'T.Iterator[T.Any]') -> '_Iter[_coconut.typing.Any]':  #53 (line in Coconut source)
            raise _coconut.NotImplementedError()  #53 (line in Coconut source)
        @_coconut.property  #53 (line in Coconut source)
        def it(self) -> 'T.Iterator[T.Any]':  #53 (line in Coconut source)
            raise _coconut.NotImplementedError()  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    class _coconut_data_fields__Iter(_coconut.typing.NamedTuple("_Iter", [("it", 'T.Iterator[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #53 (line in Coconut source)
        __slots__ = ()  #53 (line in Coconut source)
class _Iter(_coconut_union_Logic[_coconut_typevar_A_0], _coconut_data_fields__Iter[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('it',)  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        it: T.Iterator[T.Any]  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (it,) = _coconut.data_field_getters(1)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('it',))  #53 (line in Coconut source)
if TYPE_CHECKING:  #54 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #54 (line in Coconut source)
        __match_args__ = ('x',)  #54 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Pure[_coconut.typing.Any]':  #54 (line in Coconut source)
            raise _coconut.NotImplementedError()  #54 (line in Coconut source)
        @_coconut.property  #54 (line in Coconut source)
        def x(self) -> 'T.Any':  #54 (line in Coconut source)
            raise _coconut.NotImplementedError()  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut.typing.NamedTuple("_Pure", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #54 (line in Coconut source)
        __slots__ = ()  #54 (line in Coconut source)
class _Pure(_coconut_union_Logic[_coconut_typevar_A_0], _coconut_data_fields__Pure[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('x',)  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        x: T.Any  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #54 (line in Coconut source)
class _Empty(_coconut_union_Logic[_coconut_typevar_A_0], _coconut.collections.namedtuple("_Empty", ()), _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ()  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)

if TYPE_CHECKING:  #56 (line in Coconut source)
    class _coconut_data_fields__Delay(_coconut.typing.Tuple['_coconut.typing.Callable[[], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #56 (line in Coconut source)
        __match_args__ = ('thunk',)  #56 (line in Coconut source)
        def __new__(cls, thunk: '_coconut.typing.Callable[[], T.Any]') -> '_Delay[_coconut.typing.Any]':  #56 (line in Coconut source)
            raise _coconut.NotImplementedError()  #56 (line in Coconut source)
        @_coconut.property  #56 (line in Coconut source)
        def thunk(self) -> '_coconut.typing.Callable[[], T.Any]':  #56 (line in Coconut source)
            raise _coconut.NotImplementedError()  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    class _coconut_data_fields__Delay(_coconut.typing.NamedTuple("_Delay", [("thunk", '_coconut.typing.Callable[[], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #56 (line in Coconut source)
        __slots__ = ()  #56 (line in Coconut source)
class _Delay(_coconut_union_Logic[_coconut_typevar_A_0], _coconut_data_fields__Delay[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('thunk',)  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        thunk: _coconut.typing.Callable[[], T.Any]  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (thunk,) = _coconut.data_field_getters(1)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('thunk',))  #56 (line in Coconut source)
if TYPE_CHECKING:  #57 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.typing.Tuple['Logic', 'Logic'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #57 (line in Coconut source)
        __match_args__ = ('left', 'right')  #57 (line in Coconut source)
        def __new__(cls, left: 'Logic', right: 'Logic') -> '_Alt[_coconut.typing.Any]':  #57 (line in Coconut source)
            raise _coconut.NotImplementedError()  #57 (line in Coconut source)
        @_coconut.property  #57 (line in Coconut source)
        def left(self) -> 'Logic':  #57 (line in Coconut source)
            raise _coconut.NotImplementedError()  #57 (line in Coconut source)
        @_coconut.property  #57 (line in Coconut source)
        def right(self) -> 'Logic':  #57 (line in Coconut source)
            raise _coconut.NotImplementedError()  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.typing.NamedTuple("_Alt", [("left", 'Logic'), ("right", 'Logic')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #57 (line in Coconut source)
        __slots__ = ()  #57 (line in Coconut source)
class _Alt(_coconut_union_Logic[_coconut_typevar_A_0], _coconut_data_fields__Alt[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('left', 'right')  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        left: Logic  #57 (line in Coconut source)
        right: Logic  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #57 (line in Coconut source)
if TYPE_CHECKING:  #58 (line in Coconut source)
    class _coconut_data_fields__Interleave(_coconut.typing.Tuple['Logic', 'Logic'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #58 (line in Coconut source)
        __match_args__ = ('left', 'right')  #58 (line in Coconut source)
        def __new__(cls, left: 'Logic', right: 'Logic') -> '_Interleave[_coconut.typing.Any]':  #58 (line in Coconut source)
            raise _coconut.NotImplementedError()  #58 (line in Coconut source)
        @_coconut.property  #58 (line in Coconut source)
        def left(self) -> 'Logic':  #58 (line in Coconut source)
            raise _coconut.NotImplementedError()  #58 (line in Coconut source)
        @_coconut.property  #58 (line in Coconut source)
        def right(self) -> 'Logic':  #58 (line in Coconut source)
            raise _coconut.NotImplementedError()  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    class _coconut_data_fields__Interleave(_coconut.typing.NamedTuple("_Interleave", [("left", 'Logic'), ("right", 'Logic')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #58 (line in Coconut source)
        __slots__ = ()  #58 (line in Coconut source)
class _Interleave(_coconut_union_Logic[_coconut_typevar_A_0], _coconut_data_fields__Interleave[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('left', 'right')  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        left: Logic  #58 (line in Coconut source)
        right: Logic  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #58 (line in Coconut source)
if TYPE_CHECKING:  #59 (line in Coconut source)
    class _coconut_data_fields__Bind(_coconut.typing.Tuple['Logic', '_coconut.typing.Callable[[T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #59 (line in Coconut source)
        __match_args__ = ('m', 'func')  #59 (line in Coconut source)
        def __new__(cls, m: 'Logic', func: '_coconut.typing.Callable[[T.Any], T.Any]') -> '_Bind[_coconut.typing.Any]':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def m(self) -> 'Logic':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    class _coconut_data_fields__Bind(_coconut.typing.NamedTuple("_Bind", [("m", 'Logic'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #59 (line in Coconut source)
        __slots__ = ()  #59 (line in Coconut source)
class _Bind(_coconut_union_Logic[_coconut_typevar_A_0], _coconut_data_fields__Bind[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('m', 'func')  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        m: Logic  #59 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m, func,) = _coconut.data_field_getters(2)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('m', 'func'))  #59 (line in Coconut source)
if TYPE_CHECKING:  #60 (line in Coconut source)
    class _coconut_data_fields__FairBind(_coconut.typing.Tuple['Logic', '_coconut.typing.Callable[[T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #60 (line in Coconut source)
        __match_args__ = ('m', 'func')  #60 (line in Coconut source)
        def __new__(cls, m: 'Logic', func: '_coconut.typing.Callable[[T.Any], T.Any]') -> '_FairBind[_coconut.typing.Any]':  #60 (line in Coconut source)
            raise _coconut.NotImplementedError()  #60 (line in Coconut source)
        @_coconut.property  #60 (line in Coconut source)
        def m(self) -> 'Logic':  #60 (line in Coconut source)
            raise _coconut.NotImplementedError()  #60 (line in Coconut source)
        @_coconut.property  #60 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #60 (line in Coconut source)
            raise _coconut.NotImplementedError()  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    class _coconut_data_fields__FairBind(_coconut.typing.NamedTuple("_FairBind", [("m", 'Logic'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #60 (line in Coconut source)
        __slots__ = ()  #60 (line in Coconut source)
class _FairBind(_coconut_union_Logic[_coconut_typevar_A_0], _coconut_data_fields__FairBind[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('m', 'func')  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        m: Logic  #60 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m, func,) = _coconut.data_field_getters(2)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('m', 'func'))  #60 (line in Coconut source)
if TYPE_CHECKING:  #61 (line in Coconut source)
    class _coconut_data_fields__Split(_coconut.typing.Tuple['Logic'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #61 (line in Coconut source)
        __match_args__ = ('m',)  #61 (line in Coconut source)
        def __new__(cls, m: 'Logic') -> '_Split[_coconut.typing.Any]':  #61 (line in Coconut source)
            raise _coconut.NotImplementedError()  #61 (line in Coconut source)
        @_coconut.property  #61 (line in Coconut source)
        def m(self) -> 'Logic':  #61 (line in Coconut source)
            raise _coconut.NotImplementedError()  #61 (line in Coconut source)
else:  #61 (line in Coconut source)
    class _coconut_data_fields__Split(_coconut.typing.NamedTuple("_Split", [("m", 'Logic')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #61 (line in Coconut source)
        __slots__ = ()  #61 (line in Coconut source)
class _Split(_coconut_union_Logic[_coconut_typevar_A_0], _coconut_data_fields__Split[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('m',)  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        m: Logic  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m,) = _coconut.data_field_getters(1)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('m',))  #61 (line in Coconut source)
if TYPE_CHECKING:  #62 (line in Coconut source)
    class _coconut_data_fields__Lift(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #62 (line in Coconut source)
        __match_args__ = ('action',)  #62 (line in Coconut source)
        def __new__(cls, action: 'T.Any') -> '_Lift[_coconut.typing.Any]':  #62 (line in Coconut source)
            raise _coconut.NotImplementedError()  #62 (line in Coconut source)
        @_coconut.property  #62 (line in Coconut source)
        def action(self) -> 'T.Any':  #62 (line in Coconut source)
            raise _coconut.NotImplementedError()  #62 (line in Coconut source)
else:  #62 (line in Coconut source)
    class _coconut_data_fields__Lift(_coconut.typing.NamedTuple("_Lift", [("action", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #62 (line in Coconut source)
        __slots__ = ()  #62 (line in Coconut source)
class _Lift(_coconut_union_Logic[_coconut_typevar_A_0], _coconut_data_fields__Lift[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('action',)  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        action: T.Any  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #62 (line in Coconut source)

if TYPE_CHECKING:  #44 (line in Coconut source)
    Logic = _coconut.typing.Union[_Source[_coconut_typevar_A_0], _Iter[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Empty[_coconut_typevar_A_0], _Delay[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Interleave[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _FairBind[_coconut_typevar_A_0], _Split[_coconut_typevar_A_0], _Lift[_coconut_typevar_A_0]]  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    _coconut_union_Logic.__union_variants__ = (_Source, _Iter, _Pure, _Empty, _Delay, _Alt, _Interleave, _Bind, _FairBind, _Split, _Lift)  #44 (line in Coconut source)
    _coconut_union_Logic.__union__ = _coconut_union_Logic  #44 (line in Coconut source)
    Logic = _coconut_union_Logic  #44 (line in Coconut source)

_mzero: Logic = _Empty()  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #100 (line in Coconut source)

def choose(xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> Logic[_coconut_typevar_A_1]:  #100 (line in Coconut source)
    """
    choose :: [a] -> Logic a
    -- the elements of xs as results (each run iterates over xs afresh; a
    --  one-shot iterator like count() is cached with reiterable, so that
    --  every run and branch sees all of it)
    """  #106 (line in Coconut source)
    return _Source(const(reiterable(xs) if iter(xs) is xs else xs))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choose)  #100 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #110 (line in Coconut source)

@_coconut_tco  #110 (line in Coconut source)
def asLogic(m: Logic[_coconut_typevar_A_2]) -> Logic[_coconut_typevar_A_2]:  #110 (line in Coconut source)
    """
    asLogic :: Logic a -> Logic a
    -- resolves placeholders like pure(x) and empty to Logic
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(m, _mzero)  #115 (line in Coconut source)


# The interpreter: _pull(node, stack) finds node's next result, returning
# (result, the computation of the remaining results), or (_end, _Empty())
# if there are none. It descends into the first subcomputation, pushing a
# frame that says what to do with the subcomputation's answer, then (in
# _answer) pops the frames off again. Both are tail recursive, so Coconut's
# TCO runs them as a loop, and the stack is a linked list of tuples.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asLogic)  #110 (line in Coconut source)


class _coconut_union__Frame(_coconut.union_base):  #126 (line in Coconut source)
    __slots__ = ()  #126 (line in Coconut source)
    if TYPE_CHECKING:  #126 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_AltK], _coconut.typing.Type[_InterleaveK], _coconut.typing.Type[_BindK], _coconut.typing.Type[_FairBindK], _coconut.typing.Type[_SplitK]], ...]]'  #126 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Frame]]'  #126 (line in Coconut source)
    else:  #126 (line in Coconut source)
        _coconut_union_variants = ('_AltK', '_InterleaveK', '_BindK', '_FairBindK', '_SplitK')  #126 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Frame'))(_coconut_union__Frame)  #126 (line in Coconut source)
class _AltK(_coconut_union__Frame, _coconut.typing.NamedTuple("_AltK", [("right", 'Logic')]), _coconut.union_variant):  #127 (line in Coconut source)
    __slots__ = ()  #127 (line in Coconut source)
    _coconut_is_data = True  #127 (line in Coconut source)
    __match_args__ = ('right',)  #127 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #127 (line in Coconut source)
    def __eq__(self, other):  #127 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #127 (line in Coconut source)
    def __hash__(self):  #127 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #127 (line in Coconut source)
    if not TYPE_CHECKING:  #127 (line in Coconut source)
        right: Logic  #127 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #127 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #127 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #127 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #127 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #127 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (right,) = _coconut.data_field_getters(1)  #127 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #127 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('right',))  #127 (line in Coconut source)
class _InterleaveK(_coconut_union__Frame, _coconut.typing.NamedTuple("_InterleaveK", [("right", 'Logic')]), _coconut.union_variant):  #128 (line in Coconut source)
    __slots__ = ()  #128 (line in Coconut source)
    _coconut_is_data = True  #128 (line in Coconut source)
    __match_args__ = ('right',)  #128 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #128 (line in Coconut source)
    def __eq__(self, other):  #128 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        right: Logic  #128 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #128 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #128 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #128 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #128 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #128 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (right,) = _coconut.data_field_getters(1)  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('right',))  #128 (line in Coconut source)
class _BindK(_coconut_union__Frame, _coconut.typing.NamedTuple("_BindK", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #129 (line in Coconut source)
    __slots__ = ()  #129 (line in Coconut source)
    _coconut_is_data = True  #129 (line in Coconut source)
    __match_args__ = ('func',)  #129 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #129 (line in Coconut source)
    def __eq__(self, other):  #129 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #129 (line in Coconut source)
    def __hash__(self):  #129 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #129 (line in Coconut source)
    if not TYPE_CHECKING:  #129 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #129 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #129 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #129 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #129 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #129 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #129 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #129 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #129 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #129 (line in Coconut source)
class _FairBindK(_coconut_union__Frame, _coconut.typing.NamedTuple("_FairBindK", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #130 (line in Coconut source)
    __slots__ = ()  #130 (line in Coconut source)
    _coconut_is_data = True  #130 (line in Coconut source)
    __match_args__ = ('func',)  #130 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #130 (line in Coconut source)
    def __eq__(self, other):  #130 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #130 (line in Coconut source)
    def __hash__(self):  #130 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #130 (line in Coconut source)
    if not TYPE_CHECKING:  #130 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #130 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #130 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #130 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #130 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #130 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #130 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #130 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #130 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #130 (line in Coconut source)
class _SplitK(_coconut_union__Frame, _coconut.collections.namedtuple("_SplitK", ()), _coconut.union_variant):  #131 (line in Coconut source)
    __slots__ = ()  #131 (line in Coconut source)
    _coconut_is_data = True  #131 (line in Coconut source)
    __match_args__ = ()  #131 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #131 (line in Coconut source)
    def __eq__(self, other):  #131 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #131 (line in Coconut source)
    def __hash__(self):  #131 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #131 (line in Coconut source)
    if not TYPE_CHECKING:  #131 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #131 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #131 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #131 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #131 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #131 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #131 (line in Coconut source)



if TYPE_CHECKING:  #126 (line in Coconut source)
    _Frame = _AltK | _InterleaveK | _BindK | _FairBindK | _SplitK  #126 (line in Coconut source)
else:  #126 (line in Coconut source)
    _coconut_union__Frame.__union_variants__ = (_AltK, _InterleaveK, _BindK, _FairBindK, _SplitK)  #126 (line in Coconut source)
    _coconut_union__Frame.__union__ = _coconut_union__Frame  #126 (line in Coconut source)
    _Frame = _coconut_union__Frame  #126 (line in Coconut source)

if TYPE_CHECKING:  #134 (line in Coconut source)
    _Stack: _coconut.typing.TypeAlias = 'T.Tuple[T.Any, ...]'  #134 (line in Coconut source)
else:  #134 (line in Coconut source)
    _Stack = _coconut_type_alias('_Stack', 'T.Tuple[T.Any, ...]', _coconut.globals())  #134 (line in Coconut source)



class _Lifted(_coconut.typing.NamedTuple("_Lifted", [("action", 'T.Any'), ("stack", '_Stack')])):  #137 (line in Coconut source)
    """
    What _pull returns as the result when it gets to an action of another
    monad: _answer(the action's result, _Empty(), stack) goes on from there.
    """  #141 (line in Coconut source)


    __slots__ = ()  #137 (line in Coconut source)
    _coconut_is_data = True  #137 (line in Coconut source)
    __match_args__ = ('action', 'stack')  #137 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #137 (line in Coconut source)
    def __eq__(self, other):  #137 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #137 (line in Coconut source)
    def __hash__(self):  #137 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #137 (line in Coconut source)
    if not TYPE_CHECKING:  #137 (line in Coconut source)
        action: T.Any  #137 (line in Coconut source)
        stack: _Stack  #137 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #137 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #137 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #137 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #137 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #137 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action, stack,) = _coconut.data_field_getters(2)  #137 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #137 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action', 'stack'))  #137 (line in Coconut source)

@_coconut_tco  #144 (line in Coconut source)
def _pull(node: Logic, stack: _Stack) -> (_coconut.typing.Tuple[T.Any, Logic]):  #144 (line in Coconut source)
    while True:  #144 (line in Coconut source)
        _coconut_case_match_to_0 = node  #145 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #146 (line in Coconut source)
        _coconut_match_set_name_make = _coconut_sentinel  #146 (line in Coconut source)
        if TYPE_CHECKING:  #146 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #146 (line in Coconut source)
            make = _coconut_sentinel  #146 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Source):  #146 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, _Source, '_Source', 1)  #146 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #146 (line in Coconut source)
                _coconut_match_set_name_make = _coconut_match_temp_0[0]  #146 (line in Coconut source)
                _coconut_case_match_check_0 = True  #146 (line in Coconut source)
        if _coconut_case_match_check_0:  #146 (line in Coconut source)
            if _coconut_match_set_name_make is not _coconut_sentinel:  #146 (line in Coconut source)
                make = _coconut_match_set_name_make  #146 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #146 (line in Coconut source)
            try:  #147 (line in Coconut source)
                _coconut_tre_check_0 = _pull is _coconut_recursive_func_0  #147 (line in Coconut source)
            except _coconut.NameError:  #147 (line in Coconut source)
                _coconut_tre_check_0 = False  #147 (line in Coconut source)
            if _coconut_tre_check_0:  #147 (line in Coconut source)
                (node, stack,) = (_Iter(iter(make())), stack,)  #147 (line in Coconut source)
                continue  #147 (line in Coconut source)
            else:  #147 (line in Coconut source)
                return _coconut_tail_call_of(_pull)(_Iter(iter(make())), stack)  #147 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #148 (line in Coconut source)
            _coconut_match_set_name_it = _coconut_sentinel  #148 (line in Coconut source)
            if TYPE_CHECKING:  #148 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #148 (line in Coconut source)
                it = _coconut_sentinel  #148 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Iter):  #148 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, _Iter, '_Iter', 1)  #148 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #148 (line in Coconut source)
                    _coconut_match_set_name_it = _coconut_match_temp_1[0]  #148 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #148 (line in Coconut source)
            if _coconut_case_match_check_0:  #148 (line in Coconut source)
                if _coconut_match_set_name_it is not _coconut_sentinel:  #148 (line in Coconut source)
                    it = _coconut_match_set_name_it  #148 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #148 (line in Coconut source)
                y = next(it, _end)  #149 (line in Coconut source)
                return _coconut_tail_call_of(_answer)(y, _Empty() if y is _end else node, stack)  #150 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #151 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #151 (line in Coconut source)
            if TYPE_CHECKING:  #151 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #151 (line in Coconut source)
                x = _coconut_sentinel  #151 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Pure):  #151 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, _Pure, '_Pure', 1)  #151 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #151 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2[0]  #151 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #151 (line in Coconut source)
            if _coconut_case_match_check_0:  #151 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #151 (line in Coconut source)
                    x = _coconut_match_set_name_x  #151 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #151 (line in Coconut source)
                return _coconut_tail_call_of(_answer)(x, _Empty(), stack)  #152 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #153 (line in Coconut source)
            if TYPE_CHECKING:  #153 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #153 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Empty):  #153 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_0, _Empty, '_Empty', 0)  #153 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #153 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #153 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #153 (line in Coconut source)
                return _coconut_tail_call_of(_answer)(_end, node, stack)  #154 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #155 (line in Coconut source)
            _coconut_match_set_name_thunk = _coconut_sentinel  #155 (line in Coconut source)
            if TYPE_CHECKING:  #155 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #155 (line in Coconut source)
                thunk = _coconut_sentinel  #155 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Delay):  #155 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_case_match_to_0, _Delay, '_Delay', 1)  #155 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #155 (line in Coconut source)
                    _coconut_match_set_name_thunk = _coconut_match_temp_4[0]  #155 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #155 (line in Coconut source)
            if _coconut_case_match_check_0:  #155 (line in Coconut source)
                if _coconut_match_set_name_thunk is not _coconut_sentinel:  #155 (line in Coconut source)
                    thunk = _coconut_match_set_name_thunk  #155 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #155 (line in Coconut source)
                try:  #156 (line in Coconut source)
                    _coconut_tre_check_0 = _pull is _coconut_recursive_func_0  #156 (line in Coconut source)
                except _coconut.NameError:  #156 (line in Coconut source)
                    _coconut_tre_check_0 = False  #156 (line in Coconut source)
                if _coconut_tre_check_0:  #156 (line in Coconut source)
                    (node, stack,) = (asLogic(thunk()), stack,)  #156 (line in Coconut source)
                    continue  #156 (line in Coconut source)
                else:  #156 (line in Coconut source)
                    return _coconut_tail_call_of(_pull)(asLogic(thunk()), stack)  #156 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #157 (line in Coconut source)
            _coconut_match_set_name_left = _coconut_sentinel  #157 (line in Coconut source)
            _coconut_match_set_name_right = _coconut_sentinel  #157 (line in Coconut source)
            if TYPE_CHECKING:  #157 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #157 (line in Coconut source)
                left = _coconut_sentinel  #157 (line in Coconut source)
                right = _coconut_sentinel  #157 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Alt):  #157 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_case_match_to_0, _Alt, '_Alt', 2)  #157 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #157 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_5[0]  #157 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_5[1]  #157 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #157 (line in Coconut source)
            if _coconut_case_match_check_0:  #157 (line in Coconut source)
                if _coconut_match_set_name_left is not _coconut_sentinel:  #157 (line in Coconut source)
                    left = _coconut_match_set_name_left  #157 (line in Coconut source)
                if _coconut_match_set_name_right is not _coconut_sentinel:  #157 (line in Coconut source)
                    right = _coconut_match_set_name_right  #157 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #157 (line in Coconut source)
                try:  #158 (line in Coconut source)
                    _coconut_tre_check_0 = _pull is _coconut_recursive_func_0  #158 (line in Coconut source)
                except _coconut.NameError:  #158 (line in Coconut source)
                    _coconut_tre_check_0 = False  #158 (line in Coconut source)
                if _coconut_tre_check_0:  #158 (line in Coconut source)
                    (node, stack,) = (left, (_AltK(right), stack),)  #158 (line in Coconut source)
                    continue  #158 (line in Coconut source)
                else:  #158 (line in Coconut source)
                    return _coconut_tail_call_of(_pull)(left, (_AltK(right), stack))  #158 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #159 (line in Coconut source)
            _coconut_match_set_name_first = _coconut_sentinel  #159 (line in Coconut source)
            _coconut_match_set_name_second = _coconut_sentinel  #159 (line in Coconut source)
            if TYPE_CHECKING:  #159 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #159 (line in Coconut source)
                first = _coconut_sentinel  #159 (line in Coconut source)
                second = _coconut_sentinel  #159 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Interleave):  #159 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_case_match_to_0, _Interleave, '_Interleave', 2)  #159 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #159 (line in Coconut source)
                    _coconut_match_set_name_first = _coconut_match_temp_6[0]  #159 (line in Coconut source)
                    _coconut_match_set_name_second = _coconut_match_temp_6[1]  #159 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #159 (line in Coconut source)
            if _coconut_case_match_check_0:  #159 (line in Coconut source)
                if _coconut_match_set_name_first is not _coconut_sentinel:  #159 (line in Coconut source)
                    first = _coconut_match_set_name_first  #159 (line in Coconut source)
                if _coconut_match_set_name_second is not _coconut_sentinel:  #159 (line in Coconut source)
                    second = _coconut_match_set_name_second  #159 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #159 (line in Coconut source)
                try:  #160 (line in Coconut source)
                    _coconut_tre_check_0 = _pull is _coconut_recursive_func_0  #160 (line in Coconut source)
                except _coconut.NameError:  #160 (line in Coconut source)
                    _coconut_tre_check_0 = False  #160 (line in Coconut source)
                if _coconut_tre_check_0:  #160 (line in Coconut source)
                    (node, stack,) = (first, (_InterleaveK(second), stack),)  #160 (line in Coconut source)
                    continue  #160 (line in Coconut source)
                else:  #160 (line in Coconut source)
                    return _coconut_tail_call_of(_pull)(first, (_InterleaveK(second), stack))  #160 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #161 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #161 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #161 (line in Coconut source)
            if TYPE_CHECKING:  #161 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #161 (line in Coconut source)
                m = _coconut_sentinel  #161 (line in Coconut source)
                func = _coconut_sentinel  #161 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Bind):  #161 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_case_match_to_0, _Bind, '_Bind', 2)  #161 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #161 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_7[0]  #161 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_7[1]  #161 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #161 (line in Coconut source)
            if _coconut_case_match_check_0:  #161 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #161 (line in Coconut source)
                    m = _coconut_match_set_name_m  #161 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #161 (line in Coconut source)
                    func = _coconut_match_set_name_func  #161 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #161 (line in Coconut source)
                try:  #162 (line in Coconut source)
                    _coconut_tre_check_0 = _pull is _coconut_recursive_func_0  #162 (line in Coconut source)
                except _coconut.NameError:  #162 (line in Coconut source)
                    _coconut_tre_check_0 = False  #162 (line in Coconut source)
                if _coconut_tre_check_0:  #162 (line in Coconut source)
                    (node, stack,) = (m, (_BindK(func), stack),)  #162 (line in Coconut source)
                    continue  #162 (line in Coconut source)
                else:  #162 (line in Coconut source)
                    return _coconut_tail_call_of(_pull)(m, (_BindK(func), stack))  #162 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #163 (line in Coconut source)
            _coconut_match_set_name_fair_m = _coconut_sentinel  #163 (line in Coconut source)
            _coconut_match_set_name_fair_func = _coconut_sentinel  #163 (line in Coconut source)
            if TYPE_CHECKING:  #163 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #163 (line in Coconut source)
                fair_m = _coconut_sentinel  #163 (line in Coconut source)
                fair_func = _coconut_sentinel  #163 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _FairBind):  #163 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_case_match_to_0, _FairBind, '_FairBind', 2)  #163 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #163 (line in Coconut source)
                    _coconut_match_set_name_fair_m = _coconut_match_temp_8[0]  #163 (line in Coconut source)
                    _coconut_match_set_name_fair_func = _coconut_match_temp_8[1]  #163 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #163 (line in Coconut source)
            if _coconut_case_match_check_0:  #163 (line in Coconut source)
                if _coconut_match_set_name_fair_m is not _coconut_sentinel:  #163 (line in Coconut source)
                    fair_m = _coconut_match_set_name_fair_m  #163 (line in Coconut source)
                if _coconut_match_set_name_fair_func is not _coconut_sentinel:  #163 (line in Coconut source)
                    fair_func = _coconut_match_set_name_fair_func  #163 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #163 (line in Coconut source)
                try:  #164 (line in Coconut source)
                    _coconut_tre_check_0 = _pull is _coconut_recursive_func_0  #164 (line in Coconut source)
                except _coconut.NameError:  #164 (line in Coconut source)
                    _coconut_tre_check_0 = False  #164 (line in Coconut source)
                if _coconut_tre_check_0:  #164 (line in Coconut source)
                    (node, stack,) = (fair_m, (_FairBindK(fair_func), stack),)  #164 (line in Coconut source)
                    continue  #164 (line in Coconut source)
                else:  #164 (line in Coconut source)
                    return _coconut_tail_call_of(_pull)(fair_m, (_FairBindK(fair_func), stack))  #164 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #165 (line in Coconut source)
            _coconut_match_set_name_split_m = _coconut_sentinel  #165 (line in Coconut source)
            if TYPE_CHECKING:  #165 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #165 (line in Coconut source)
                split_m = _coconut_sentinel  #165 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Split):  #165 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_case_match_to_0, _Split, '_Split', 1)  #165 (line in Coconut source)
                if _coconut_match_temp_9 is not None:  #165 (line in Coconut source)
                    _coconut_match_set_name_split_m = _coconut_match_temp_9[0]  #165 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #165 (line in Coconut source)
            if _coconut_case_match_check_0:  #165 (line in Coconut source)
                if _coconut_match_set_name_split_m is not _coconut_sentinel:  #165 (line in Coconut source)
                    split_m = _coconut_match_set_name_split_m  #165 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #165 (line in Coconut source)
                try:  #166 (line in Coconut source)
                    _coconut_tre_check_0 = _pull is _coconut_recursive_func_0  #166 (line in Coconut source)
                except _coconut.NameError:  #166 (line in Coconut source)
                    _coconut_tre_check_0 = False  #166 (line in Coconut source)
                if _coconut_tre_check_0:  #166 (line in Coconut source)
                    (node, stack,) = (split_m, (_SplitK(), stack),)  #166 (line in Coconut source)
                    continue  #166 (line in Coconut source)
                else:  #166 (line in Coconut source)
                    return _coconut_tail_call_of(_pull)(split_m, (_SplitK(), stack))  #166 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #167 (line in Coconut source)
            _coconut_match_set_name_action = _coconut_sentinel  #167 (line in Coconut source)
            if TYPE_CHECKING:  #167 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #167 (line in Coconut source)
                action = _coconut_sentinel  #167 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Lift):  #167 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_case_match_to_0, _Lift, '_Lift', 1)  #167 (line in Coconut source)
                if _coconut_match_temp_10 is not None:  #167 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_10[0]  #167 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #167 (line in Coconut source)
            if _coconut_case_match_check_0:  #167 (line in Coconut source)
                if _coconut_match_set_name_action is not _coconut_sentinel:  #167 (line in Coconut source)
                    action = _coconut_match_set_name_action  #167 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #167 (line in Coconut source)
                return (_Lifted(action, stack), _Empty())  #168 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #145 (line in Coconut source)
            if TYPE_CHECKING:  #145 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #145 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _Source) or _coconut.isinstance(_coconut_case_match_to_0, _Iter) or _coconut.isinstance(_coconut_case_match_to_0, _Pure) or _coconut.isinstance(_coconut_case_match_to_0, _Empty) or _coconut.isinstance(_coconut_case_match_to_0, _Delay) or _coconut.isinstance(_coconut_case_match_to_0, _Alt) or _coconut.isinstance(_coconut_case_match_to_0, _Interleave) or _coconut.isinstance(_coconut_case_match_to_0, _Bind) or _coconut.isinstance(_coconut_case_match_to_0, _FairBind) or _coconut.isinstance(_coconut_case_match_to_0, _Split) or _coconut.isinstance(_coconut_case_match_to_0, _Lift):  #145 (line in Coconut source)
                    _coconut.match_already_handled()  #145 (line in Coconut source)
                else:  #145 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #145 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #145 (line in Coconut source)

        raise TypeError("not a Logic computation: {_coconut_format_0!r}".format(_coconut_format_0=(node)))  #169 (line in Coconut source)
        return None  #144 (line in Coconut source)


_coconut_recursive_func_0 = _pull  #144 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pull)  #144 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def _answer(x: T.Any, rest: Logic, stack: _Stack) -> (_coconut.typing.Tuple[T.Any, Logic]):  #172 (line in Coconut source)
    while True:  #172 (line in Coconut source)
        if not stack:  #173 (line in Coconut source)
            return (x, rest)  #174 (line in Coconut source)
        frame, above = stack  #175 (line in Coconut source)
        if x is _end:  #176 (line in Coconut source)
# an exhausted left side of <|> or interleave leaves the right side;
#  an exhausted m leaves m >>= f with nothing
            _coconut_case_match_to_1 = frame  #179 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #180 (line in Coconut source)
            _coconut_match_set_name_right = _coconut_sentinel  #180 (line in Coconut source)
            if TYPE_CHECKING:  #180 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #180 (line in Coconut source)
                right = _coconut_sentinel  #180 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _AltK):  #180 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_case_match_to_1, _AltK, '_AltK', 1)  #180 (line in Coconut source)
                if _coconut_match_temp_11 is not None:  #180 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_11[0]  #180 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #180 (line in Coconut source)
            if _coconut_case_match_check_1:  #180 (line in Coconut source)
                if _coconut_match_set_name_right is not _coconut_sentinel:  #180 (line in Coconut source)
                    right = _coconut_match_set_name_right  #180 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #180 (line in Coconut source)
                return _coconut_tail_call_of(_pull)(right, above)  #181 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #182 (line in Coconut source)
                _coconut_match_set_name_second = _coconut_sentinel  #182 (line in Coconut source)
                if TYPE_CHECKING:  #182 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #182 (line in Coconut source)
                    second = _coconut_sentinel  #182 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _InterleaveK):  #182 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_data_fields(_coconut_case_match_to_1, _InterleaveK, '_InterleaveK', 1)  #182 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #182 (line in Coconut source)
                        _coconut_match_set_name_second = _coconut_match_temp_12[0]  #182 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #182 (line in Coconut source)
                if _coconut_case_match_check_1:  #182 (line in Coconut source)
                    if _coconut_match_set_name_second is not _coconut_sentinel:  #182 (line in Coconut source)
                        second = _coconut_match_set_name_second  #182 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #182 (line in Coconut source)
                    return _coconut_tail_call_of(_pull)(second, above)  #183 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #184 (line in Coconut source)
                if TYPE_CHECKING:  #184 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #184 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _SplitK):  #184 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_case_match_to_1, _SplitK, '_SplitK', 0)  #184 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #184 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #184 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #184 (line in Coconut source)
                    try:  #185 (line in Coconut source)
                        _coconut_tre_check_0 = _answer is _coconut_recursive_func_1  #185 (line in Coconut source)
                    except _coconut.NameError:  #185 (line in Coconut source)
                        _coconut_tre_check_0 = False  #185 (line in Coconut source)
                    if _coconut_tre_check_0:  #185 (line in Coconut source)
                        (x, rest, stack,) = (nothing, _Empty(), above,)  #185 (line in Coconut source)
                        continue  #185 (line in Coconut source)
                    else:  #185 (line in Coconut source)
                        return _coconut_tail_call_of(_answer)(nothing, _Empty(), above)  #185 (line in Coconut source)

            if _coconut_case_match_check_1 is False:  #179 (line in Coconut source)
                if TYPE_CHECKING:  #179 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #179 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, _AltK) or _coconut.isinstance(_coconut_case_match_to_1, _InterleaveK) or _coconut.isinstance(_coconut_case_match_to_1, _SplitK):  #179 (line in Coconut source)
                        _coconut.match_already_handled()  #179 (line in Coconut source)
                    else:  #179 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_1)  #179 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_1)  #179 (line in Coconut source)

            try:  #186 (line in Coconut source)
                _coconut_tre_check_0 = _answer is _coconut_recursive_func_1  #186 (line in Coconut source)
            except _coconut.NameError:  #186 (line in Coconut source)
                _coconut_tre_check_0 = False  #186 (line in Coconut source)
            if _coconut_tre_check_0:  #186 (line in Coconut source)
                (x, rest, stack,) = (x, rest, above,)  #186 (line in Coconut source)
                continue  #186 (line in Coconut source)
            else:  #186 (line in Coconut source)
                return _coconut_tail_call_of(_answer)(x, rest, above)  #186 (line in Coconut source)

        _coconut_case_match_to_2 = frame  #187 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #188 (line in Coconut source)
        _coconut_match_set_name_alt_right = _coconut_sentinel  #188 (line in Coconut source)
        if TYPE_CHECKING:  #188 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #188 (line in Coconut source)
            alt_right = _coconut_sentinel  #188 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _AltK):  #188 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_data_fields(_coconut_case_match_to_2, _AltK, '_AltK', 1)  #188 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #188 (line in Coconut source)
                _coconut_match_set_name_alt_right = _coconut_match_temp_14[0]  #188 (line in Coconut source)
                _coconut_case_match_check_2 = True  #188 (line in Coconut source)
        if _coconut_case_match_check_2:  #188 (line in Coconut source)
            if _coconut_match_set_name_alt_right is not _coconut_sentinel:  #188 (line in Coconut source)
                alt_right = _coconut_match_set_name_alt_right  #188 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #188 (line in Coconut source)
            try:  #189 (line in Coconut source)
                _coconut_tre_check_0 = _answer is _coconut_recursive_func_1  #189 (line in Coconut source)
            except _coconut.NameError:  #189 (line in Coconut source)
                _coconut_tre_check_0 = False  #189 (line in Coconut source)
            if _coconut_tre_check_0:  #189 (line in Coconut source)
                (x, rest, stack,) = (x, _alt(rest, alt_right), above,)  #189 (line in Coconut source)
                continue  #189 (line in Coconut source)
            else:  #189 (line in Coconut source)
                return _coconut_tail_call_of(_answer)(x, _alt(rest, alt_right), above)  #189 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #190 (line in Coconut source)
            _coconut_match_set_name_other = _coconut_sentinel  #190 (line in Coconut source)
            if TYPE_CHECKING:  #190 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #190 (line in Coconut source)
                other = _coconut_sentinel  #190 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _InterleaveK):  #190 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_case_match_to_2, _InterleaveK, '_InterleaveK', 1)  #190 (line in Coconut source)
                if _coconut_match_temp_15 is not None:  #190 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_match_temp_15[0]  #190 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #190 (line in Coconut source)
            if _coconut_case_match_check_2:  #190 (line in Coconut source)
                if _coconut_match_set_name_other is not _coconut_sentinel:  #190 (line in Coconut source)
                    other = _coconut_match_set_name_other  #190 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #190 (line in Coconut source)
                try:  #192 (line in Coconut source)
                    _coconut_tre_check_0 = _answer is _coconut_recursive_func_1  #192 (line in Coconut source)
                except _coconut.NameError:  #192 (line in Coconut source)
                    _coconut_tre_check_0 = False  #192 (line in Coconut source)
                if _coconut_tre_check_0:  #192 (line in Coconut source)
                    (x, rest, stack,) = (x, _interleave(other, rest), above,)  #192 (line in Coconut source)
                    continue  #192 (line in Coconut source)
                else:  #192 (line in Coconut source)
                    return _coconut_tail_call_of(_answer)(x, _interleave(other, rest), above)  #192 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #193 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #193 (line in Coconut source)
            if TYPE_CHECKING:  #193 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #193 (line in Coconut source)
                func = _coconut_sentinel  #193 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _BindK):  #193 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_data_fields(_coconut_case_match_to_2, _BindK, '_BindK', 1)  #193 (line in Coconut source)
                if _coconut_match_temp_16 is not None:  #193 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_16[0]  #193 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #193 (line in Coconut source)
            if _coconut_case_match_check_2:  #193 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #193 (line in Coconut source)
                    func = _coconut_match_set_name_func  #193 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #193 (line in Coconut source)
                return _coconut_tail_call_of(_pull)(_alt(asLogic(func(x)), _Bind(rest, func)), above)  #195 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #196 (line in Coconut source)
            _coconut_match_set_name_fair_func = _coconut_sentinel  #196 (line in Coconut source)
            if TYPE_CHECKING:  #196 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #196 (line in Coconut source)
                fair_func = _coconut_sentinel  #196 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _FairBindK):  #196 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_case_match_to_2, _FairBindK, '_FairBindK', 1)  #196 (line in Coconut source)
                if _coconut_match_temp_17 is not None:  #196 (line in Coconut source)
                    _coconut_match_set_name_fair_func = _coconut_match_temp_17[0]  #196 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #196 (line in Coconut source)
            if _coconut_case_match_check_2:  #196 (line in Coconut source)
                if _coconut_match_set_name_fair_func is not _coconut_sentinel:  #196 (line in Coconut source)
                    fair_func = _coconut_match_set_name_fair_func  #196 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #196 (line in Coconut source)
                return _coconut_tail_call_of(_pull)(_interleave(asLogic(fair_func(x)), _FairBind(rest, fair_func)), above)  #198 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #199 (line in Coconut source)
            if TYPE_CHECKING:  #199 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #199 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _SplitK):  #199 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_data_fields(_coconut_case_match_to_2, _SplitK, '_SplitK', 0)  #199 (line in Coconut source)
                if _coconut_match_temp_18 is not None:  #199 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #199 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #199 (line in Coconut source)
                try:  #200 (line in Coconut source)
                    _coconut_tre_check_0 = _answer is _coconut_recursive_func_1  #200 (line in Coconut source)
                except _coconut.NameError:  #200 (line in Coconut source)
                    _coconut_tre_check_0 = False  #200 (line in Coconut source)
                if _coconut_tre_check_0:  #200 (line in Coconut source)
                    (x, rest, stack,) = (Just((x, rest)), _Empty(), above,)  #200 (line in Coconut source)
                    continue  #200 (line in Coconut source)
                else:  #200 (line in Coconut source)
                    return _coconut_tail_call_of(_answer)(Just((x, rest)), _Empty(), above)  #200 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #187 (line in Coconut source)
            if TYPE_CHECKING:  #187 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #187 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _AltK) or _coconut.isinstance(_coconut_case_match_to_2, _InterleaveK) or _coconut.isinstance(_coconut_case_match_to_2, _BindK) or _coconut.isinstance(_coconut_case_match_to_2, _FairBindK) or _coconut.isinstance(_coconut_case_match_to_2, _SplitK):  #187 (line in Coconut source)
                    _coconut.match_already_handled()  #187 (line in Coconut source)
                else:  #187 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #187 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #187 (line in Coconut source)

        raise TypeError("not a Logic frame: {_coconut_format_0!r}".format(_coconut_format_0=(frame)))  #201 (line in Coconut source)
        return None  #172 (line in Coconut source)


_coconut_recursive_func_1 = _answer  #172 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer)  #172 (line in Coconut source)


def _alt(left: Logic, right: Logic) -> Logic:  #204 (line in Coconut source)
    return (right if (isinstance)(left, _Empty) else left if (isinstance)(right, _Empty) else _Alt(left, right))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alt)  #204 (line in Coconut source)


def _interleave(left: Logic, right: Logic) -> Logic:  #211 (line in Coconut source)
    return (right if (isinstance)(left, _Empty) else left if (isinstance)(right, _Empty) else _Interleave(left, right))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interleave)  #211 (line in Coconut source)


def _split(m: T.Any) -> (_coconut.typing.Tuple[T.Any, Logic]):  #218 (line in Coconut source)
    """_pull, for a Logic with no lifted actions."""  #219 (line in Coconut source)
    x, rest = _pull(asLogic(m), ())  #220 (line in Coconut source)
    if (isinstance)(x, _Lifted):  #221 (line in Coconut source)
        raise TypeError("a Logic with lifted actions must be run with observeT, observeManyT, or observeAllT")  #222 (line in Coconut source)
    return (x, rest)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split)  #218 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #226 (line in Coconut source)

@_coconut_tco  #226 (line in Coconut source)
def results(m: Logic[_coconut_typevar_A_3]) -> T.Iterator[_coconut_typevar_A_3]:  #226 (line in Coconut source)
    """
    results :: Logic a -> [a]
    -- a lazy iterator over the results (also what toList and the other
    --  Foldable functions use)
    """  #231 (line in Coconut source)
    return _coconut_tail_call_of(T.cast)(T.Iterator[_coconut_typevar_A_3], ((map)(_coconut.operator.itemgetter((0)), (takewhile)(((lambda _: _[0] is not _end) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _[0] is not _end)), _coconut_iter_getitem(iterate((lambda state: _split(state[1])), (None, asLogic(m))), _coconut.slice(1, None))))))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(results)  #226 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #242 (line in Coconut source)

def delay(thunk: _coconut.typing.Callable[[], Logic[_coconut_typevar_A_4]]) -> Logic[_coconut_typevar_A_4]:  #242 (line in Coconut source)
    """
    delay :: (() -> Logic a) -> Logic a
    -- the computation thunk() returns, computed only once its results are
    --  needed (Python is strict, so a recursive search like
    --  nats(n) = pure(n) <|> delay(() => nats(n + 1)) needs it to not
    --  unfold forever)
    """  #249 (line in Coconut source)
    return _Delay(thunk)  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delay)  #242 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #253 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #253 (line in Coconut source)

@_coconut_tco  #253 (line in Coconut source)
def interleave(m1: Logic[_coconut_typevar_A_5], m2: Logic[_coconut_typevar_B_2]) -> Logic[_coconut.typing.Union[_coconut_typevar_A_5, _coconut_typevar_B_2]]:  #253 (line in Coconut source)
    """
    interleave :: MonadLogic m => m a -> m a -> m a
    -- fair disjunction: alternates between the results of m1 and m2
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(_interleave)(asLogic(m1), asLogic(m2))  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interleave)  #253 (line in Coconut source)


def fairBind(m: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Logic:  #261 (line in Coconut source)
    """
    (>>-) :: MonadLogic m => m a -> (a -> m b) -> m b
    -- fair conjunction: like bind, but interleaves the results of func
    --  over m's results instead of exhausting func's first results first,
    --  so an infinite func(x) can't hide the others
    """  #267 (line in Coconut source)
    return _FairBind(asLogic(m), func)  #268 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(fairBind)  #261 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def _coconut_op_U3e_U3e_U2d(m, func) -> Logic:  #274 (line in Coconut source)
    """
    (>>-) :: MonadLogic m => m a -> (a -> m b) -> m b
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(fairBind)(m, func)  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U3e_U2d)  #274 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #281 (line in Coconut source)

def msplit(m: Logic[_coconut_typevar_A_6]) -> Logic[Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_6, Logic[_coconut_typevar_A_6]])]]:  #281 (line in Coconut source)
    """
    msplit :: MonadLogic m => m a -> m (Maybe (a, m a))
    -- one result: Just((m's first result, a computation of the rest)),
    --  or Nothing if m has no results
    """  #286 (line in Coconut source)
    return _Split(asLogic(m))  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(msplit)  #281 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #290 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #290 (line in Coconut source)

@_coconut_tco  #290 (line in Coconut source)
def ifte(cond: Logic[_coconut_typevar_A_7], then: _coconut.typing.Callable[[_coconut_typevar_A_7], Logic[_coconut_typevar_B_3]], else_: Logic[_coconut_typevar_B_3]) -> Logic[_coconut_typevar_B_3]:  #290 (line in Coconut source)
    """
    ifte :: MonadLogic m => m a -> (a -> m b) -> m b -> m b
    -- logical conditional (soft cut): cond >>= then if cond has any
    --  results, otherwise else_
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of((bind))(msplit(cond), (lambda split: _Bind(reflect(split), then) if split else asLogic(else_)))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifte)  #290 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #299 (line in Coconut source)

@_coconut_tco  #299 (line in Coconut source)
def once(m: Logic[_coconut_typevar_A_8]) -> Logic[_coconut_typevar_A_8]:  #299 (line in Coconut source)
    """
    once :: MonadLogic m => m a -> m a
    -- only m's first result (pruning the rest of the search)
    """  #303 (line in Coconut source)
    return _coconut_tail_call_of((bind))(msplit(m), (lambda split: _Pure(split.x[0]) if split else _Empty()))  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(once)  #299 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def lnot(m: Logic[T.Any]) -> Logic[Unit]:  #307 (line in Coconut source)
    """
    lnot :: MonadLogic m => m a -> m ()
    -- logical negation: () if m has no results, otherwise no results
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of((bind))(msplit(m), (lambda split: _Empty() if split else _Pure(())))  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lnot)  #307 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def reflect(result: T.Any) -> Logic:  #315 (line in Coconut source)
    """
    reflect :: MonadLogic m => Maybe (a, m a) -> m a
    -- undoes msplit: msplit(m) >>= reflect has the same results as m
    """  #319 (line in Coconut source)
    _coconut_case_match_to_3 = result  #320 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #321 (line in Coconut source)
    _coconut_match_temp_19 = False  #321 (line in Coconut source)
    _coconut_match_set_name_x = _coconut_sentinel  #321 (line in Coconut source)
    _coconut_match_set_name_rest = _coconut_sentinel  #321 (line in Coconut source)
    if TYPE_CHECKING:  #321 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #321 (line in Coconut source)
        x = _coconut_sentinel  #321 (line in Coconut source)
        rest = _coconut_sentinel  #321 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Just):  #321 (line in Coconut source)
        _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  #321 (line in Coconut source)
        if _coconut_match_temp_20 is not None:  #321 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_match_temp_20[0]  #321 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_21, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 2):  #321 (line in Coconut source)
                _coconut_match_temp_19 = _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)  #321 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_21[0]  #321 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_21[1]  #321 (line in Coconut source)
                _coconut_case_match_check_3 = True  #321 (line in Coconut source)
    if _coconut_case_match_check_3:  #321 (line in Coconut source)
        if _coconut_match_set_name_x is not _coconut_sentinel:  #321 (line in Coconut source)
            x = _coconut_match_set_name_x  #321 (line in Coconut source)
        if _coconut_match_set_name_rest is not _coconut_sentinel:  #321 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #321 (line in Coconut source)
    if _coconut_case_match_check_3 and (_coconut_match_temp_19):  #321 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((x, rest)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #321 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #321 (line in Coconut source)
        return _coconut_tail_call_of(_alt)(_Pure(x), asLogic(rest))  #322 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #320 (line in Coconut source)
        if TYPE_CHECKING:  #320 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #320 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, Just):  #320 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(Just)(_coconut_case_match_to_3)[0]  #320 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #320 (line in Coconut source)
                    _coconut.match_already_handled()  #320 (line in Coconut source)
                else:  #320 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #320 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #320 (line in Coconut source)
            else:  #320 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #320 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #320 (line in Coconut source)

    return _Empty()  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reflect)  #315 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #326 (line in Coconut source)

@_coconut_tco  #326 (line in Coconut source)
def observe(m: Logic[_coconut_typevar_A_9]) -> _coconut_typevar_A_9:  #326 (line in Coconut source)
    """
    observe :: Logic a -> a
    -- the first result (an error if there are none)
    """  #330 (line in Coconut source)
    return _coconut_tail_call_of(((lambda x: error("No answer.") if x is _end else x)))(_split(m)[0])  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observe)  #326 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #334 (line in Coconut source)

def observeMany(n: int, m: Logic[_coconut_typevar_A_10]) -> T.List[_coconut_typevar_A_10]:  #334 (line in Coconut source)
    """
    observeMany :: Int -> Logic a -> [a]
    -- the first n results (fewer if there aren't that many)
    """  #338 (line in Coconut source)
    return (list)(_coconut_iter_getitem(results(m), _coconut.slice(None, n)))  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observeMany)  #334 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #342 (line in Coconut source)

def observeAll(m: Logic[_coconut_typevar_A_11]) -> T.List[_coconut_typevar_A_11]:  #342 (line in Coconut source)
    """
    observeAll :: Logic a -> [a]
    -- all of the results (so m must have finitely many)
    """  #346 (line in Coconut source)
    return (list)(results(m))  #347 (line in Coconut source)


# LogicT:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(observeAll)  #342 (line in Coconut source)


LogicT = Logic  #352 (line in Coconut source)


@_coconut_tco  #355 (line in Coconut source)
def _pull_t(pulled: (_coconut.typing.Tuple[T.Any, Logic]), found: _coconut.typing.Callable[[T.Any, Logic], T.Any]) -> T.Any:  #355 (line in Coconut source)
    """found(the next result (or _end), the rest), after running the lifted actions before it."""  #356 (line in Coconut source)
    x, rest = pulled  #357 (line in Coconut source)
    _coconut_match_to_0 = x  #358 (line in Coconut source)
    _coconut_match_check_0 = False  #358 (line in Coconut source)
    _coconut_match_set_name_action = _coconut_sentinel  #358 (line in Coconut source)
    _coconut_match_set_name_stack = _coconut_sentinel  #358 (line in Coconut source)
    if TYPE_CHECKING:  #358 (line in Coconut source)
        action = _coconut_sentinel  #358 (line in Coconut source)
        stack = _coconut_sentinel  #358 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, _Lifted):  #358 (line in Coconut source)
        _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_match_to_0, _Lifted, '_Lifted', 2)  #358 (line in Coconut source)
        if _coconut_match_temp_22 is not None:  #358 (line in Coconut source)
            _coconut_match_set_name_action = _coconut_match_temp_22[0]  #358 (line in Coconut source)
            _coconut_match_set_name_stack = _coconut_match_temp_22[1]  #358 (line in Coconut source)
            _coconut_match_check_0 = True  #358 (line in Coconut source)
    if _coconut_match_check_0:  #358 (line in Coconut source)
        if _coconut_match_set_name_action is not _coconut_sentinel:  #358 (line in Coconut source)
            action = _coconut_match_set_name_action  #358 (line in Coconut source)
        if _coconut_match_set_name_stack is not _coconut_sentinel:  #358 (line in Coconut source)
            stack = _coconut_match_set_name_stack  #358 (line in Coconut source)
    if _coconut_match_check_0:  #358 (line in Coconut source)
        return _coconut_tail_call_of((bind))(action, (lambda y: _pull_t(_answer(y, _Empty(), stack), found)))  #359 (line in Coconut source)
    return _coconut_tail_call_of(found)(x, rest)  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pull_t)  #355 (line in Coconut source)


@_coconut_tco  #363 (line in Coconut source)
def observeT(m: Logic[T.Any]) -> T.Any:  #363 (line in Coconut source)
    """
    observeT :: MonadFail m => LogicT m a -> m a
    -- the first result, running only the lifted actions that come before it
    """  #367 (line in Coconut source)
    return _coconut_tail_call_of(_pull_t)(_pull(asLogic(m), ()), lambda x, _: fail("No answer.") if x is _end else pure(x))  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observeT)  #363 (line in Coconut source)


if TYPE_CHECKING:  #371 (line in Coconut source)
    @_coconut_tco  #371 (line in Coconut source)
    def _observe_t(n: _coconut.typing.Optional[int], m: Logic[T.Any], seen: T.Any) -> T.Any:  #371 (line in Coconut source)
        """The results (at most n, if it isn't None), most recent first, as a cons list on seen."""  #371 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #371 (line in Coconut source)
else:  #371 (line in Coconut source)
    @_coconut_tco  #371 (line in Coconut source)
    @_coconut_match_params('0 n, m, seen', {"n": '_coconut.typing.Optional[int]', "m": 'Logic[T.Any]', "seen": 'T.Any', "return": 'T.Any'})  #372 (line in Coconut source)
    def _observe_t(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #371 (line in Coconut source)
        """The results (at most n, if it isn't None), most recent first, as a cons list on seen."""  #371 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #371 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #371 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #371 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #371 (line in Coconut source)
        if TYPE_CHECKING:  #371 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #371 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #371 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #371 (line in Coconut source)
        if not _coconut_match_check_1:  #374 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #374 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #374 (line in Coconut source)
            _coconut_match_set_name_seen = _coconut_sentinel  #374 (line in Coconut source)
            if TYPE_CHECKING:  #374 (line in Coconut source)
                n = _coconut_sentinel  #374 (line in Coconut source)
                seen = _coconut_sentinel  #374 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("n" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("seen" in _coconut_match_kwargs)):  #374 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #374 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("seen")  #374 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_match_temp_23  #374 (line in Coconut source)
                if not _coconut_match_kwargs:  #374 (line in Coconut source)
                    _coconut_match_check_1 = True  #374 (line in Coconut source)
            if _coconut_match_check_1:  #374 (line in Coconut source)
                if _coconut_match_set_name_n is not _coconut_sentinel:  #374 (line in Coconut source)
                    n = _coconut_match_set_name_n  #374 (line in Coconut source)
                if _coconut_match_set_name_seen is not _coconut_sentinel:  #374 (line in Coconut source)
                    seen = _coconut_match_set_name_seen  #374 (line in Coconut source)
            if _coconut_match_check_1 and not (n is not None and n <= 0):  #374 (line in Coconut source)
                _coconut_match_check_1 = False  #374 (line in Coconut source)

            if _coconut_match_check_1:  #374 (line in Coconut source)

                    if TYPE_CHECKING:  #374 (line in Coconut source)
                        assert n is not None and n <= 0  #374 (line in Coconut source)
                    return _coconut_tail_call_of(pure)(seen)  #374 (line in Coconut source)

        if not _coconut_match_check_1:  #375 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #375 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #375 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #375 (line in Coconut source)
            _coconut_match_set_name_seen = _coconut_sentinel  #375 (line in Coconut source)
            if TYPE_CHECKING:  #375 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #375 (line in Coconut source)
                n = _coconut_sentinel  #375 (line in Coconut source)
                m = _coconut_sentinel  #375 (line in Coconut source)
                seen = _coconut_sentinel  #375 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("seen" in _coconut_match_kwargs)):  #375 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #375 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #375 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("seen")  #375 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_24  #375 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_25  #375 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_match_temp_26  #375 (line in Coconut source)
                if not _coconut_match_kwargs:  #375 (line in Coconut source)
                    _coconut_match_check_1 = True  #375 (line in Coconut source)
            if _coconut_match_check_1:  #375 (line in Coconut source)
                if _coconut_match_set_name_n is not _coconut_sentinel:  #375 (line in Coconut source)
                    n = _coconut_match_set_name_n  #375 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #375 (line in Coconut source)
                    m = _coconut_match_set_name_m  #375 (line in Coconut source)
                if _coconut_match_set_name_seen is not _coconut_sentinel:  #375 (line in Coconut source)
                    seen = _coconut_match_set_name_seen  #375 (line in Coconut source)

            if _coconut_match_check_1:  #375 (line in Coconut source)

                    return _coconut_tail_call_of(_observe_pulled)(n, _pull(m, ()), seen)  #375 (line in Coconut source)



        if _coconut_match_check_1 is False:  #371 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _observe_t:', _coconut_match_args)  #371 (line in Coconut source)




if TYPE_CHECKING:  #378 (line in Coconut source)
    @_coconut_tco  #378 (line in Coconut source)
    def _observe_pulled(n: _coconut.typing.Optional[int], pulled: (_coconut.typing.Tuple[T.Any, Logic]), seen: T.Any) -> T.Any:  #378 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #378 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(n: _coconut.typing.Optional[int], pulled: (_coconut.typing.Tuple[T.Any, Logic]), seen: T.Any) -> None:  #378 (line in Coconut source)
        if _coconut.isinstance(pulled, _coconut.tuple) and _coconut.len(pulled) == 2:  #378 (line in Coconut source)
            pass  #378 (line in Coconut source)
        else:  #378 (line in Coconut source)
            _coconut.match_must_be_total(_coconut.tuple_leftover(pulled, pulled if not _coconut.isinstance(pulled, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #378 (line in Coconut source)

else:  #378 (line in Coconut source)
    @_coconut_tco  #378 (line in Coconut source)
    @_coconut_match_params('2 n, pulled, seen', {"n": '_coconut.typing.Optional[int]', "pulled": '(_coconut.typing.Tuple[T.Any, Logic])', "seen": 'T.Any', "return": 'T.Any'})  #379 (line in Coconut source)
    def _observe_pulled(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #378 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #378 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #378 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #378 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #378 (line in Coconut source)
        if TYPE_CHECKING:  #378 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #378 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #378 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #378 (line in Coconut source)
        if not _coconut_match_check_2:  #380 (line in Coconut source)
            if not TYPE_CHECKING:  #380 (line in Coconut source)
                _coconut_case_fact_0 = (2 <= _coconut_match_args_len <= 3)  #380 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and ((_coconut.isinstance(_coconut_match_args[1], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[1]) == 2):  #380 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #380 (line in Coconut source)
                _coconut_match_temp_27 = False  #380 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #380 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_sentinel  #380 (line in Coconut source)
                _coconut_match_set_name_stack = _coconut_sentinel  #380 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_sentinel  #380 (line in Coconut source)
                if TYPE_CHECKING:  #380 (line in Coconut source)
                    n = _coconut_sentinel  #380 (line in Coconut source)
                    action = _coconut_sentinel  #380 (line in Coconut source)
                    stack = _coconut_sentinel  #380 (line in Coconut source)
                    seen = _coconut_sentinel  #380 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("n" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("seen" in _coconut_match_kwargs)):  #380 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_args[0]  #380 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[1]  #380 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("seen")  #380 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_28, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_28) == 2):  #380 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)  #380 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_temp_28[0]  #380 (line in Coconut source)
                        _coconut_match_set_name_seen = _coconut_match_temp_29  #380 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_30, _Lifted):  #380 (line in Coconut source)
                            _coconut_match_temp_31 = _coconut_match_data_fields(_coconut_match_temp_30, _Lifted, '_Lifted', 2)  #380 (line in Coconut source)
                            if _coconut_match_temp_31 is not None:  #380 (line in Coconut source)
                                _coconut_match_set_name_action = _coconut_match_temp_31[0]  #380 (line in Coconut source)
                                _coconut_match_set_name_stack = _coconut_match_temp_31[1]  #380 (line in Coconut source)
                                if not _coconut_match_kwargs:  #380 (line in Coconut source)
                                    _coconut_match_check_2 = True  #380 (line in Coconut source)
                if _coconut_match_check_2:  #380 (line in Coconut source)
                    if _coconut_match_set_name_n is not _coconut_sentinel:  #380 (line in Coconut source)
                        n = _coconut_match_set_name_n  #380 (line in Coconut source)
                    if _coconut_match_set_name_action is not _coconut_sentinel:  #380 (line in Coconut source)
                        action = _coconut_match_set_name_action  #380 (line in Coconut source)
                    if _coconut_match_set_name_stack is not _coconut_sentinel:  #380 (line in Coconut source)
                        stack = _coconut_match_set_name_stack  #380 (line in Coconut source)
                    if _coconut_match_set_name_seen is not _coconut_sentinel:  #380 (line in Coconut source)
                        seen = _coconut_match_set_name_seen  #380 (line in Coconut source)
                if _coconut_match_check_2 and (_coconut_match_temp_27):  #380 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _observe_pulled:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #380 (line in Coconut source)

            if _coconut_match_check_2:  #380 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(action, (lambda y: _observe_pulled(n, _answer(y, _Empty(), stack), seen)))  #380 (line in Coconut source)

        if not _coconut_match_check_2:  #383 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and ((_coconut.isinstance(_coconut_match_args[1], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[1]) == 2):  #383 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #383 (line in Coconut source)
                _coconut_match_temp_32 = False  #383 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #383 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_sentinel  #383 (line in Coconut source)
                if TYPE_CHECKING:  #383 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #383 (line in Coconut source)
                    x = _coconut_sentinel  #383 (line in Coconut source)
                    seen = _coconut_sentinel  #383 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("seen" in _coconut_match_kwargs)):  #383 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[1]  #383 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("seen")  #383 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_33, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_33) == 2):  #383 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)  #383 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_33[0]  #383 (line in Coconut source)
                        _coconut_match_set_name_seen = _coconut_match_temp_34  #383 (line in Coconut source)
                        if not _coconut_match_kwargs:  #383 (line in Coconut source)
                            _coconut_match_check_2 = True  #383 (line in Coconut source)
                if _coconut_match_check_2:  #383 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #383 (line in Coconut source)
                        x = _coconut_match_set_name_x  #383 (line in Coconut source)
                    if _coconut_match_set_name_seen is not _coconut_sentinel:  #383 (line in Coconut source)
                        seen = _coconut_match_set_name_seen  #383 (line in Coconut source)
                if _coconut_match_check_2 and not (x is _end):  #383 (line in Coconut source)
                    _coconut_match_check_2 = False  #383 (line in Coconut source)
                if _coconut_match_check_2 and (_coconut_match_temp_32):  #383 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _observe_pulled:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #383 (line in Coconut source)

            if _coconut_match_check_2:  #383 (line in Coconut source)

                    if TYPE_CHECKING:  #383 (line in Coconut source)
                        assert x is _end  #383 (line in Coconut source)
                    return _coconut_tail_call_of(pure)(seen)  #383 (line in Coconut source)

        if not _coconut_match_check_2:  #384 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and ((_coconut.isinstance(_coconut_match_args[1], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[1]) == 2):  #384 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #384 (line in Coconut source)
                _coconut_match_temp_35 = False  #384 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #384 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #384 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #384 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_sentinel  #384 (line in Coconut source)
                if TYPE_CHECKING:  #384 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #384 (line in Coconut source)
                    n = _coconut_sentinel  #384 (line in Coconut source)
                    x = _coconut_sentinel  #384 (line in Coconut source)
                    rest = _coconut_sentinel  #384 (line in Coconut source)
                    seen = _coconut_sentinel  #384 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("n" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("seen" in _coconut_match_kwargs)):  #384 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_args[0]  #384 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[1]  #384 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("seen")  #384 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_36, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_36, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_36) == 2):  #384 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut.isinstance(_coconut_match_temp_36, _coconut.str_like_types)  #384 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_36[0]  #384 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_36[1]  #384 (line in Coconut source)
                        _coconut_match_set_name_seen = _coconut_match_temp_37  #384 (line in Coconut source)
                        if not _coconut_match_kwargs:  #384 (line in Coconut source)
                            _coconut_match_check_2 = True  #384 (line in Coconut source)
                if _coconut_match_check_2:  #384 (line in Coconut source)
                    if _coconut_match_set_name_n is not _coconut_sentinel:  #384 (line in Coconut source)
                        n = _coconut_match_set_name_n  #384 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #384 (line in Coconut source)
                        x = _coconut_match_set_name_x  #384 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #384 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #384 (line in Coconut source)
                    if _coconut_match_set_name_seen is not _coconut_sentinel:  #384 (line in Coconut source)
                        seen = _coconut_match_set_name_seen  #384 (line in Coconut source)
                if _coconut_match_check_2 and (_coconut_match_temp_35):  #384 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _observe_pulled:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #384 (line in Coconut source)

            if _coconut_match_check_2:  #384 (line in Coconut source)

                    return _coconut_tail_call_of(_observe_t)(n - 1 if n is not None else None, rest, (x, seen))  #384 (line in Coconut source)



        if _coconut_match_check_2 is False:  #378 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _observe_pulled:', _coconut_match_args)  #378 (line in Coconut source)




def _from_seen(seen: T.Any) -> T.List[T.Any]:  #387 (line in Coconut source)
    return (((list)(unfold((lambda s: s or None), seen)))[_coconut.slice(None, None, -1)])  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_seen)  #387 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def observeManyT(n: int, m: Logic[T.Any]) -> T.Any:  #394 (line in Coconut source)
    """
    observeManyT :: Monad m => Int -> LogicT m a -> m [a]
    -- the first n results
    """  #398 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_from_seen, _observe_t(n, asLogic(m), ()))  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observeManyT)  #394 (line in Coconut source)


@_coconut_tco  #402 (line in Coconut source)
def observeAllT(m: Logic[T.Any]) -> T.Any:  #402 (line in Coconut source)
    """
    observeAllT :: Applicative m => LogicT m a -> m [a]
    """  #405 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_from_seen, _observe_t(None, asLogic(m), ()))  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observeAllT)  #402 (line in Coconut source)


@_coconut_tco  #409 (line in Coconut source)
def runLogicT(m: Logic[T.Any], func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], end: T.Any) -> T.Any:  #409 (line in Coconut source)
    """
    runLogicT :: LogicT m a -> (a -> m r -> m r) -> m r -> m r
    -- folds the results from the right, in the monad m
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of(_pull_t)(_pull(asLogic(m), ()), lambda x, rest: end if x is _end else func(x, (bind)(pure(()), (lambda _: runLogicT(rest, func, end)))))  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runLogicT)  #409 (line in Coconut source)


def runLogic(m: Logic[T.Any], func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], end: T.Any) -> T.Any:  #420 (line in Coconut source)
    """
    runLogic :: Logic a -> (a -> r -> r) -> r -> r
    -- folds the results from the right
    """  #424 (line in Coconut source)
    return reduce(lambda acc, x: func(x, acc), reversed(observeAll(m)), end)  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runLogic)  #420 (line in Coconut source)


def hoistLogicT(nat: _coconut.typing.Callable[[T.Any], T.Any], m: Logic[T.Any]) -> Logic[T.Any]:  #428 (line in Coconut source)
    """
    hoistLogicT :: (Monad m, Monad n) => (forall x. m x -> n x) -> LogicT m a -> LogicT n a
    -- changes the monad of the lifted actions
    """  #432 (line in Coconut source)
    return _Delay(lambda: _hoist(nat, _pull(asLogic(m), ())))  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistLogicT)  #428 (line in Coconut source)


if TYPE_CHECKING:  #436 (line in Coconut source)
    def _hoist(nat: _coconut.typing.Callable[[T.Any], T.Any], pulled: (_coconut.typing.Tuple[T.Any, Logic])) -> Logic[T.Any]:  #436 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #436 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(nat: _coconut.typing.Callable[[T.Any], T.Any], pulled: (_coconut.typing.Tuple[T.Any, Logic])) -> None:  #436 (line in Coconut source)
        if _coconut.isinstance(pulled, _coconut.tuple) and _coconut.len(pulled) == 2:  #436 (line in Coconut source)
            pass  #436 (line in Coconut source)
        else:  #436 (line in Coconut source)
            _coconut.match_must_be_total(_coconut.tuple_leftover(pulled, pulled if not _coconut.isinstance(pulled, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #436 (line in Coconut source)

else:  #436 (line in Coconut source)
    @_coconut_match_params('2 nat, pulled', {"nat": '_coconut.typing.Callable[[T.Any], T.Any]', "pulled": '(_coconut.typing.Tuple[T.Any, Logic])', "return": 'Logic[T.Any]'})  #436 (line in Coconut source)
    def _hoist(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #436 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #436 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #436 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #436 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #436 (line in Coconut source)
        if TYPE_CHECKING:  #436 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #436 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #436 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #436 (line in Coconut source)
        if not _coconut_match_check_3:  #438 (line in Coconut source)
            if not TYPE_CHECKING:  #438 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut_match_args_len == 2)  #438 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 and ((_coconut.isinstance(_coconut_match_args[1], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[1]) == 2):  #438 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #438 (line in Coconut source)
                _coconut_match_temp_38 = False  #438 (line in Coconut source)
                _coconut_match_set_name_nat = _coconut_sentinel  #438 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_sentinel  #438 (line in Coconut source)
                _coconut_match_set_name_stack = _coconut_sentinel  #438 (line in Coconut source)
                if TYPE_CHECKING:  #438 (line in Coconut source)
                    nat = _coconut_sentinel  #438 (line in Coconut source)
                    action = _coconut_sentinel  #438 (line in Coconut source)
                    stack = _coconut_sentinel  #438 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("nat" not in _coconut_match_kwargs):  #438 (line in Coconut source)
                    _coconut_match_set_name_nat = _coconut_match_args[0]  #438 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[1]  #438 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_39, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_39, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_39) == 2):  #438 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut.isinstance(_coconut_match_temp_39, _coconut.str_like_types)  #438 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_temp_39[0]  #438 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_40, _Lifted):  #438 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut_match_data_fields(_coconut_match_temp_40, _Lifted, '_Lifted', 2)  #438 (line in Coconut source)
                            if _coconut_match_temp_41 is not None:  #438 (line in Coconut source)
                                _coconut_match_set_name_action = _coconut_match_temp_41[0]  #438 (line in Coconut source)
                                _coconut_match_set_name_stack = _coconut_match_temp_41[1]  #438 (line in Coconut source)
                                if not _coconut_match_kwargs:  #438 (line in Coconut source)
                                    _coconut_match_check_3 = True  #438 (line in Coconut source)
                if _coconut_match_check_3:  #438 (line in Coconut source)
                    if _coconut_match_set_name_nat is not _coconut_sentinel:  #438 (line in Coconut source)
                        nat = _coconut_match_set_name_nat  #438 (line in Coconut source)
                    if _coconut_match_set_name_action is not _coconut_sentinel:  #438 (line in Coconut source)
                        action = _coconut_match_set_name_action  #438 (line in Coconut source)
                    if _coconut_match_set_name_stack is not _coconut_sentinel:  #438 (line in Coconut source)
                        stack = _coconut_match_set_name_stack  #438 (line in Coconut source)
                if _coconut_match_check_3 and (_coconut_match_temp_38):  #438 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _hoist:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #438 (line in Coconut source)

            if _coconut_match_check_3:  #438 (line in Coconut source)

                    return _Bind(_Lift(nat(action)), lambda y: _hoist(nat, _answer(y, _Empty(), stack)))  #438 (line in Coconut source)

        if not _coconut_match_check_3:  #439 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 and ((_coconut.isinstance(_coconut_match_args[1], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[1]) == 2):  #439 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #439 (line in Coconut source)
                _coconut_match_temp_42 = False  #439 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #439 (line in Coconut source)
                if TYPE_CHECKING:  #439 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #439 (line in Coconut source)
                    x = _coconut_sentinel  #439 (line in Coconut source)
                if _coconut_match_args_len == 2:  #439 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[1]  #439 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_43, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_43, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_43) == 2):  #439 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut.isinstance(_coconut_match_temp_43, _coconut.str_like_types)  #439 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_43[0]  #439 (line in Coconut source)
                        if not _coconut_match_kwargs:  #439 (line in Coconut source)
                            _coconut_match_check_3 = True  #439 (line in Coconut source)
                if _coconut_match_check_3:  #439 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #439 (line in Coconut source)
                        x = _coconut_match_set_name_x  #439 (line in Coconut source)
                if _coconut_match_check_3 and not (x is _end):  #439 (line in Coconut source)
                    _coconut_match_check_3 = False  #439 (line in Coconut source)
                if _coconut_match_check_3 and (_coconut_match_temp_42):  #439 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _hoist:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #439 (line in Coconut source)

            if _coconut_match_check_3:  #439 (line in Coconut source)

                    if TYPE_CHECKING:  #439 (line in Coconut source)
                        assert x is _end  #439 (line in Coconut source)
                    return _Empty()  #439 (line in Coconut source)

        if not _coconut_match_check_3:  #440 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 and ((_coconut.isinstance(_coconut_match_args[1], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[1]) == 2):  #440 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #440 (line in Coconut source)
                _coconut_match_temp_44 = False  #440 (line in Coconut source)
                _coconut_match_set_name_nat = _coconut_sentinel  #440 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #440 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #440 (line in Coconut source)
                if TYPE_CHECKING:  #440 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #440 (line in Coconut source)
                    nat = _coconut_sentinel  #440 (line in Coconut source)
                    x = _coconut_sentinel  #440 (line in Coconut source)
                    rest = _coconut_sentinel  #440 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("nat" not in _coconut_match_kwargs):  #440 (line in Coconut source)
                    _coconut_match_set_name_nat = _coconut_match_args[0]  #440 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[1]  #440 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_45, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_45, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_45) == 2):  #440 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut.isinstance(_coconut_match_temp_45, _coconut.str_like_types)  #440 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_45[0]  #440 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_45[1]  #440 (line in Coconut source)
                        if not _coconut_match_kwargs:  #440 (line in Coconut source)
                            _coconut_match_check_3 = True  #440 (line in Coconut source)
                if _coconut_match_check_3:  #440 (line in Coconut source)
                    if _coconut_match_set_name_nat is not _coconut_sentinel:  #440 (line in Coconut source)
                        nat = _coconut_match_set_name_nat  #440 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #440 (line in Coconut source)
                        x = _coconut_match_set_name_x  #440 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #440 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #440 (line in Coconut source)
                if _coconut_match_check_3 and (_coconut_match_temp_44):  #440 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _hoist:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #440 (line in Coconut source)

            if _coconut_match_check_3:  #440 (line in Coconut source)

                    return _Alt(_Pure(x), hoistLogicT(nat, rest))  #440 (line in Coconut source)



        if _coconut_match_check_3 is False:  #436 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _hoist:', _coconut_match_args)  #436 (line in Coconut source)




__all__ = ["Logic", "asLogic", "choose", "delay", "interleave", "fairBind", "_coconut_op_U3e_U3e_U2d", "msplit", "ifte", "once", "lnot", "reflect", "results", "observe", "observeMany", "observeAll", "guard", "LogicT", "observeT", "observeManyT", "observeAllT", "runLogicT", "runLogic", "hoistLogicT"]  #443 (line in Coconut source)
