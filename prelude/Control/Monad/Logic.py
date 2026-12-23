#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x15ac24f5

# Compiled with Coconut version 3.4.0-post_dev35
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
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
from prelude.base.classes import alt  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.base.classes import asTypeOf  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.base.classes import bind  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.base.classes import empty  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.base.classes import fail  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.base.classes import liftIO  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.base.classes import pure  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.base.classes import guard  # NOQA (re-exported)  #36 (line in Coconut source)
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
if TYPE_CHECKING: _coconut_union_type_Logic: 'Logic[_coconut.typing.Any]'  #47 (line in Coconut source)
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
_coconut.class_named(_coconut_py_str('Logic'))(_coconut_union_Logic)  #47 (line in Coconut source)
if TYPE_CHECKING:  #55 (line in Coconut source)
    class _coconut_data_fields__Source(_coconut.typing.Tuple['_coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #55 (line in Coconut source)
        __match_args__ = ('make',)  #55 (line in Coconut source)
        def __new__(cls, make: '_coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]') -> '_Source[_coconut.typing.Any]':  #55 (line in Coconut source)
            raise _coconut.NotImplementedError()  #55 (line in Coconut source)
        @_coconut.property  #55 (line in Coconut source)
        def make(self) -> '_coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]':  #55 (line in Coconut source)
            raise _coconut.NotImplementedError()  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    class _coconut_data_fields__Source(_coconut.typing.NamedTuple("_Source", [("make", '_coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #55 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        make: _coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (make,) = _coconut.data_field_getters(1)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('make',))  #55 (line in Coconut source)
if TYPE_CHECKING:  #56 (line in Coconut source)
    class _coconut_data_fields__Iter(_coconut.typing.Tuple['T.Iterator[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #56 (line in Coconut source)
        __match_args__ = ('it',)  #56 (line in Coconut source)
        def __new__(cls, it: 'T.Iterator[T.Any]') -> '_Iter[_coconut.typing.Any]':  #56 (line in Coconut source)
            raise _coconut.NotImplementedError()  #56 (line in Coconut source)
        @_coconut.property  #56 (line in Coconut source)
        def it(self) -> 'T.Iterator[T.Any]':  #56 (line in Coconut source)
            raise _coconut.NotImplementedError()  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    class _coconut_data_fields__Iter(_coconut.typing.NamedTuple("_Iter", [("it", 'T.Iterator[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #56 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        it: T.Iterator[T.Any]  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (it,) = _coconut.data_field_getters(1)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('it',))  #56 (line in Coconut source)
if TYPE_CHECKING:  #57 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #57 (line in Coconut source)
        __match_args__ = ('x',)  #57 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Pure[_coconut.typing.Any]':  #57 (line in Coconut source)
            raise _coconut.NotImplementedError()  #57 (line in Coconut source)
        @_coconut.property  #57 (line in Coconut source)
        def x(self) -> 'T.Any':  #57 (line in Coconut source)
            raise _coconut.NotImplementedError()  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut.typing.NamedTuple("_Pure", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #57 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        x: T.Any  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)

if TYPE_CHECKING:  #59 (line in Coconut source)
    class _coconut_data_fields__Delay(_coconut.typing.Tuple['_coconut.typing.Callable[[], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #59 (line in Coconut source)
        __match_args__ = ('thunk',)  #59 (line in Coconut source)
        def __new__(cls, thunk: '_coconut.typing.Callable[[], T.Any]') -> '_Delay[_coconut.typing.Any]':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def thunk(self) -> '_coconut.typing.Callable[[], T.Any]':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    class _coconut_data_fields__Delay(_coconut.typing.NamedTuple("_Delay", [("thunk", '_coconut.typing.Callable[[], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #59 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        thunk: _coconut.typing.Callable[[], T.Any]  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (thunk,) = _coconut.data_field_getters(1)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('thunk',))  #59 (line in Coconut source)
if TYPE_CHECKING:  #60 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.typing.Tuple['Logic', 'Logic'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #60 (line in Coconut source)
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
    class _coconut_data_fields__Alt(_coconut.typing.NamedTuple("_Alt", [("left", 'Logic'), ("right", 'Logic')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #60 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        left: Logic  #60 (line in Coconut source)
        right: Logic  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #60 (line in Coconut source)
if TYPE_CHECKING:  #61 (line in Coconut source)
    class _coconut_data_fields__Interleave(_coconut.typing.Tuple['Logic', 'Logic'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #61 (line in Coconut source)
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
    class _coconut_data_fields__Interleave(_coconut.typing.NamedTuple("_Interleave", [("left", 'Logic'), ("right", 'Logic')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #61 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        left: Logic  #61 (line in Coconut source)
        right: Logic  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #61 (line in Coconut source)
if TYPE_CHECKING:  #62 (line in Coconut source)
    class _coconut_data_fields__Bind(_coconut.typing.Tuple['Logic', '_coconut.typing.Callable[[T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #62 (line in Coconut source)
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
    class _coconut_data_fields__Bind(_coconut.typing.NamedTuple("_Bind", [("m", 'Logic'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #62 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        m: Logic  #62 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m, func,) = _coconut.data_field_getters(2)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('m', 'func'))  #62 (line in Coconut source)
if TYPE_CHECKING:  #63 (line in Coconut source)
    class _coconut_data_fields__FairBind(_coconut.typing.Tuple['Logic', '_coconut.typing.Callable[[T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #63 (line in Coconut source)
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
    class _coconut_data_fields__FairBind(_coconut.typing.NamedTuple("_FairBind", [("m", 'Logic'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #63 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        m: Logic  #63 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m, func,) = _coconut.data_field_getters(2)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('m', 'func'))  #63 (line in Coconut source)
if TYPE_CHECKING:  #64 (line in Coconut source)
    class _coconut_data_fields__Split(_coconut.typing.Tuple['Logic'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #64 (line in Coconut source)
        __match_args__ = ('m',)  #64 (line in Coconut source)
        def __new__(cls, m: 'Logic') -> '_Split[_coconut.typing.Any]':  #64 (line in Coconut source)
            raise _coconut.NotImplementedError()  #64 (line in Coconut source)
        @_coconut.property  #64 (line in Coconut source)
        def m(self) -> 'Logic':  #64 (line in Coconut source)
            raise _coconut.NotImplementedError()  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    class _coconut_data_fields__Split(_coconut.typing.NamedTuple("_Split", [("m", 'Logic')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #64 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        m: Logic  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m,) = _coconut.data_field_getters(1)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('m',))  #64 (line in Coconut source)
if TYPE_CHECKING:  #65 (line in Coconut source)
    class _coconut_data_fields__Lift(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #65 (line in Coconut source)
        __match_args__ = ('action',)  #65 (line in Coconut source)
        def __new__(cls, action: 'T.Any') -> '_Lift[_coconut.typing.Any]':  #65 (line in Coconut source)
            raise _coconut.NotImplementedError()  #65 (line in Coconut source)
        @_coconut.property  #65 (line in Coconut source)
        def action(self) -> 'T.Any':  #65 (line in Coconut source)
            raise _coconut.NotImplementedError()  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    class _coconut_data_fields__Lift(_coconut.typing.NamedTuple("_Lift", [("action", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #65 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        action: T.Any  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #65 (line in Coconut source)

if TYPE_CHECKING:  #47 (line in Coconut source)
    Logic = _coconut.typing.Union[_Source[_coconut_typevar_A_0], _Iter[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Empty[_coconut_typevar_A_0], _Delay[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Interleave[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _FairBind[_coconut_typevar_A_0], _Split[_coconut_typevar_A_0], _Lift[_coconut_typevar_A_0]]  #47 (line in Coconut source)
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

@_coconut_tco  #113 (line in Coconut source)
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
_coconut.class_named(_coconut_py_str('_Frame'))(_coconut_union__Frame)  #129 (line in Coconut source)
class _AltK(_coconut_union__Frame, _coconut.typing.NamedTuple("_AltK", [("right", 'Logic')]), _coconut.union_variant):  #130 (line in Coconut source)
    __slots__ = ()  #130 (line in Coconut source)
    _coconut_is_data = True  #130 (line in Coconut source)
    __match_args__ = ('right',)  #130 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #130 (line in Coconut source)
    def __eq__(self, other):  #130 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #130 (line in Coconut source)
    def __hash__(self):  #130 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #130 (line in Coconut source)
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
class _InterleaveK(_coconut_union__Frame, _coconut.typing.NamedTuple("_InterleaveK", [("right", 'Logic')]), _coconut.union_variant):  #131 (line in Coconut source)
    __slots__ = ()  #131 (line in Coconut source)
    _coconut_is_data = True  #131 (line in Coconut source)
    __match_args__ = ('right',)  #131 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #131 (line in Coconut source)
    def __eq__(self, other):  #131 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #131 (line in Coconut source)
    def __hash__(self):  #131 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #131 (line in Coconut source)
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
class _BindK(_coconut_union__Frame, _coconut.typing.NamedTuple("_BindK", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #132 (line in Coconut source)
    __slots__ = ()  #132 (line in Coconut source)
    _coconut_is_data = True  #132 (line in Coconut source)
    __match_args__ = ('func',)  #132 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #132 (line in Coconut source)
    def __eq__(self, other):  #132 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #132 (line in Coconut source)
    def __hash__(self):  #132 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #132 (line in Coconut source)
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
class _FairBindK(_coconut_union__Frame, _coconut.typing.NamedTuple("_FairBindK", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #133 (line in Coconut source)
    __slots__ = ()  #133 (line in Coconut source)
    _coconut_is_data = True  #133 (line in Coconut source)
    __match_args__ = ('func',)  #133 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #133 (line in Coconut source)
    def __eq__(self, other):  #133 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #133 (line in Coconut source)
    def __hash__(self):  #133 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #133 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #134 (line in Coconut source)
    def __hash__(self):  #134 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #134 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #134 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #134 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #134 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #134 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #134 (line in Coconut source)



if TYPE_CHECKING:  #129 (line in Coconut source)
    _Frame = _AltK | _InterleaveK | _BindK | _FairBindK | _SplitK  #129 (line in Coconut source)
else:  #129 (line in Coconut source)
    _coconut_union__Frame.__union_variants__ = (_AltK, _InterleaveK, _BindK, _FairBindK, _SplitK)  #129 (line in Coconut source)
    _coconut_union__Frame.__union__ = _coconut_union__Frame  #129 (line in Coconut source)
    _Frame = _coconut_union__Frame  #129 (line in Coconut source)

if TYPE_CHECKING:  #137 (line in Coconut source)
    _Stack = _coconut.TypeAliasType("_Stack", 'T.Tuple[T.Any, ...]')  # type: _coconut.typing.TypeAlias  #137 (line in Coconut source)
else:  #137 (line in Coconut source)
    _Stack = _coconut_type_alias('_Stack', 'T.Tuple[T.Any, ...]', _coconut.globals())  #137 (line in Coconut source)



class _Lifted(_coconut.typing.NamedTuple("_Lifted", [("action", 'T.Any'), ("stack", '_Stack')])):  #140 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #140 (line in Coconut source)
    def __hash__(self):  #140 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #140 (line in Coconut source)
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
            _coconut_match_set_name_make = _coconut_sentinel  #149 (line in Coconut source)
            make = _coconut_sentinel  #149 (line in Coconut source)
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
            if _coconut_tre_check_0:  #150 (line in Coconut source)
                (node, stack,) = (_Iter(iter(make())), stack,)  #150 (line in Coconut source)
                continue  #150 (line in Coconut source)
            else:  #150 (line in Coconut source)
                return _coconut_tail_call_of(_pull)(_Iter(iter(make())), stack)  #150 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #151 (line in Coconut source)
            if TYPE_CHECKING:  #151 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #151 (line in Coconut source)
                try: assert not _coconut.isinstance(node, _Source)  #151 (line in Coconut source)
                finally: pass  #151 (line in Coconut source)
                _coconut_match_set_name_it = _coconut_sentinel  #151 (line in Coconut source)
                it = _coconut_sentinel  #151 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Iter):  #151 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, _Iter, '_Iter', 1)  #151 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #151 (line in Coconut source)
                    _coconut_match_set_name_it = _coconut_match_temp_1[0]  #151 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #151 (line in Coconut source)
            if _coconut_case_match_check_0:  #151 (line in Coconut source)
                it = _coconut_match_set_name_it  #151 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #151 (line in Coconut source)
                if TYPE_CHECKING:  #151 (line in Coconut source)
                    try: assert _coconut.isinstance(node, _Iter)  #151 (line in Coconut source)
                    finally: pass  #151 (line in Coconut source)
                y = next(it, _end)  #152 (line in Coconut source)
                return _coconut_tail_call_of(_answer)(y, _Empty() if y is _end else node, stack)  #153 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #154 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #154 (line in Coconut source)
                x = _coconut_sentinel  #154 (line in Coconut source)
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
                try: assert not _coconut.isinstance(node, (_Iter, _Pure))  #156 (line in Coconut source)
                finally: pass  #156 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Empty):  #156 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_0, _Empty, '_Empty', 0)  #156 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #156 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #156 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #156 (line in Coconut source)
                if TYPE_CHECKING:  #156 (line in Coconut source)
                    try: assert _coconut.isinstance(node, _Empty)  #156 (line in Coconut source)
                    finally: pass  #156 (line in Coconut source)
                return _coconut_tail_call_of(_answer)(_end, node, stack)  #157 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #158 (line in Coconut source)
            if TYPE_CHECKING:  #158 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #158 (line in Coconut source)
                _coconut_match_set_name_thunk = _coconut_sentinel  #158 (line in Coconut source)
                thunk = _coconut_sentinel  #158 (line in Coconut source)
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
                if _coconut_tre_check_0:  #159 (line in Coconut source)
                    (node, stack,) = (asLogic(thunk()), stack,)  #159 (line in Coconut source)
                    continue  #159 (line in Coconut source)
                else:  #159 (line in Coconut source)
                    return _coconut_tail_call_of(_pull)(asLogic(thunk()), stack)  #159 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #160 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #160 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #160 (line in Coconut source)
                left = _coconut_sentinel  #160 (line in Coconut source)
                right = _coconut_sentinel  #160 (line in Coconut source)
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
                if _coconut_tre_check_0:  #161 (line in Coconut source)
                    (node, stack,) = (left, (_AltK(right), stack),)  #161 (line in Coconut source)
                    continue  #161 (line in Coconut source)
                else:  #161 (line in Coconut source)
                    return _coconut_tail_call_of(_pull)(left, (_AltK(right), stack))  #161 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #162 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_sentinel  #162 (line in Coconut source)
                _coconut_match_set_name_second = _coconut_sentinel  #162 (line in Coconut source)
                first = _coconut_sentinel  #162 (line in Coconut source)
                second = _coconut_sentinel  #162 (line in Coconut source)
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
                if _coconut_tre_check_0:  #163 (line in Coconut source)
                    (node, stack,) = (first, (_InterleaveK(second), stack),)  #163 (line in Coconut source)
                    continue  #163 (line in Coconut source)
                else:  #163 (line in Coconut source)
                    return _coconut_tail_call_of(_pull)(first, (_InterleaveK(second), stack))  #163 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #164 (line in Coconut source)
            if TYPE_CHECKING:  #164 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #164 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #164 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #164 (line in Coconut source)
                m = _coconut_sentinel  #164 (line in Coconut source)
                func = _coconut_sentinel  #164 (line in Coconut source)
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
                if _coconut_tre_check_0:  #165 (line in Coconut source)
                    (node, stack,) = (m, (_BindK(func), stack),)  #165 (line in Coconut source)
                    continue  #165 (line in Coconut source)
                else:  #165 (line in Coconut source)
                    return _coconut_tail_call_of(_pull)(m, (_BindK(func), stack))  #165 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #166 (line in Coconut source)
            if TYPE_CHECKING:  #166 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #166 (line in Coconut source)
                _coconut_match_set_name_fair_m = _coconut_sentinel  #166 (line in Coconut source)
                _coconut_match_set_name_fair_func = _coconut_sentinel  #166 (line in Coconut source)
                fair_m = _coconut_sentinel  #166 (line in Coconut source)
                fair_func = _coconut_sentinel  #166 (line in Coconut source)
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
                if _coconut_tre_check_0:  #167 (line in Coconut source)
                    (node, stack,) = (fair_m, (_FairBindK(fair_func), stack),)  #167 (line in Coconut source)
                    continue  #167 (line in Coconut source)
                else:  #167 (line in Coconut source)
                    return _coconut_tail_call_of(_pull)(fair_m, (_FairBindK(fair_func), stack))  #167 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #168 (line in Coconut source)
            if TYPE_CHECKING:  #168 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #168 (line in Coconut source)
                _coconut_match_set_name_split_m = _coconut_sentinel  #168 (line in Coconut source)
                split_m = _coconut_sentinel  #168 (line in Coconut source)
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
                if _coconut_tre_check_0:  #169 (line in Coconut source)
                    (node, stack,) = (split_m, (_SplitK(), stack),)  #169 (line in Coconut source)
                    continue  #169 (line in Coconut source)
                else:  #169 (line in Coconut source)
                    return _coconut_tail_call_of(_pull)(split_m, (_SplitK(), stack))  #169 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #170 (line in Coconut source)
            if TYPE_CHECKING:  #170 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #170 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_sentinel  #170 (line in Coconut source)
                action = _coconut_sentinel  #170 (line in Coconut source)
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
                try: assert not _coconut.isinstance(node, (_Empty, _Delay, _Alt, _Interleave, _Bind, _FairBind, _Split, _Lift))  #148 (line in Coconut source)
                finally: pass  #148 (line in Coconut source)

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
                _coconut_match_set_name_right = _coconut_sentinel  #183 (line in Coconut source)
                right = _coconut_sentinel  #183 (line in Coconut source)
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
                    _coconut_match_set_name_second = _coconut_sentinel  #185 (line in Coconut source)
                    second = _coconut_sentinel  #185 (line in Coconut source)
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
                    if _coconut_tre_check_0:  #188 (line in Coconut source)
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
                    try: assert not _coconut.isinstance(frame, (_AltK, _InterleaveK, _SplitK))  #182 (line in Coconut source)
                    finally: pass  #182 (line in Coconut source)

            try:  #189 (line in Coconut source)
                _coconut_tre_check_0 = _answer is _coconut_recursive_func_1  #189 (line in Coconut source)
            except _coconut.NameError:  #189 (line in Coconut source)
                _coconut_tre_check_0 = False  #189 (line in Coconut source)
            if _coconut_tre_check_0:  #189 (line in Coconut source)
                (x, rest, stack,) = (x, rest, above,)  #189 (line in Coconut source)
                continue  #189 (line in Coconut source)
            else:  #189 (line in Coconut source)
                return _coconut_tail_call_of(_answer)(x, rest, above)  #189 (line in Coconut source)

        _coconut_case_match_to_2 = frame  #190 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #191 (line in Coconut source)
        if TYPE_CHECKING:  #191 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #191 (line in Coconut source)
            _coconut_match_set_name_alt_right = _coconut_sentinel  #191 (line in Coconut source)
            alt_right = _coconut_sentinel  #191 (line in Coconut source)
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
            if _coconut_tre_check_0:  #192 (line in Coconut source)
                (x, rest, stack,) = (x, _alt(rest, alt_right), above,)  #192 (line in Coconut source)
                continue  #192 (line in Coconut source)
            else:  #192 (line in Coconut source)
                return _coconut_tail_call_of(_answer)(x, _alt(rest, alt_right), above)  #192 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #193 (line in Coconut source)
            if TYPE_CHECKING:  #193 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #193 (line in Coconut source)
                _coconut_match_set_name_other = _coconut_sentinel  #193 (line in Coconut source)
                other = _coconut_sentinel  #193 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _InterleaveK):  #193 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _InterleaveK and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, _InterleaveK, '_InterleaveK', 1)  #193 (line in Coconut source)
                if _coconut_match_temp_15 is not None:  #193 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_match_temp_15[0]  #193 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #193 (line in Coconut source)
            if _coconut_case_match_check_2:  #193 (line in Coconut source)
                other = _coconut_match_set_name_other  #193 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #193 (line in Coconut source)
                try:  #195 (line in Coconut source)
                    _coconut_tre_check_0 = _answer is _coconut_recursive_func_1  #195 (line in Coconut source)
                except _coconut.NameError:  #195 (line in Coconut source)
                    _coconut_tre_check_0 = False  #195 (line in Coconut source)
                if _coconut_tre_check_0:  #195 (line in Coconut source)
                    (x, rest, stack,) = (x, _interleave(other, rest), above,)  #195 (line in Coconut source)
                    continue  #195 (line in Coconut source)
                else:  #195 (line in Coconut source)
                    return _coconut_tail_call_of(_answer)(x, _interleave(other, rest), above)  #195 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #196 (line in Coconut source)
            if TYPE_CHECKING:  #196 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #196 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #196 (line in Coconut source)
                func = _coconut_sentinel  #196 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _BindK):  #196 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _BindK and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, _BindK, '_BindK', 1)  #196 (line in Coconut source)
                if _coconut_match_temp_16 is not None:  #196 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_16[0]  #196 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #196 (line in Coconut source)
            if _coconut_case_match_check_2:  #196 (line in Coconut source)
                func = _coconut_match_set_name_func  #196 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #196 (line in Coconut source)
                return _coconut_tail_call_of(_pull)(_alt(asLogic(func(x)), _Bind(rest, func)), above)  #198 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #199 (line in Coconut source)
            if TYPE_CHECKING:  #199 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #199 (line in Coconut source)
                _coconut_match_set_name_fair_func = _coconut_sentinel  #199 (line in Coconut source)
                fair_func = _coconut_sentinel  #199 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _FairBindK):  #199 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _FairBindK and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, _FairBindK, '_FairBindK', 1)  #199 (line in Coconut source)
                if _coconut_match_temp_17 is not None:  #199 (line in Coconut source)
                    _coconut_match_set_name_fair_func = _coconut_match_temp_17[0]  #199 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #199 (line in Coconut source)
            if _coconut_case_match_check_2:  #199 (line in Coconut source)
                fair_func = _coconut_match_set_name_fair_func  #199 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #199 (line in Coconut source)
                return _coconut_tail_call_of(_pull)(_interleave(asLogic(fair_func(x)), _FairBind(rest, fair_func)), above)  #201 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #202 (line in Coconut source)
            if TYPE_CHECKING:  #202 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #202 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _SplitK):  #202 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _SplitK and _coconut.len(_coconut_case_match_to_2) == 0 else _coconut_match_data_fields(_coconut_case_match_to_2, _SplitK, '_SplitK', 0)  #202 (line in Coconut source)
                if _coconut_match_temp_18 is not None:  #202 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #202 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #202 (line in Coconut source)
                try:  #203 (line in Coconut source)
                    _coconut_tre_check_0 = _answer is _coconut_recursive_func_1  #203 (line in Coconut source)
                except _coconut.NameError:  #203 (line in Coconut source)
                    _coconut_tre_check_0 = False  #203 (line in Coconut source)
                if _coconut_tre_check_0:  #203 (line in Coconut source)
                    (x, rest, stack,) = (Just((x, rest)), _Empty(), above,)  #203 (line in Coconut source)
                    continue  #203 (line in Coconut source)
                else:  #203 (line in Coconut source)
                    return _coconut_tail_call_of(_answer)(Just((x, rest)), _Empty(), above)  #203 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #190 (line in Coconut source)
            if TYPE_CHECKING:  #190 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #190 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _AltK) or _coconut.isinstance(_coconut_case_match_to_2, _InterleaveK) or _coconut.isinstance(_coconut_case_match_to_2, _BindK) or _coconut.isinstance(_coconut_case_match_to_2, _FairBindK) or _coconut.isinstance(_coconut_case_match_to_2, _SplitK):  #190 (line in Coconut source)
                    _coconut.match_already_handled()  #190 (line in Coconut source)
                else:  #190 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #190 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #190 (line in Coconut source)
                try: assert not _coconut.isinstance(frame, (_AltK, _InterleaveK, _BindK, _FairBindK, _SplitK))  #190 (line in Coconut source)
                finally: pass  #190 (line in Coconut source)

        raise TypeError(f"not a Logic frame: {frame!r}")  #204 (line in Coconut source)
        return None  #175 (line in Coconut source)


_coconut_recursive_func_1 = _answer  #175 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer)  #175 (line in Coconut source)


def _alt(left: Logic, right: Logic) -> Logic:  #207 (line in Coconut source)
    return (right if (isinstance)(left, _Empty)  #208 (line in Coconut source)
        else left if (isinstance)(right, _Empty)  #209 (line in Coconut source)
        else _Alt(left, right))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alt)  #207 (line in Coconut source)


def _interleave(left: Logic, right: Logic) -> Logic:  #214 (line in Coconut source)
    return (right if (isinstance)(left, _Empty)  #215 (line in Coconut source)
        else left if (isinstance)(right, _Empty)  #216 (line in Coconut source)
        else _Interleave(left, right))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interleave)  #214 (line in Coconut source)


def _split(m: T.Any) -> (_coconut.typing.Tuple[T.Any, Logic]):  #221 (line in Coconut source)
    """_pull, for a Logic with no lifted actions."""  #222 (line in Coconut source)
    x, rest = _pull(asLogic(m), ())  #223 (line in Coconut source)
    if (isinstance)(x, _Lifted):  #224 (line in Coconut source)
        raise TypeError("a Logic with lifted actions must be run with observeT, observeManyT, or observeAllT")  #225 (line in Coconut source)
    return (x, rest)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split)  #221 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #229 (line in Coconut source)

@_coconut_tco  #229 (line in Coconut source)
def results(m: Logic[_coconut_typevar_A_3]) -> T.Iterator[_coconut_typevar_A_3]:  #229 (line in Coconut source)
    """
    results :: Logic a -> [a]
    -- a lazy iterator over the results (also what toList and the other
    --  Foldable functions use)
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(T.cast)(  #235 (line in Coconut source)
        T.Iterator[_coconut_typevar_A_3],  #236 (line in Coconut source)
            ((map)(_coconut.operator.itemgetter((0)),  #240 (line in Coconut source)
            (takewhile)(((lambda _: _[0] is not _end) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _[0] is not _end)),  #239 (line in Coconut source)
            _coconut_iter_getitem(iterate((lambda state: _split(state[1])), (None, asLogic(m))), _coconut.slice(1, None))))))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(results)  #229 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #245 (line in Coconut source)

def delay(thunk: _coconut.typing.Callable[[], Logic[_coconut_typevar_A_4]]) -> Logic[_coconut_typevar_A_4]:  #245 (line in Coconut source)
    """
    delay :: (() -> Logic a) -> Logic a
    -- the computation thunk() returns, computed only once its results are
    --  needed (Python is strict, so a recursive search like
    --  nats(n) = pure(n) <|> delay(() => nats(n + 1)) needs it to not
    --  unfold forever)
    """  #252 (line in Coconut source)
    return _Delay(thunk)  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delay)  #245 (line in Coconut source)


if TYPE_CHECKING:  #256 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #256 (line in Coconut source)
    _coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #256 (line in Coconut source)
    @_coconut.typing.overload  #256 (line in Coconut source)
    @_coconut_tco  #256 (line in Coconut source)
    def interleave(m1: Logic[_coconut_typevar_A_5], m2: Logic[_coconut_typevar_B_2]) -> Logic[_coconut.typing.Union[_coconut_typevar_A_5, _coconut_typevar_B_2]]:  #256 (line in Coconut source)
        """
    interleave :: MonadLogic m => m a -> m a -> m a
    -- fair disjunction: alternates between the results of m1 and m2
    --  (__interleave__ in another MonadLogic)
    """  #256 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #256 (line in Coconut source)
    @_coconut.typing.overload  #256 (line in Coconut source)
    @_coconut_tco  #256 (line in Coconut source)
    def interleave(m1: T.Any, m2: T.Any) -> T.Any:  #256 (line in Coconut source)
        """
    interleave :: MonadLogic m => m a -> m a -> m a
    -- fair disjunction: alternates between the results of m1 and m2
    --  (__interleave__ in another MonadLogic)
    """  #256 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #256 (line in Coconut source)
    @_coconut_tco  #256 (line in Coconut source)
    def interleave(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #256 (line in Coconut source)
        """
    interleave :: MonadLogic m => m a -> m a -> m a
    -- fair disjunction: alternates between the results of m1 and m2
    --  (__interleave__ in another MonadLogic)
    """  #256 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #256 (line in Coconut source)
else:  #256 (line in Coconut source)
    @_coconut_tco  #256 (line in Coconut source)
    @_coconut_match_params('0 m1, m2')  #261 (line in Coconut source)
    def interleave(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #256 (line in Coconut source)
        """
    interleave :: MonadLogic m => m a -> m a -> m a
    -- fair disjunction: alternates between the results of m1 and m2
    --  (__interleave__ in another MonadLogic)
    """  #256 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #256 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #256 (line in Coconut source)

        if TYPE_CHECKING:  #256 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #256 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #256 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #256 (line in Coconut source)
        if not _coconut_match_check_0:  #264 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #264 (line in Coconut source)
            if TYPE_CHECKING:  #264 (line in Coconut source)
                _coconut_match_set_name_m1 = _coconut_sentinel  #264 (line in Coconut source)
                _coconut_match_set_name_m2 = _coconut_sentinel  #264 (line in Coconut source)
                m1 = _coconut_sentinel  #264 (line in Coconut source)
                m2 = _coconut_sentinel  #264 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m2" in _coconut_match_kwargs)):  #264 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m1")  #264 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m2")  #264 (line in Coconut source)
                if (defines)(_coconut_match_temp_19, "__interleave__"):  #264 (line in Coconut source)
                    _coconut_match_set_name_m1 = _coconut_match_temp_19  #264 (line in Coconut source)
                    _coconut_match_set_name_m2 = _coconut_match_temp_20  #264 (line in Coconut source)
                    if not _coconut_match_kwargs:  #264 (line in Coconut source)
                        _coconut_match_check_0 = True  #264 (line in Coconut source)
            if _coconut_match_check_0:  #264 (line in Coconut source)
                m1 = _coconut_match_set_name_m1  #264 (line in Coconut source)
                m2 = _coconut_match_set_name_m2  #264 (line in Coconut source)

                return _coconut_tail_call_of(method(m1, "__interleave__"))(m2)  #264 (line in Coconut source)

        if not _coconut_match_check_0:  #265 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #265 (line in Coconut source)
            if TYPE_CHECKING:  #265 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #265 (line in Coconut source)
                _coconut_match_set_name_m1 = _coconut_sentinel  #265 (line in Coconut source)
                _coconut_match_set_name_m2 = _coconut_sentinel  #265 (line in Coconut source)
                m1 = _coconut_sentinel  #265 (line in Coconut source)
                m2 = _coconut_sentinel  #265 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m2" in _coconut_match_kwargs)):  #265 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m1")  #265 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m2")  #265 (line in Coconut source)
                _coconut_match_set_name_m1 = _coconut_match_temp_21  #265 (line in Coconut source)
                _coconut_match_set_name_m2 = _coconut_match_temp_22  #265 (line in Coconut source)
                if not _coconut_match_kwargs:  #265 (line in Coconut source)
                    _coconut_match_check_0 = True  #265 (line in Coconut source)
            if _coconut_match_check_0:  #265 (line in Coconut source)
                m1 = _coconut_match_set_name_m1  #265 (line in Coconut source)
                m2 = _coconut_match_set_name_m2  #265 (line in Coconut source)

                return _coconut_tail_call_of(_interleave)(asLogic(m1), asLogic(m2))  #265 (line in Coconut source)



        if _coconut_match_check_0 is False:  #256 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def interleave[A, B]:', _coconut_match_args, _coconut_match_kwargs)  #256 (line in Coconut source)




if TYPE_CHECKING:  #268 (line in Coconut source)
    @_coconut.typing.overload  #268 (line in Coconut source)
    @_coconut_tco  #268 (line in Coconut source)
    def fairBind(m: Logic, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Logic:  #268 (line in Coconut source)
        """
    (>>-) :: MonadLogic m => m a -> (a -> m b) -> m b
    -- fair conjunction: like bind, but interleaves the results of func
    --  over m's results instead of exhausting func's first results first,
    --  so an infinite func(x) can't hide the others (__fairBind__ in
    --  another MonadLogic)
    """  #268 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #268 (line in Coconut source)
    @_coconut.typing.overload  #268 (line in Coconut source)
    @_coconut_tco  #268 (line in Coconut source)
    def fairBind(m: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #268 (line in Coconut source)
        """
    (>>-) :: MonadLogic m => m a -> (a -> m b) -> m b
    -- fair conjunction: like bind, but interleaves the results of func
    --  over m's results instead of exhausting func's first results first,
    --  so an infinite func(x) can't hide the others (__fairBind__ in
    --  another MonadLogic)
    """  #268 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #268 (line in Coconut source)
    @_coconut_tco  #268 (line in Coconut source)
    def fairBind(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #268 (line in Coconut source)
        """
    (>>-) :: MonadLogic m => m a -> (a -> m b) -> m b
    -- fair conjunction: like bind, but interleaves the results of func
    --  over m's results instead of exhausting func's first results first,
    --  so an infinite func(x) can't hide the others (__fairBind__ in
    --  another MonadLogic)
    """  #268 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #268 (line in Coconut source)
else:  #268 (line in Coconut source)
    @_coconut_tco  #268 (line in Coconut source)
    @_coconut_match_params('0 m, func')  #275 (line in Coconut source)
    def fairBind(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #268 (line in Coconut source)
        """
    (>>-) :: MonadLogic m => m a -> (a -> m b) -> m b
    -- fair conjunction: like bind, but interleaves the results of func
    --  over m's results instead of exhausting func's first results first,
    --  so an infinite func(x) can't hide the others (__fairBind__ in
    --  another MonadLogic)
    """  #268 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #268 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #268 (line in Coconut source)

        if TYPE_CHECKING:  #268 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #268 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #268 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #268 (line in Coconut source)
        if not _coconut_match_check_1:  #278 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #278 (line in Coconut source)
            if TYPE_CHECKING:  #278 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #278 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #278 (line in Coconut source)
                m = _coconut_sentinel  #278 (line in Coconut source)
                func = _coconut_sentinel  #278 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #278 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #278 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #278 (line in Coconut source)
                if (defines)(_coconut_match_temp_23, "__fairBind__"):  #278 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_23  #278 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_24  #278 (line in Coconut source)
                    if not _coconut_match_kwargs:  #278 (line in Coconut source)
                        _coconut_match_check_1 = True  #278 (line in Coconut source)
            if _coconut_match_check_1:  #278 (line in Coconut source)
                m = _coconut_match_set_name_m  #278 (line in Coconut source)
                func = _coconut_match_set_name_func  #278 (line in Coconut source)

                return _coconut_tail_call_of(method(m, "__fairBind__"))(func)  #278 (line in Coconut source)

        if not _coconut_match_check_1:  #279 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #279 (line in Coconut source)
            if TYPE_CHECKING:  #279 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #279 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #279 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #279 (line in Coconut source)
                m = _coconut_sentinel  #279 (line in Coconut source)
                func = _coconut_sentinel  #279 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #279 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #279 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #279 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_25  #279 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_26  #279 (line in Coconut source)
                if not _coconut_match_kwargs:  #279 (line in Coconut source)
                    _coconut_match_check_1 = True  #279 (line in Coconut source)
            if _coconut_match_check_1:  #279 (line in Coconut source)
                m = _coconut_match_set_name_m  #279 (line in Coconut source)
                func = _coconut_match_set_name_func  #279 (line in Coconut source)

                return _FairBind(asLogic(m), func)  #279 (line in Coconut source)





        if _coconut_match_check_1 is False:  #268 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fairBind:', _coconut_match_args, _coconut_match_kwargs)  #268 (line in Coconut source)




@_coconut_tco  #285 (line in Coconut source)
def _coconut_op_U3e_U3e_U2d(m, func) -> T.Any:  #285 (line in Coconut source)
    """
    (>>-) :: MonadLogic m => m a -> (a -> m b) -> m b
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(fairBind)(m, func)  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U3e_U2d)  #285 (line in Coconut source)


if TYPE_CHECKING:  #292 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #292 (line in Coconut source)
    @_coconut.typing.overload  #292 (line in Coconut source)
    @_coconut_tco  #292 (line in Coconut source)
    def msplit(m: Logic[_coconut_typevar_A_6]) -> Logic[Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_6, Logic[_coconut_typevar_A_6]])]]:  #292 (line in Coconut source)
        """
    msplit :: MonadLogic m => m a -> m (Maybe (a, m a))
    -- one result: Just((m's first result, a computation of the rest)),
    --  or Nothing if m has no results (__msplit__ in another MonadLogic,
    --  which also gives it ifte, once, and lnot)
    """  #292 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #292 (line in Coconut source)
    @_coconut.typing.overload  #292 (line in Coconut source)
    @_coconut_tco  #292 (line in Coconut source)
    def msplit(m: T.Any) -> T.Any:  #292 (line in Coconut source)
        """
    msplit :: MonadLogic m => m a -> m (Maybe (a, m a))
    -- one result: Just((m's first result, a computation of the rest)),
    --  or Nothing if m has no results (__msplit__ in another MonadLogic,
    --  which also gives it ifte, once, and lnot)
    """  #292 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #292 (line in Coconut source)
    @_coconut_tco  #292 (line in Coconut source)
    def msplit(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #292 (line in Coconut source)
        """
    msplit :: MonadLogic m => m a -> m (Maybe (a, m a))
    -- one result: Just((m's first result, a computation of the rest)),
    --  or Nothing if m has no results (__msplit__ in another MonadLogic,
    --  which also gives it ifte, once, and lnot)
    """  #292 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #292 (line in Coconut source)
else:  #292 (line in Coconut source)
    @_coconut_tco  #292 (line in Coconut source)
    @_coconut_match_params('0 m')  #298 (line in Coconut source)
    def msplit(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #292 (line in Coconut source)
        """
    msplit :: MonadLogic m => m a -> m (Maybe (a, m a))
    -- one result: Just((m's first result, a computation of the rest)),
    --  or Nothing if m has no results (__msplit__ in another MonadLogic,
    --  which also gives it ifte, once, and lnot)
    """  #292 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #292 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #292 (line in Coconut source)

        if TYPE_CHECKING:  #292 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #292 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #292 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #292 (line in Coconut source)
        if not _coconut_match_check_2:  #301 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #301 (line in Coconut source)
            if TYPE_CHECKING:  #301 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #301 (line in Coconut source)
                m = _coconut_sentinel  #301 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #301 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #301 (line in Coconut source)
                if (defines)(_coconut_match_temp_27, "__msplit__"):  #301 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_27  #301 (line in Coconut source)
                    if not _coconut_match_kwargs:  #301 (line in Coconut source)
                        _coconut_match_check_2 = True  #301 (line in Coconut source)
            if _coconut_match_check_2:  #301 (line in Coconut source)
                m = _coconut_match_set_name_m  #301 (line in Coconut source)

                return _coconut_tail_call_of(method(m, "__msplit__"))()  #301 (line in Coconut source)

        if not _coconut_match_check_2:  #302 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #302 (line in Coconut source)
            if TYPE_CHECKING:  #302 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #302 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #302 (line in Coconut source)
                m = _coconut_sentinel  #302 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #302 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #302 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_28  #302 (line in Coconut source)
                if not _coconut_match_kwargs:  #302 (line in Coconut source)
                    _coconut_match_check_2 = True  #302 (line in Coconut source)
            if _coconut_match_check_2:  #302 (line in Coconut source)
                m = _coconut_match_set_name_m  #302 (line in Coconut source)

                return _Split(asLogic(m))  #302 (line in Coconut source)



        if _coconut_match_check_2 is False:  #292 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def msplit[A]:', _coconut_match_args, _coconut_match_kwargs)  #292 (line in Coconut source)




@_coconut_tco  #305 (line in Coconut source)
def ifte(cond: T.Any, then: _coconut.typing.Callable[[T.Any], T.Any], else_: T.Any) -> T.Any:  #305 (line in Coconut source)
    """
    ifte :: MonadLogic m => m a -> (a -> m b) -> m b -> m b
    -- logical conditional (soft cut): cond >>= then if cond has any
    --  results, otherwise else_
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of((bind))(msplit(cond), (lambda split: (bind)(reflect(split), then) if split else else_))  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifte)  #305 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #314 (line in Coconut source)

@_coconut_tco  #314 (line in Coconut source)
def once(m: _coconut_typevar_M_0) -> _coconut_typevar_M_0:  #314 (line in Coconut source)
    """
    once :: MonadLogic m => m a -> m a
    -- only m's first result (pruning the rest of the search)
    """  #318 (line in Coconut source)
    return _coconut_tail_call_of((bind))(T.cast(T.Any, msplit(m)), (lambda split: pure(split.x[0]) if split else empty))  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(once)  #314 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def lnot(m: T.Any) -> T.Any:  #322 (line in Coconut source)
    """
    lnot :: MonadLogic m => m a -> m ()
    -- logical negation: () if m has no results, otherwise no results
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of((bind))(msplit(m), (lambda split: empty if split else pure(())))  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lnot)  #322 (line in Coconut source)


if TYPE_CHECKING:  #330 (line in Coconut source)
    @_coconut_tco  #330 (line in Coconut source)
    def reflect(result: T.Any) -> T.Any:  #330 (line in Coconut source)
        """
    reflect :: MonadLogic m => Maybe (a, m a) -> m a
    -- undoes msplit: msplit(m) >>= reflect has the same results as m
    """  #330 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #330 (line in Coconut source)
else:  #330 (line in Coconut source)
    @_coconut_tco  #330 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'T.Any', "return": 'T.Any'})  #334 (line in Coconut source)
    def reflect(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #330 (line in Coconut source)
        """
    reflect :: MonadLogic m => Maybe (a, m a) -> m a
    -- undoes msplit: msplit(m) >>= reflect has the same results as m
    """  #330 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #330 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #330 (line in Coconut source)

        if TYPE_CHECKING:  #330 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #330 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #330 (line in Coconut source)
        if not _coconut_match_check_3:  #336 (line in Coconut source)
            if TYPE_CHECKING:  #336 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #336 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #336 (line in Coconut source)
                x = _coconut_sentinel  #336 (line in Coconut source)
                rest = _coconut_sentinel  #336 (line in Coconut source)
            if _coconut_match_args_len == 1:  #336 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #336 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Just):  #336 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, Just, 'Just', 1)  # type: _coconut_matched_fields  #336 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #336 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_temp_30[0]  #336 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_31) == 2):  #336 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_31[0]  #336 (line in Coconut source)
                            if (isinstance)(_coconut_match_temp_31[1], Logic):  #336 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_31[1]  #336 (line in Coconut source)
                                if not _coconut_match_kwargs:  #336 (line in Coconut source)
                                    _coconut_match_check_3 = True  #336 (line in Coconut source)
            if _coconut_match_check_3:  #336 (line in Coconut source)
                x = _coconut_match_set_name_x  #336 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #336 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)):  #336 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def reflect:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #336 (line in Coconut source)

                return _coconut_tail_call_of(_alt)(_Pure(x), rest)  #336 (line in Coconut source)

        if not _coconut_match_check_3:  #337 (line in Coconut source)
            if TYPE_CHECKING:  #337 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #337 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #337 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #337 (line in Coconut source)
                x = _coconut_sentinel  #337 (line in Coconut source)
                rest = _coconut_sentinel  #337 (line in Coconut source)
            if _coconut_match_args_len == 1:  #337 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #337 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Just):  #337 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, Just, 'Just', 1)  # type: _coconut_matched_fields  #337 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #337 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_temp_33[0]  #337 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_34) == 2):  #337 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_34[0]  #337 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_34[1]  #337 (line in Coconut source)
                            if not _coconut_match_kwargs:  #337 (line in Coconut source)
                                _coconut_match_check_3 = True  #337 (line in Coconut source)
            if _coconut_match_check_3:  #337 (line in Coconut source)
                x = _coconut_match_set_name_x  #337 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #337 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #337 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def reflect:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #337 (line in Coconut source)

                return _coconut_tail_call_of((alt))(method(rest, "__pure__")(x), rest)  #337 (line in Coconut source)

        if not _coconut_match_check_3:  #338 (line in Coconut source)
            if TYPE_CHECKING:  #338 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #338 (line in Coconut source)
            if _coconut_match_args_len == 1:  #338 (line in Coconut source)
                if not _coconut_match_kwargs:  #338 (line in Coconut source)
                    _coconut_match_check_3 = True  #338 (line in Coconut source)
            if _coconut_match_check_3:  #338 (line in Coconut source)

                return empty  #338 (line in Coconut source)



        if _coconut_match_check_3 is False:  #330 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def reflect:', _coconut_match_args, _coconut_match_kwargs)  #330 (line in Coconut source)




_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #341 (line in Coconut source)

@_coconut_tco  #341 (line in Coconut source)
def observe(m: Logic[_coconut_typevar_A_7]) -> _coconut_typevar_A_7:  #341 (line in Coconut source)
    """
    observe :: Logic a -> a
    -- the first result (an error if there are none)
    """  #345 (line in Coconut source)
    return _coconut_tail_call_of(((lambda x: error("No answer.") if x is _end else x)))(_split(m)[0])  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observe)  #341 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #349 (line in Coconut source)

def observeMany(n: int, m: Logic[_coconut_typevar_A_8]) -> T.List[_coconut_typevar_A_8]:  #349 (line in Coconut source)
    """
    observeMany :: Int -> Logic a -> [a]
    -- the first n results (fewer if there aren't that many)
    """  #353 (line in Coconut source)
    return (list)(_coconut_iter_getitem(results(m), _coconut.slice(None, n)))  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observeMany)  #349 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #357 (line in Coconut source)

def observeAll(m: Logic[_coconut_typevar_A_9]) -> T.List[_coconut_typevar_A_9]:  #357 (line in Coconut source)
    """
    observeAll :: Logic a -> [a]
    -- all of the results (so m must have finitely many)
    """  #361 (line in Coconut source)
    return (list)(results(m))  #362 (line in Coconut source)


# LogicT:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(observeAll)  #357 (line in Coconut source)


LogicT = Logic  #367 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def _pull_t(pulled: (_coconut.typing.Tuple[T.Any, Logic]), found: _coconut.typing.Callable[[T.Any, Logic], T.Any]) -> T.Any:  #370 (line in Coconut source)
    """found(the next result (or _end), the rest), after running the lifted actions before it."""  #371 (line in Coconut source)
    x, rest = pulled  #372 (line in Coconut source)
    _coconut_match_to_0 = x  #373 (line in Coconut source)
    _coconut_match_check_4 = False  #373 (line in Coconut source)
    if TYPE_CHECKING:  #373 (line in Coconut source)
        _coconut_match_set_name_action = _coconut_sentinel  #373 (line in Coconut source)
        _coconut_match_set_name_stack = _coconut_sentinel  #373 (line in Coconut source)
        action = _coconut_sentinel  #373 (line in Coconut source)
        stack = _coconut_sentinel  #373 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, _Lifted):  #373 (line in Coconut source)
        _coconut_match_temp_35 = _coconut_match_to_0 if _coconut_type(_coconut_match_to_0) is _Lifted and _coconut.len(_coconut_match_to_0) == 2 else _coconut_match_data_fields(_coconut_match_to_0, _Lifted, '_Lifted', 2)  #373 (line in Coconut source)
        if _coconut_match_temp_35 is not None:  #373 (line in Coconut source)
            _coconut_match_set_name_action = _coconut_match_temp_35[0]  #373 (line in Coconut source)
            _coconut_match_set_name_stack = _coconut_match_temp_35[1]  #373 (line in Coconut source)
            _coconut_match_check_4 = True  #373 (line in Coconut source)
    if _coconut_match_check_4:  #373 (line in Coconut source)
        action = _coconut_match_set_name_action  #373 (line in Coconut source)
        stack = _coconut_match_set_name_stack  #373 (line in Coconut source)
    if _coconut_match_check_4:  #373 (line in Coconut source)
        return _coconut_tail_call_of((bind))(action, (lambda y: _pull_t(_answer(y, _Empty(), stack), found)))  #374 (line in Coconut source)
    elif TYPE_CHECKING:  #374 (line in Coconut source)
        try: assert not _coconut.isinstance(x, _Lifted)  #374 (line in Coconut source)
        finally: pass  #374 (line in Coconut source)
    return _coconut_tail_call_of(found)(x, rest)  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pull_t)  #370 (line in Coconut source)


@_coconut_tco  #378 (line in Coconut source)
def observeT(m: Logic[T.Any]) -> T.Any:  #378 (line in Coconut source)
    """
    observeT :: MonadFail m => LogicT m a -> m a
    -- the first result, running only the lifted actions that come before it
    """  #382 (line in Coconut source)
    return _coconut_tail_call_of(_pull_t)(_pull(asLogic(m), ()), lambda x, _: fail("No answer.") if x is _end else pure(x))  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observeT)  #378 (line in Coconut source)


if TYPE_CHECKING:  #386 (line in Coconut source)
    @_coconut_tco  #386 (line in Coconut source)
    def _observe_t(n: _coconut.typing.Optional[int], m: Logic[T.Any], seen: T.Any) -> T.Any:  #386 (line in Coconut source)
        """The results (at most n, if it isn't None), most recent first, as a cons list on seen."""  #386 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #386 (line in Coconut source)
else:  #386 (line in Coconut source)
    @_coconut_tco  #386 (line in Coconut source)
    @_coconut_match_params('0 n, m, seen', {"n": '_coconut.typing.Optional[int]', "m": 'Logic[T.Any]', "seen": 'T.Any', "return": 'T.Any'})  #387 (line in Coconut source)
    def _observe_t(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #386 (line in Coconut source)
        """The results (at most n, if it isn't None), most recent first, as a cons list on seen."""  #386 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #386 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #386 (line in Coconut source)

        if TYPE_CHECKING:  #386 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #386 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #386 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #386 (line in Coconut source)
        if not _coconut_match_check_5:  #389 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #389 (line in Coconut source)
            if TYPE_CHECKING:  #389 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #389 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_sentinel  #389 (line in Coconut source)
                n = _coconut_sentinel  #389 (line in Coconut source)
                seen = _coconut_sentinel  #389 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("n" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("seen" in _coconut_match_kwargs)):  #389 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #389 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("seen")  #389 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_match_temp_36  #389 (line in Coconut source)
                if not _coconut_match_kwargs:  #389 (line in Coconut source)
                    _coconut_match_check_5 = True  #389 (line in Coconut source)
            if _coconut_match_check_5:  #389 (line in Coconut source)
                n = _coconut_match_set_name_n  #389 (line in Coconut source)
                seen = _coconut_match_set_name_seen  #389 (line in Coconut source)
                if n is not None and n <= 0:  #389 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(seen)  #389 (line in Coconut source)
                else:  #389 (line in Coconut source)
                    _coconut_match_check_5 = False  #389 (line in Coconut source)

        if not _coconut_match_check_5:  #390 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #390 (line in Coconut source)
            if TYPE_CHECKING:  #390 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #390 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #390 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #390 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_sentinel  #390 (line in Coconut source)
                n = _coconut_sentinel  #390 (line in Coconut source)
                m = _coconut_sentinel  #390 (line in Coconut source)
                seen = _coconut_sentinel  #390 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("seen" in _coconut_match_kwargs)):  #390 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #390 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #390 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("seen")  #390 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_37  #390 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_38  #390 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_match_temp_39  #390 (line in Coconut source)
                if not _coconut_match_kwargs:  #390 (line in Coconut source)
                    _coconut_match_check_5 = True  #390 (line in Coconut source)
            if _coconut_match_check_5:  #390 (line in Coconut source)
                n = _coconut_match_set_name_n  #390 (line in Coconut source)
                m = _coconut_match_set_name_m  #390 (line in Coconut source)
                seen = _coconut_match_set_name_seen  #390 (line in Coconut source)

                return _coconut_tail_call_of(_observe_pulled)(n, _pull(m, ()), seen)  #390 (line in Coconut source)



        if _coconut_match_check_5 is False:  #386 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _observe_t:', _coconut_match_args, _coconut_match_kwargs)  #386 (line in Coconut source)




if TYPE_CHECKING:  #393 (line in Coconut source)
    @_coconut_tco  #393 (line in Coconut source)
    def _observe_pulled(n: _coconut.typing.Optional[int], pulled: (_coconut.typing.Tuple[T.Any, Logic]), seen: T.Any) -> T.Any:  #393 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #393 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(n: _coconut.typing.Optional[int], pulled: (_coconut.typing.Tuple[T.Any, Logic]), seen: T.Any) -> None:  #393 (line in Coconut source)
        if _coconut.isinstance(pulled, _coconut.tuple) and _coconut.len(pulled) == 2:  #393 (line in Coconut source)
            pass  #393 (line in Coconut source)
        else:  #393 (line in Coconut source)
            _coconut.match_must_be_total(_coconut.tuple_leftover(pulled, pulled if not _coconut.isinstance(pulled, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #393 (line in Coconut source)

else:  #393 (line in Coconut source)
    @_coconut_tco  #393 (line in Coconut source)
    @_coconut_match_params('2 n, pulled, seen', {"n": '_coconut.typing.Optional[int]', "pulled": '(_coconut.typing.Tuple[T.Any, Logic])', "seen": 'T.Any', "return": 'T.Any'})  #394 (line in Coconut source)
    def _observe_pulled(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #393 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #393 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #393 (line in Coconut source)

        if TYPE_CHECKING:  #393 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #393 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #393 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #393 (line in Coconut source)
        if not _coconut_match_check_6:  #395 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #395 (line in Coconut source)
            if TYPE_CHECKING:  #395 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #395 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_sentinel  #395 (line in Coconut source)
                _coconut_match_set_name_stack = _coconut_sentinel  #395 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_sentinel  #395 (line in Coconut source)
                n = _coconut_sentinel  #395 (line in Coconut source)
                action = _coconut_sentinel  #395 (line in Coconut source)
                stack = _coconut_sentinel  #395 (line in Coconut source)
                seen = _coconut_sentinel  #395 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("n" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("seen" in _coconut_match_kwargs)):  #395 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #395 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1]  #395 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("seen")  #395 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list) or _coconut.isinstance(_coconut_match_temp_40, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_40) == 2):  #395 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_temp_40[0]  #395 (line in Coconut source)
                    _coconut_match_set_name_seen = _coconut_match_temp_41  #395 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_42, _Lifted):  #395 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is _Lifted and _coconut.len(_coconut_match_temp_42) == 2 else _coconut_match_data_fields(_coconut_match_temp_42, _Lifted, '_Lifted', 2)  #395 (line in Coconut source)
                        if _coconut_match_temp_43 is not None:  #395 (line in Coconut source)
                            _coconut_match_set_name_action = _coconut_match_temp_43[0]  #395 (line in Coconut source)
                            _coconut_match_set_name_stack = _coconut_match_temp_43[1]  #395 (line in Coconut source)
                            if not _coconut_match_kwargs:  #395 (line in Coconut source)
                                _coconut_match_check_6 = True  #395 (line in Coconut source)
            if _coconut_match_check_6:  #395 (line in Coconut source)
                n = _coconut_match_set_name_n  #395 (line in Coconut source)
                action = _coconut_match_set_name_action  #395 (line in Coconut source)
                stack = _coconut_match_set_name_stack  #395 (line in Coconut source)
                seen = _coconut_match_set_name_seen  #395 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_40, _coconut.str_like_types)):  #395 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _observe_pulled:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #395 (line in Coconut source)

                return _coconut_tail_call_of((bind))(action,  #395 (line in Coconut source)
                    (lambda y: _observe_pulled(n, _answer(y, _Empty(), stack), seen)))  #396 (line in Coconut source)

        if not _coconut_match_check_6:  #398 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #398 (line in Coconut source)
            if TYPE_CHECKING:  #398 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #398 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #398 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_sentinel  #398 (line in Coconut source)
                x = _coconut_sentinel  #398 (line in Coconut source)
                seen = _coconut_sentinel  #398 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("seen" in _coconut_match_kwargs)):  #398 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1]  #398 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("seen")  #398 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list) or _coconut.isinstance(_coconut_match_temp_44, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_44) == 2):  #398 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_44[0]  #398 (line in Coconut source)
                    _coconut_match_set_name_seen = _coconut_match_temp_45  #398 (line in Coconut source)
                    if not _coconut_match_kwargs:  #398 (line in Coconut source)
                        _coconut_match_check_6 = True  #398 (line in Coconut source)
            if _coconut_match_check_6:  #398 (line in Coconut source)
                x = _coconut_match_set_name_x  #398 (line in Coconut source)
                seen = _coconut_match_set_name_seen  #398 (line in Coconut source)
                if x is _end:  #398 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_44, _coconut.str_like_types)):  #398 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _observe_pulled:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #398 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(seen)  #398 (line in Coconut source)
                else:  #398 (line in Coconut source)
                    _coconut_match_check_6 = False  #398 (line in Coconut source)

        if not _coconut_match_check_6:  #399 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #399 (line in Coconut source)
            if TYPE_CHECKING:  #399 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #399 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #399 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #399 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #399 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_sentinel  #399 (line in Coconut source)
                n = _coconut_sentinel  #399 (line in Coconut source)
                x = _coconut_sentinel  #399 (line in Coconut source)
                rest = _coconut_sentinel  #399 (line in Coconut source)
                seen = _coconut_sentinel  #399 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("n" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("seen" in _coconut_match_kwargs)):  #399 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #399 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1]  #399 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("seen")  #399 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list) or _coconut.isinstance(_coconut_match_temp_46, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_46) == 2):  #399 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_46[0]  #399 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_46[1]  #399 (line in Coconut source)
                    _coconut_match_set_name_seen = _coconut_match_temp_47  #399 (line in Coconut source)
                    if not _coconut_match_kwargs:  #399 (line in Coconut source)
                        _coconut_match_check_6 = True  #399 (line in Coconut source)
            if _coconut_match_check_6:  #399 (line in Coconut source)
                n = _coconut_match_set_name_n  #399 (line in Coconut source)
                x = _coconut_match_set_name_x  #399 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #399 (line in Coconut source)
                seen = _coconut_match_set_name_seen  #399 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_46, _coconut.str_like_types)):  #399 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _observe_pulled:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #399 (line in Coconut source)

                return _coconut_tail_call_of(_observe_t)(n - 1 if n is not None else None, rest, (x, seen))  #399 (line in Coconut source)



        if _coconut_match_check_6 is False:  #393 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _observe_pulled:', _coconut_match_args, _coconut_match_kwargs)  #393 (line in Coconut source)




def _from_seen(seen: T.Any) -> T.List[T.Any]:  #402 (line in Coconut source)
    return (((list)(  #404 (line in Coconut source)
        unfold((lambda s: s or None), seen)))[_coconut.slice(None, None, -1)])  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_seen)  #402 (line in Coconut source)


@_coconut_tco  #409 (line in Coconut source)
def observeManyT(n: int, m: Logic[T.Any]) -> T.Any:  #409 (line in Coconut source)
    """
    observeManyT :: Monad m => Int -> LogicT m a -> m [a]
    -- the first n results
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_from_seen, _observe_t(n, asLogic(m), ()))  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observeManyT)  #409 (line in Coconut source)


@_coconut_tco  #417 (line in Coconut source)
def observeAllT(m: Logic[T.Any]) -> T.Any:  #417 (line in Coconut source)
    """
    observeAllT :: Applicative m => LogicT m a -> m [a]
    """  #420 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_from_seen, _observe_t(None, asLogic(m), ()))  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observeAllT)  #417 (line in Coconut source)


@_coconut_tco  #424 (line in Coconut source)
def runLogicT(m: Logic[T.Any], func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], end: T.Any) -> T.Any:  #424 (line in Coconut source)
    """
    runLogicT :: LogicT m a -> (a -> m r -> m r) -> m r -> m r
    -- folds the results from the right, in the monad m
    """  #428 (line in Coconut source)
    return _coconut_tail_call_of(_pull_t)(  #429 (line in Coconut source)
        _pull(asLogic(m), ()),  #430 (line in Coconut source)
        lambda x, rest: end if x is _end else func(x, (bind)(pure(()), (lambda _: runLogicT(rest, func, end)))))  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runLogicT)  #424 (line in Coconut source)


def runLogic(m: Logic[T.Any], func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], end: T.Any) -> T.Any:  #435 (line in Coconut source)
    """
    runLogic :: Logic a -> (a -> r -> r) -> r -> r
    -- folds the results from the right
    """  #439 (line in Coconut source)
    return reduce(lambda acc, x: func(x, acc), reversed(observeAll(m)), end)  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runLogic)  #435 (line in Coconut source)


def hoistLogicT(nat: _coconut.typing.Callable[[T.Any], T.Any], m: Logic[T.Any]) -> Logic[T.Any]:  #443 (line in Coconut source)
    """
    hoistLogicT :: (Monad m, Monad n) => (forall x. m x -> n x) -> LogicT m a -> LogicT n a
    -- changes the monad of the lifted actions
    """  #447 (line in Coconut source)
    return _Delay(lambda: _hoist(nat, _pull(asLogic(m), ())))  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistLogicT)  #443 (line in Coconut source)


if TYPE_CHECKING:  #451 (line in Coconut source)
    def _hoist(nat: _coconut.typing.Callable[[T.Any], T.Any], pulled: (_coconut.typing.Tuple[T.Any, Logic])) -> Logic[T.Any]:  #451 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #451 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(nat: _coconut.typing.Callable[[T.Any], T.Any], pulled: (_coconut.typing.Tuple[T.Any, Logic])) -> None:  #451 (line in Coconut source)
        if _coconut.isinstance(pulled, _coconut.tuple) and _coconut.len(pulled) == 2:  #451 (line in Coconut source)
            pass  #451 (line in Coconut source)
        else:  #451 (line in Coconut source)
            _coconut.match_must_be_total(_coconut.tuple_leftover(pulled, pulled if not _coconut.isinstance(pulled, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #451 (line in Coconut source)

else:  #451 (line in Coconut source)
    @_coconut_match_params('2 nat, pulled', {"nat": '_coconut.typing.Callable[[T.Any], T.Any]', "pulled": '(_coconut.typing.Tuple[T.Any, Logic])', "return": 'Logic[T.Any]'})  #451 (line in Coconut source)
    def _hoist(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #451 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #451 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #451 (line in Coconut source)

        if TYPE_CHECKING:  #451 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #451 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #451 (line in Coconut source)
        if not _coconut_match_check_7:  #453 (line in Coconut source)
            if TYPE_CHECKING:  #453 (line in Coconut source)
                _coconut_match_set_name_nat = _coconut_sentinel  #453 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_sentinel  #453 (line in Coconut source)
                _coconut_match_set_name_stack = _coconut_sentinel  #453 (line in Coconut source)
                nat = _coconut_sentinel  #453 (line in Coconut source)
                action = _coconut_sentinel  #453 (line in Coconut source)
                stack = _coconut_sentinel  #453 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("nat" not in _coconut_match_kwargs):  #453 (line in Coconut source)
                _coconut_match_set_name_nat = _coconut_match_args[0]  #453 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1]  #453 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list) or _coconut.isinstance(_coconut_match_temp_48, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_48) == 2):  #453 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_temp_48[0]  #453 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_49, _Lifted):  #453 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is _Lifted and _coconut.len(_coconut_match_temp_49) == 2 else _coconut_match_data_fields(_coconut_match_temp_49, _Lifted, '_Lifted', 2)  #453 (line in Coconut source)
                        if _coconut_match_temp_50 is not None:  #453 (line in Coconut source)
                            _coconut_match_set_name_action = _coconut_match_temp_50[0]  #453 (line in Coconut source)
                            _coconut_match_set_name_stack = _coconut_match_temp_50[1]  #453 (line in Coconut source)
                            if not _coconut_match_kwargs:  #453 (line in Coconut source)
                                _coconut_match_check_7 = True  #453 (line in Coconut source)
            if _coconut_match_check_7:  #453 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #453 (line in Coconut source)
                action = _coconut_match_set_name_action  #453 (line in Coconut source)
                stack = _coconut_match_set_name_stack  #453 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_48, _coconut.str_like_types)):  #453 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _hoist:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #453 (line in Coconut source)

                return _Bind(_Lift(nat(action)), lambda y: _hoist(nat, _answer(y, _Empty(), stack)))  #453 (line in Coconut source)

        if not _coconut_match_check_7:  #454 (line in Coconut source)
            if TYPE_CHECKING:  #454 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #454 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #454 (line in Coconut source)
                x = _coconut_sentinel  #454 (line in Coconut source)
            if _coconut_match_args_len == 2:  #454 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1]  #454 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_51, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_51, _coconut.list) or _coconut.isinstance(_coconut_match_temp_51, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_51) == 2):  #454 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_51[0]  #454 (line in Coconut source)
                    if not _coconut_match_kwargs:  #454 (line in Coconut source)
                        _coconut_match_check_7 = True  #454 (line in Coconut source)
            if _coconut_match_check_7:  #454 (line in Coconut source)
                x = _coconut_match_set_name_x  #454 (line in Coconut source)
                if x is _end:  #454 (line in Coconut source)
                    if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_51, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_51, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_51, _coconut.str_like_types)):  #454 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _hoist:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #454 (line in Coconut source)

                    return _Empty()  #454 (line in Coconut source)
                else:  #454 (line in Coconut source)
                    _coconut_match_check_7 = False  #454 (line in Coconut source)

        if not _coconut_match_check_7:  #455 (line in Coconut source)
            if TYPE_CHECKING:  #455 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #455 (line in Coconut source)
                _coconut_match_set_name_nat = _coconut_sentinel  #455 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #455 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #455 (line in Coconut source)
                nat = _coconut_sentinel  #455 (line in Coconut source)
                x = _coconut_sentinel  #455 (line in Coconut source)
                rest = _coconut_sentinel  #455 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("nat" not in _coconut_match_kwargs):  #455 (line in Coconut source)
                _coconut_match_set_name_nat = _coconut_match_args[0]  #455 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1]  #455 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list) or _coconut.isinstance(_coconut_match_temp_52, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_52) == 2):  #455 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_52[0]  #455 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_52[1]  #455 (line in Coconut source)
                    if not _coconut_match_kwargs:  #455 (line in Coconut source)
                        _coconut_match_check_7 = True  #455 (line in Coconut source)
            if _coconut_match_check_7:  #455 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #455 (line in Coconut source)
                x = _coconut_match_set_name_x  #455 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #455 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_52, _coconut.str_like_types)):  #455 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _hoist:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #455 (line in Coconut source)

                return _Alt(_Pure(x), hoistLogicT(nat, rest))  #455 (line in Coconut source)



        if _coconut_match_check_7 is False:  #451 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _hoist:', _coconut_match_args, _coconut_match_kwargs)  #451 (line in Coconut source)




__all__ = [  #458 (line in Coconut source)
    "Logic",  #459 (line in Coconut source)
    "asLogic",  #460 (line in Coconut source)
    "choose",  #461 (line in Coconut source)
    "delay",  #462 (line in Coconut source)
    "interleave",  #463 (line in Coconut source)
    "fairBind", "_coconut_op_U3e_U3e_U2d",  #464 (line in Coconut source)
    "msplit",  #466 (line in Coconut source)
    "ifte",  #467 (line in Coconut source)
    "once",  #468 (line in Coconut source)
    "lnot",  #469 (line in Coconut source)
    "reflect",  #470 (line in Coconut source)
    "results",  #471 (line in Coconut source)
    "observe",  #472 (line in Coconut source)
    "observeMany",  #473 (line in Coconut source)
    "observeAll",  #474 (line in Coconut source)
    "guard",  #475 (line in Coconut source)
    "LogicT",  #476 (line in Coconut source)
    "observeT",  #477 (line in Coconut source)
    "observeManyT",  #478 (line in Coconut source)
    "observeAllT",  #479 (line in Coconut source)
    "runLogicT",  #480 (line in Coconut source)
    "runLogic",  #481 (line in Coconut source)
    "hoistLogicT"]  #482 (line in Coconut source)
