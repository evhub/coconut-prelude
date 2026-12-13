#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x393d2a96

# Compiled with Coconut version 3.3.1-post_dev3
# This file was compiled from Logic.coco by the Coconut compiler; edit that file rather than this one.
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
you only ask for finitely many results (observe, observeMany). Since Python
is strict, a recursively defined search needs delay to stop it from
unfolding forever; with delay, the search runs in constant stack space
however deep it goes.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev3', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
_coconut_pop_path = False
if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
    if _coconut_cached__coconut__ is not None:
        _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_cached__coconut__
        del _coconut_sys.modules['__coconut__']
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_reiterable, _coconut_self_match_types, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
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



if TYPE_CHECKING:  #29 (line in Coconut source)
    import typing as T  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    try:  #29 (line in Coconut source)
        T = _coconut.typing  #29 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #29 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #29 (line in Coconut source)

from prelude.base.classes import asTypeOf  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.base.classes import guard  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.base.types import Just  #32 (line in Coconut source)
from prelude.base.types import nothing  #32 (line in Coconut source)
from prelude.base.types import error  #32 (line in Coconut source)


#: what _pull returns when a computation has no more results
_end: T.Any = object()  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)


class _coconut_case_data_Logic(_coconut.case_data):  #39 (line in Coconut source)
    """
    newtype Logic a
    -- a Monad, MonadPlus, MonadFail (fail is mzero), and Monoid (mappend
    --  is mplus); build one from pure, empty, choose, delay, and the
    --  functions below, and get its results with observe* or results
    --  (or toList)
    """  #46 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)

    @staticmethod  #57 (line in Coconut source)
    @_coconut_tco  #58 (line in Coconut source)
    def __pure__(x: T.Any) -> Logic:  #58 (line in Coconut source)
        return _coconut_tail_call(_Pure, x)  #58 (line in Coconut source)



    @staticmethod  #60 (line in Coconut source)
    @_coconut_tco  #61 (line in Coconut source)
    def __fail__(msg: str) -> Logic:  #61 (line in Coconut source)
        return _coconut_tail_call(_Empty)  #61 (line in Coconut source)



    @staticmethod  #63 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    def __empty__() -> Logic:  #64 (line in Coconut source)
        return _coconut_tail_call(_Empty)  #64 (line in Coconut source)



    @staticmethod  #66 (line in Coconut source)
    @_coconut_tco  #67 (line in Coconut source)
    def __mempty__() -> Logic:  #67 (line in Coconut source)
        return _coconut_tail_call(_Empty)  #67 (line in Coconut source)



    @_coconut_tco  #69 (line in Coconut source)
    def __fmap__(self, func: T.Callable[[T.Any,], T.Any]) -> Logic:  #69 (line in Coconut source)
        return _coconut_tail_call(_Bind, _this(self), _coconut_base_compose(func, (_Pure, 0, False)))  #70 (line in Coconut source)



    @_coconut_tco  #72 (line in Coconut source)
    def __bind__(self, func: T.Callable[[T.Any,], T.Any]) -> Logic:  #72 (line in Coconut source)
        return _coconut_tail_call(_Bind, _this(self), func)  #73 (line in Coconut source)



    @_coconut_tco  #75 (line in Coconut source)
    def __alt__(self, other: T.Any) -> Logic:  #75 (line in Coconut source)
        return _coconut_tail_call(_Alt, _this(self), asLogic(other))  #76 (line in Coconut source)



    @_coconut_tco  #78 (line in Coconut source)
    def __mappend__(self, other: T.Any) -> Logic:  #78 (line in Coconut source)
        return _coconut_tail_call(self.__alt__, other)  #78 (line in Coconut source)



    @_coconut_tco  #80 (line in Coconut source)
    def __toList__(self) -> T.Iterator[T.Any]:  #80 (line in Coconut source)
        return _coconut_tail_call(results, self)  #80 (line in Coconut source)



_coconut_case_data_Logic.__name__ = _coconut_case_data_Logic.__qualname__ = _coconut_py_str('Logic')  #39 (line in Coconut source)
class _Source(_coconut.typing.NamedTuple("_Source", [("make", 'T.Callable[[], T.Iterable[T.Any]]')]), _coconut_case_data_Logic, _coconut.case_data_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('make',)  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #47 (line in Coconut source)

class _Iter(_coconut.typing.NamedTuple("_Iter", [("it", 'T.Iterator[T.Any]')]), _coconut_case_data_Logic, _coconut.case_data_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('it',)  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #48 (line in Coconut source)

class _Pure(_coconut.typing.NamedTuple("_Pure", [("x", 'T.Any')]), _coconut_case_data_Logic, _coconut.case_data_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('x',)  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #49 (line in Coconut source)

class _Empty(_coconut.collections.namedtuple("_Empty", ()), _coconut_case_data_Logic, _coconut.case_data_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ()  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #50 (line in Coconut source)

class _Delay(_coconut.typing.NamedTuple("_Delay", [("thunk", 'T.Callable[[], T.Any]')]), _coconut_case_data_Logic, _coconut.case_data_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('thunk',)  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #51 (line in Coconut source)

class _Alt(_coconut.typing.NamedTuple("_Alt", [("left", 'Logic'), ("right", 'Logic')]), _coconut_case_data_Logic, _coconut.case_data_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('left', 'right')  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #52 (line in Coconut source)

class _Interleave(_coconut.typing.NamedTuple("_Interleave", [("left", 'Logic'), ("right", 'Logic')]), _coconut_case_data_Logic, _coconut.case_data_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('left', 'right')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #53 (line in Coconut source)

class _Bind(_coconut.typing.NamedTuple("_Bind", [("m", 'Logic'), ("func", 'T.Callable[[T.Any,], T.Any]')]), _coconut_case_data_Logic, _coconut.case_data_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('m', 'func')  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #54 (line in Coconut source)

class _FairBind(_coconut.typing.NamedTuple("_FairBind", [("m", 'Logic'), ("func", 'T.Callable[[T.Any,], T.Any]')]), _coconut_case_data_Logic, _coconut.case_data_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('m', 'func')  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #55 (line in Coconut source)


if TYPE_CHECKING:  #39 (line in Coconut source)
    Logic = _Source | _Iter | _Pure | _Empty | _Delay | _Alt | _Interleave | _Bind | _FairBind  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    Logic = _coconut_case_data_Logic  #39 (line in Coconut source)

_mzero: Logic = _Empty()  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)


def _this(self: T.Any) -> Logic:  #86 (line in Coconut source)
# pyright types a case data method's self as the private base class,
#  not the union of cases that the name Logic means to it
    return self  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_this)  #91 (line in Coconut source)

@_coconut_tco  #92 (line in Coconut source)
def choose(xs: T.Iterable[T.Any]) -> Logic:  #92 (line in Coconut source)
    """
    choose :: [a] -> Logic a
    -- the elements of xs as results (each run iterates over xs afresh; a
    --  one-shot iterator like count() is cached with reiterable, so that
    --  every run and branch sees all of it)
    """  #98 (line in Coconut source)
    return _coconut_tail_call(_Source, const(reiterable(xs) if iter(xs) is xs else xs))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choose)  #101 (line in Coconut source)

@_coconut_tco  #102 (line in Coconut source)
def asLogic(m: T.Any) -> Logic:  #102 (line in Coconut source)
    """
    asLogic :: Logic a -> Logic a
    -- resolves placeholders like pure(x) and empty to Logic
    """  #106 (line in Coconut source)
    return _coconut_tail_call((asTypeOf), m, _mzero)  #107 (line in Coconut source)


# The interpreter: _pull(node, stack) finds node's next result, returning
# (result, the computation of the remaining results), or (_end, _Empty())
# if there are none. It descends into the first subcomputation, pushing a
# frame that says what to do with the subcomputation's answer, then (in
# _answer) pops the frames off again. Both are tail recursive, so Coconut's
# TCO runs them as a loop, and the stack is a linked list of tuples.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asLogic)  #117 (line in Coconut source)

class _coconut_case_data__Frame(_coconut.case_data):  #118 (line in Coconut source)
    __slots__ = ()  #118 (line in Coconut source)
_coconut_case_data__Frame.__name__ = _coconut_case_data__Frame.__qualname__ = _coconut_py_str('_Frame')  #118 (line in Coconut source)
class _AltK(_coconut.typing.NamedTuple("_AltK", [("right", 'Logic')]), _coconut_case_data__Frame, _coconut.case_data_variant):  #119 (line in Coconut source)
    __slots__ = ()  #119 (line in Coconut source)
    _coconut_is_data = True  #119 (line in Coconut source)
    __match_args__ = ('right',)  #119 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #119 (line in Coconut source)
    def __eq__(self, other):  #119 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #119 (line in Coconut source)

class _InterleaveK(_coconut.typing.NamedTuple("_InterleaveK", [("right", 'Logic')]), _coconut_case_data__Frame, _coconut.case_data_variant):  #120 (line in Coconut source)
    __slots__ = ()  #120 (line in Coconut source)
    _coconut_is_data = True  #120 (line in Coconut source)
    __match_args__ = ('right',)  #120 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #120 (line in Coconut source)
    def __eq__(self, other):  #120 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #120 (line in Coconut source)
    def __hash__(self):  #120 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #120 (line in Coconut source)

class _BindK(_coconut.typing.NamedTuple("_BindK", [("func", 'T.Callable[[T.Any,], T.Any]')]), _coconut_case_data__Frame, _coconut.case_data_variant):  #121 (line in Coconut source)
    __slots__ = ()  #121 (line in Coconut source)
    _coconut_is_data = True  #121 (line in Coconut source)
    __match_args__ = ('func',)  #121 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #121 (line in Coconut source)
    def __eq__(self, other):  #121 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #121 (line in Coconut source)
    def __hash__(self):  #121 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #121 (line in Coconut source)

class _FairBindK(_coconut.typing.NamedTuple("_FairBindK", [("func", 'T.Callable[[T.Any,], T.Any]')]), _coconut_case_data__Frame, _coconut.case_data_variant):  #122 (line in Coconut source)
    __slots__ = ()  #122 (line in Coconut source)
    _coconut_is_data = True  #122 (line in Coconut source)
    __match_args__ = ('func',)  #122 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #122 (line in Coconut source)
    def __eq__(self, other):  #122 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #122 (line in Coconut source)
    def __hash__(self):  #122 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #122 (line in Coconut source)



if TYPE_CHECKING:  #118 (line in Coconut source)
    _Frame = _AltK | _InterleaveK | _BindK | _FairBindK  #118 (line in Coconut source)
else:  #118 (line in Coconut source)
    _Frame = _coconut_case_data__Frame  #118 (line in Coconut source)

_Stack = T.Tuple[T.Any, ...]  #125 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def _pull(node: Logic, stack: _Stack) -> T.Tuple[T.Any, Logic]:  #128 (line in Coconut source)
    _coconut_case_match_to_0 = node  #129 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #130 (line in Coconut source)
    if TYPE_CHECKING:  #130 (line in Coconut source)
        make = _coconut_sentinel  #130 (line in Coconut source)
    _coconut_match_temp_1 = _Source  #130 (line in Coconut source)
    _coconut_match_temp_0 = _coconut.getattr(_coconut_match_temp_1, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_1)  #130 (line in Coconut source)
    _coconut_case_match_check_0 = True  #130 (line in Coconut source)
    if _coconut_case_match_check_0:  #130 (line in Coconut source)
        _coconut_case_match_check_0 = False  #130 (line in Coconut source)
        if not _coconut_case_match_check_0:  #130 (line in Coconut source)
            _coconut_match_set_name_make = _coconut_sentinel  #130 (line in Coconut source)
            if (_coconut_match_temp_0) and (_coconut.isinstance(_coconut_case_match_to_0, _Source)) and (_coconut.len(_coconut_case_match_to_0) >= 1):  #130 (line in Coconut source)
                _coconut_match_set_name_make = _coconut_case_match_to_0[0]  #130 (line in Coconut source)
                _coconut_match_temp_2 = _coconut.len(_coconut_case_match_to_0) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 1  #130 (line in Coconut source)
                if _coconut_match_temp_2:  #130 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #130 (line in Coconut source)
            if _coconut_case_match_check_0:  #130 (line in Coconut source)
                if _coconut_match_set_name_make is not _coconut_sentinel:  #130 (line in Coconut source)
                    make = _coconut_match_set_name_make  #130 (line in Coconut source)

        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #130 (line in Coconut source)
            if (not _coconut_match_temp_0) and (_coconut.isinstance(_coconut_case_match_to_0, _Source)):  #130 (line in Coconut source)
                _coconut_case_match_check_0 = True  #130 (line in Coconut source)
            if _coconut_case_match_check_0:  #130 (line in Coconut source)
                _coconut_case_match_check_0 = False  #130 (line in Coconut source)
                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #130 (line in Coconut source)
                    _coconut_match_set_name_make = _coconut_sentinel  #130 (line in Coconut source)
                    if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #130 (line in Coconut source)
                        _coconut_match_set_name_make = _coconut_case_match_to_0  #130 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #130 (line in Coconut source)
                    if _coconut_case_match_check_0:  #130 (line in Coconut source)
                        if _coconut_match_set_name_make is not _coconut_sentinel:  #130 (line in Coconut source)
                            make = _coconut_match_set_name_make  #130 (line in Coconut source)

                if not _coconut_case_match_check_0:  #130 (line in Coconut source)
                    _coconut_match_set_name_make = _coconut_sentinel  #130 (line in Coconut source)
                    if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #130 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut.getattr(_Source, '__match_args__', ())  # type: _coconut.typing.Any  #130 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_3, _coconut.tuple):  #130 (line in Coconut source)
                            raise _coconut.TypeError("_Source.__match_args__ must be a tuple")  #130 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_3) < 1:  #130 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Source' only supports %s)" % (_coconut.len(_coconut_match_temp_3),))  #130 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_3[0], _coconut_sentinel)  #130 (line in Coconut source)
                        if _coconut_match_temp_4 is not _coconut_sentinel:  #130 (line in Coconut source)
                            _coconut_match_set_name_make = _coconut_match_temp_4  #130 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #130 (line in Coconut source)
                    if _coconut_case_match_check_0:  #130 (line in Coconut source)
                        if _coconut_match_set_name_make is not _coconut_sentinel:  #130 (line in Coconut source)
                            make = _coconut_match_set_name_make  #130 (line in Coconut source)




    if _coconut_case_match_check_0 is True:  #130 (line in Coconut source)
        return _coconut_tail_call(_pull, _Iter(iter(make())), stack)  #131 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #132 (line in Coconut source)
        if TYPE_CHECKING:  #132 (line in Coconut source)
            it = _coconut_sentinel  #132 (line in Coconut source)
        _coconut_match_temp_6 = _Iter  #132 (line in Coconut source)
        _coconut_match_temp_5 = _coconut.getattr(_coconut_match_temp_6, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_6)  #132 (line in Coconut source)
        _coconut_case_match_check_0 = True  #132 (line in Coconut source)
        if _coconut_case_match_check_0:  #132 (line in Coconut source)
            _coconut_case_match_check_0 = False  #132 (line in Coconut source)
            if not _coconut_case_match_check_0:  #132 (line in Coconut source)
                _coconut_match_set_name_it = _coconut_sentinel  #132 (line in Coconut source)
                if (_coconut_match_temp_5) and (_coconut.isinstance(_coconut_case_match_to_0, _Iter)) and (_coconut.len(_coconut_case_match_to_0) >= 1):  #132 (line in Coconut source)
                    _coconut_match_set_name_it = _coconut_case_match_to_0[0]  #132 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut.len(_coconut_case_match_to_0) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 1  #132 (line in Coconut source)
                    if _coconut_match_temp_7:  #132 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #132 (line in Coconut source)
                if _coconut_case_match_check_0:  #132 (line in Coconut source)
                    if _coconut_match_set_name_it is not _coconut_sentinel:  #132 (line in Coconut source)
                        it = _coconut_match_set_name_it  #132 (line in Coconut source)

            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #132 (line in Coconut source)
                if (not _coconut_match_temp_5) and (_coconut.isinstance(_coconut_case_match_to_0, _Iter)):  #132 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #132 (line in Coconut source)
                if _coconut_case_match_check_0:  #132 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #132 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #132 (line in Coconut source)
                        _coconut_match_set_name_it = _coconut_sentinel  #132 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #132 (line in Coconut source)
                            _coconut_match_set_name_it = _coconut_case_match_to_0  #132 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #132 (line in Coconut source)
                        if _coconut_case_match_check_0:  #132 (line in Coconut source)
                            if _coconut_match_set_name_it is not _coconut_sentinel:  #132 (line in Coconut source)
                                it = _coconut_match_set_name_it  #132 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #132 (line in Coconut source)
                        _coconut_match_set_name_it = _coconut_sentinel  #132 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #132 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut.getattr(_Iter, '__match_args__', ())  # type: _coconut.typing.Any  #132 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_8, _coconut.tuple):  #132 (line in Coconut source)
                                raise _coconut.TypeError("_Iter.__match_args__ must be a tuple")  #132 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_8) < 1:  #132 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Iter' only supports %s)" % (_coconut.len(_coconut_match_temp_8),))  #132 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_8[0], _coconut_sentinel)  #132 (line in Coconut source)
                            if _coconut_match_temp_9 is not _coconut_sentinel:  #132 (line in Coconut source)
                                _coconut_match_set_name_it = _coconut_match_temp_9  #132 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #132 (line in Coconut source)
                        if _coconut_case_match_check_0:  #132 (line in Coconut source)
                            if _coconut_match_set_name_it is not _coconut_sentinel:  #132 (line in Coconut source)
                                it = _coconut_match_set_name_it  #132 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #132 (line in Coconut source)
            y = next(it, _end)  #133 (line in Coconut source)
            return _coconut_tail_call(_answer, y, _Empty() if y is _end else node, stack)  #134 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #135 (line in Coconut source)
        if TYPE_CHECKING:  #135 (line in Coconut source)
            x = _coconut_sentinel  #135 (line in Coconut source)
        _coconut_match_temp_11 = _Pure  #135 (line in Coconut source)
        _coconut_match_temp_10 = _coconut.getattr(_coconut_match_temp_11, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_11)  #135 (line in Coconut source)
        _coconut_case_match_check_0 = True  #135 (line in Coconut source)
        if _coconut_case_match_check_0:  #135 (line in Coconut source)
            _coconut_case_match_check_0 = False  #135 (line in Coconut source)
            if not _coconut_case_match_check_0:  #135 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #135 (line in Coconut source)
                if (_coconut_match_temp_10) and (_coconut.isinstance(_coconut_case_match_to_0, _Pure)) and (_coconut.len(_coconut_case_match_to_0) >= 1):  #135 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_case_match_to_0[0]  #135 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut.len(_coconut_case_match_to_0) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 1  #135 (line in Coconut source)
                    if _coconut_match_temp_12:  #135 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #135 (line in Coconut source)
                if _coconut_case_match_check_0:  #135 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #135 (line in Coconut source)
                        x = _coconut_match_set_name_x  #135 (line in Coconut source)

            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #135 (line in Coconut source)
                if (not _coconut_match_temp_10) and (_coconut.isinstance(_coconut_case_match_to_0, _Pure)):  #135 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #135 (line in Coconut source)
                if _coconut_case_match_check_0:  #135 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #135 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #135 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #135 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #135 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_case_match_to_0  #135 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #135 (line in Coconut source)
                        if _coconut_case_match_check_0:  #135 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #135 (line in Coconut source)
                                x = _coconut_match_set_name_x  #135 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #135 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #135 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #135 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut.getattr(_Pure, '__match_args__', ())  # type: _coconut.typing.Any  #135 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_13, _coconut.tuple):  #135 (line in Coconut source)
                                raise _coconut.TypeError("_Pure.__match_args__ must be a tuple")  #135 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_13) < 1:  #135 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Pure' only supports %s)" % (_coconut.len(_coconut_match_temp_13),))  #135 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_13[0], _coconut_sentinel)  #135 (line in Coconut source)
                            if _coconut_match_temp_14 is not _coconut_sentinel:  #135 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_14  #135 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #135 (line in Coconut source)
                        if _coconut_case_match_check_0:  #135 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #135 (line in Coconut source)
                                x = _coconut_match_set_name_x  #135 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #135 (line in Coconut source)
            return _coconut_tail_call(_answer, x, _Empty(), stack)  #136 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #137 (line in Coconut source)
        _coconut_match_temp_16 = _Empty  #137 (line in Coconut source)
        _coconut_match_temp_15 = _coconut.getattr(_coconut_match_temp_16, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_16)  #137 (line in Coconut source)
        _coconut_case_match_check_0 = True  #137 (line in Coconut source)
        if _coconut_case_match_check_0:  #137 (line in Coconut source)
            _coconut_case_match_check_0 = False  #137 (line in Coconut source)
            if not _coconut_case_match_check_0:  #137 (line in Coconut source)
                if (_coconut_match_temp_15) and (_coconut.isinstance(_coconut_case_match_to_0, _Empty)):  #137 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut.len(_coconut_case_match_to_0) <= _coconut.max(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 0  #137 (line in Coconut source)
                    if _coconut_match_temp_17:  #137 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #137 (line in Coconut source)

            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #137 (line in Coconut source)
                if (not _coconut_match_temp_15) and (_coconut.isinstance(_coconut_case_match_to_0, _Empty)):  #137 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #137 (line in Coconut source)
                if _coconut_case_match_check_0:  #137 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #137 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #137 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #137 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #137 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #137 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #137 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut.getattr(_Empty, '__match_args__', ())  # type: _coconut.typing.Any  #137 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_18, _coconut.tuple):  #137 (line in Coconut source)
                                raise _coconut.TypeError("_Empty.__match_args__ must be a tuple")  #137 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_18) < 0:  #137 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 0; '_Empty' only supports %s)" % (_coconut.len(_coconut_match_temp_18),))  #137 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #137 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #137 (line in Coconut source)
            return _coconut_tail_call(_answer, _end, node, stack)  #138 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #139 (line in Coconut source)
        if TYPE_CHECKING:  #139 (line in Coconut source)
            thunk = _coconut_sentinel  #139 (line in Coconut source)
        _coconut_match_temp_20 = _Delay  #139 (line in Coconut source)
        _coconut_match_temp_19 = _coconut.getattr(_coconut_match_temp_20, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_20)  #139 (line in Coconut source)
        _coconut_case_match_check_0 = True  #139 (line in Coconut source)
        if _coconut_case_match_check_0:  #139 (line in Coconut source)
            _coconut_case_match_check_0 = False  #139 (line in Coconut source)
            if not _coconut_case_match_check_0:  #139 (line in Coconut source)
                _coconut_match_set_name_thunk = _coconut_sentinel  #139 (line in Coconut source)
                if (_coconut_match_temp_19) and (_coconut.isinstance(_coconut_case_match_to_0, _Delay)) and (_coconut.len(_coconut_case_match_to_0) >= 1):  #139 (line in Coconut source)
                    _coconut_match_set_name_thunk = _coconut_case_match_to_0[0]  #139 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut.len(_coconut_case_match_to_0) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 1  #139 (line in Coconut source)
                    if _coconut_match_temp_21:  #139 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #139 (line in Coconut source)
                if _coconut_case_match_check_0:  #139 (line in Coconut source)
                    if _coconut_match_set_name_thunk is not _coconut_sentinel:  #139 (line in Coconut source)
                        thunk = _coconut_match_set_name_thunk  #139 (line in Coconut source)

            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #139 (line in Coconut source)
                if (not _coconut_match_temp_19) and (_coconut.isinstance(_coconut_case_match_to_0, _Delay)):  #139 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #139 (line in Coconut source)
                if _coconut_case_match_check_0:  #139 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #139 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #139 (line in Coconut source)
                        _coconut_match_set_name_thunk = _coconut_sentinel  #139 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #139 (line in Coconut source)
                            _coconut_match_set_name_thunk = _coconut_case_match_to_0  #139 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #139 (line in Coconut source)
                        if _coconut_case_match_check_0:  #139 (line in Coconut source)
                            if _coconut_match_set_name_thunk is not _coconut_sentinel:  #139 (line in Coconut source)
                                thunk = _coconut_match_set_name_thunk  #139 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #139 (line in Coconut source)
                        _coconut_match_set_name_thunk = _coconut_sentinel  #139 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #139 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut.getattr(_Delay, '__match_args__', ())  # type: _coconut.typing.Any  #139 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_22, _coconut.tuple):  #139 (line in Coconut source)
                                raise _coconut.TypeError("_Delay.__match_args__ must be a tuple")  #139 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_22) < 1:  #139 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Delay' only supports %s)" % (_coconut.len(_coconut_match_temp_22),))  #139 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_22[0], _coconut_sentinel)  #139 (line in Coconut source)
                            if _coconut_match_temp_23 is not _coconut_sentinel:  #139 (line in Coconut source)
                                _coconut_match_set_name_thunk = _coconut_match_temp_23  #139 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #139 (line in Coconut source)
                        if _coconut_case_match_check_0:  #139 (line in Coconut source)
                            if _coconut_match_set_name_thunk is not _coconut_sentinel:  #139 (line in Coconut source)
                                thunk = _coconut_match_set_name_thunk  #139 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #139 (line in Coconut source)
            return _coconut_tail_call(_pull, asLogic(thunk()), stack)  #140 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #141 (line in Coconut source)
        if TYPE_CHECKING:  #141 (line in Coconut source)
            left = _coconut_sentinel  #141 (line in Coconut source)
            right = _coconut_sentinel  #141 (line in Coconut source)
        _coconut_match_temp_25 = _Alt  #141 (line in Coconut source)
        _coconut_match_temp_24 = _coconut.getattr(_coconut_match_temp_25, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_25)  #141 (line in Coconut source)
        _coconut_case_match_check_0 = True  #141 (line in Coconut source)
        if _coconut_case_match_check_0:  #141 (line in Coconut source)
            _coconut_case_match_check_0 = False  #141 (line in Coconut source)
            if not _coconut_case_match_check_0:  #141 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #141 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #141 (line in Coconut source)
                if (_coconut_match_temp_24) and (_coconut.isinstance(_coconut_case_match_to_0, _Alt)) and (_coconut.len(_coconut_case_match_to_0) >= 2):  #141 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_case_match_to_0[0]  #141 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_case_match_to_0[1]  #141 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut.len(_coconut_case_match_to_0) <= _coconut.max(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 2  #141 (line in Coconut source)
                    if _coconut_match_temp_26:  #141 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #141 (line in Coconut source)
                if _coconut_case_match_check_0:  #141 (line in Coconut source)
                    if _coconut_match_set_name_left is not _coconut_sentinel:  #141 (line in Coconut source)
                        left = _coconut_match_set_name_left  #141 (line in Coconut source)
                    if _coconut_match_set_name_right is not _coconut_sentinel:  #141 (line in Coconut source)
                        right = _coconut_match_set_name_right  #141 (line in Coconut source)

            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #141 (line in Coconut source)
                if (not _coconut_match_temp_24) and (_coconut.isinstance(_coconut_case_match_to_0, _Alt)):  #141 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #141 (line in Coconut source)
                if _coconut_case_match_check_0:  #141 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #141 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #141 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #141 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Alt' only supports 1)")  #141 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #141 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #141 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_sentinel  #141 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_sentinel  #141 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #141 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut.getattr(_Alt, '__match_args__', ())  # type: _coconut.typing.Any  #141 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_27, _coconut.tuple):  #141 (line in Coconut source)
                                raise _coconut.TypeError("_Alt.__match_args__ must be a tuple")  #141 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_27) < 2:  #141 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Alt' only supports %s)" % (_coconut.len(_coconut_match_temp_27),))  #141 (line in Coconut source)
                            _coconut_match_temp_28 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_27[0], _coconut_sentinel)  #141 (line in Coconut source)
                            _coconut_match_temp_29 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_27[1], _coconut_sentinel)  #141 (line in Coconut source)
                            if (_coconut_match_temp_28 is not _coconut_sentinel) and (_coconut_match_temp_29 is not _coconut_sentinel):  #141 (line in Coconut source)
                                _coconut_match_set_name_left = _coconut_match_temp_28  #141 (line in Coconut source)
                                _coconut_match_set_name_right = _coconut_match_temp_29  #141 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #141 (line in Coconut source)
                        if _coconut_case_match_check_0:  #141 (line in Coconut source)
                            if _coconut_match_set_name_left is not _coconut_sentinel:  #141 (line in Coconut source)
                                left = _coconut_match_set_name_left  #141 (line in Coconut source)
                            if _coconut_match_set_name_right is not _coconut_sentinel:  #141 (line in Coconut source)
                                right = _coconut_match_set_name_right  #141 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #141 (line in Coconut source)
            return _coconut_tail_call(_pull, left, (_AltK(right), stack))  #142 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #143 (line in Coconut source)
        if TYPE_CHECKING:  #143 (line in Coconut source)
            first = _coconut_sentinel  #143 (line in Coconut source)
            second = _coconut_sentinel  #143 (line in Coconut source)
        _coconut_match_temp_31 = _Interleave  #143 (line in Coconut source)
        _coconut_match_temp_30 = _coconut.getattr(_coconut_match_temp_31, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_31)  #143 (line in Coconut source)
        _coconut_case_match_check_0 = True  #143 (line in Coconut source)
        if _coconut_case_match_check_0:  #143 (line in Coconut source)
            _coconut_case_match_check_0 = False  #143 (line in Coconut source)
            if not _coconut_case_match_check_0:  #143 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_sentinel  #143 (line in Coconut source)
                _coconut_match_set_name_second = _coconut_sentinel  #143 (line in Coconut source)
                if (_coconut_match_temp_30) and (_coconut.isinstance(_coconut_case_match_to_0, _Interleave)) and (_coconut.len(_coconut_case_match_to_0) >= 2):  #143 (line in Coconut source)
                    _coconut_match_set_name_first = _coconut_case_match_to_0[0]  #143 (line in Coconut source)
                    _coconut_match_set_name_second = _coconut_case_match_to_0[1]  #143 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut.len(_coconut_case_match_to_0) <= _coconut.max(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 2  #143 (line in Coconut source)
                    if _coconut_match_temp_32:  #143 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #143 (line in Coconut source)
                if _coconut_case_match_check_0:  #143 (line in Coconut source)
                    if _coconut_match_set_name_first is not _coconut_sentinel:  #143 (line in Coconut source)
                        first = _coconut_match_set_name_first  #143 (line in Coconut source)
                    if _coconut_match_set_name_second is not _coconut_sentinel:  #143 (line in Coconut source)
                        second = _coconut_match_set_name_second  #143 (line in Coconut source)

            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #143 (line in Coconut source)
                if (not _coconut_match_temp_30) and (_coconut.isinstance(_coconut_case_match_to_0, _Interleave)):  #143 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #143 (line in Coconut source)
                if _coconut_case_match_check_0:  #143 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #143 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #143 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #143 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Interleave' only supports 1)")  #143 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #143 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #143 (line in Coconut source)
                        _coconut_match_set_name_first = _coconut_sentinel  #143 (line in Coconut source)
                        _coconut_match_set_name_second = _coconut_sentinel  #143 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #143 (line in Coconut source)
                            _coconut_match_temp_33 = _coconut.getattr(_Interleave, '__match_args__', ())  # type: _coconut.typing.Any  #143 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_33, _coconut.tuple):  #143 (line in Coconut source)
                                raise _coconut.TypeError("_Interleave.__match_args__ must be a tuple")  #143 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_33) < 2:  #143 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Interleave' only supports %s)" % (_coconut.len(_coconut_match_temp_33),))  #143 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_33[0], _coconut_sentinel)  #143 (line in Coconut source)
                            _coconut_match_temp_35 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_33[1], _coconut_sentinel)  #143 (line in Coconut source)
                            if (_coconut_match_temp_34 is not _coconut_sentinel) and (_coconut_match_temp_35 is not _coconut_sentinel):  #143 (line in Coconut source)
                                _coconut_match_set_name_first = _coconut_match_temp_34  #143 (line in Coconut source)
                                _coconut_match_set_name_second = _coconut_match_temp_35  #143 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #143 (line in Coconut source)
                        if _coconut_case_match_check_0:  #143 (line in Coconut source)
                            if _coconut_match_set_name_first is not _coconut_sentinel:  #143 (line in Coconut source)
                                first = _coconut_match_set_name_first  #143 (line in Coconut source)
                            if _coconut_match_set_name_second is not _coconut_sentinel:  #143 (line in Coconut source)
                                second = _coconut_match_set_name_second  #143 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #143 (line in Coconut source)
            return _coconut_tail_call(_pull, first, (_InterleaveK(second), stack))  #144 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #145 (line in Coconut source)
        if TYPE_CHECKING:  #145 (line in Coconut source)
            m = _coconut_sentinel  #145 (line in Coconut source)
            func = _coconut_sentinel  #145 (line in Coconut source)
        _coconut_match_temp_37 = _Bind  #145 (line in Coconut source)
        _coconut_match_temp_36 = _coconut.getattr(_coconut_match_temp_37, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_37)  #145 (line in Coconut source)
        _coconut_case_match_check_0 = True  #145 (line in Coconut source)
        if _coconut_case_match_check_0:  #145 (line in Coconut source)
            _coconut_case_match_check_0 = False  #145 (line in Coconut source)
            if not _coconut_case_match_check_0:  #145 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #145 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #145 (line in Coconut source)
                if (_coconut_match_temp_36) and (_coconut.isinstance(_coconut_case_match_to_0, _Bind)) and (_coconut.len(_coconut_case_match_to_0) >= 2):  #145 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_case_match_to_0[0]  #145 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_case_match_to_0[1]  #145 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut.len(_coconut_case_match_to_0) <= _coconut.max(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 2  #145 (line in Coconut source)
                    if _coconut_match_temp_38:  #145 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #145 (line in Coconut source)
                if _coconut_case_match_check_0:  #145 (line in Coconut source)
                    if _coconut_match_set_name_m is not _coconut_sentinel:  #145 (line in Coconut source)
                        m = _coconut_match_set_name_m  #145 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #145 (line in Coconut source)
                        func = _coconut_match_set_name_func  #145 (line in Coconut source)

            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #145 (line in Coconut source)
                if (not _coconut_match_temp_36) and (_coconut.isinstance(_coconut_case_match_to_0, _Bind)):  #145 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #145 (line in Coconut source)
                if _coconut_case_match_check_0:  #145 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #145 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #145 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #145 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Bind' only supports 1)")  #145 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #145 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #145 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_sentinel  #145 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_sentinel  #145 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #145 (line in Coconut source)
                            _coconut_match_temp_39 = _coconut.getattr(_Bind, '__match_args__', ())  # type: _coconut.typing.Any  #145 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_39, _coconut.tuple):  #145 (line in Coconut source)
                                raise _coconut.TypeError("_Bind.__match_args__ must be a tuple")  #145 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_39) < 2:  #145 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Bind' only supports %s)" % (_coconut.len(_coconut_match_temp_39),))  #145 (line in Coconut source)
                            _coconut_match_temp_40 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_39[0], _coconut_sentinel)  #145 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_39[1], _coconut_sentinel)  #145 (line in Coconut source)
                            if (_coconut_match_temp_40 is not _coconut_sentinel) and (_coconut_match_temp_41 is not _coconut_sentinel):  #145 (line in Coconut source)
                                _coconut_match_set_name_m = _coconut_match_temp_40  #145 (line in Coconut source)
                                _coconut_match_set_name_func = _coconut_match_temp_41  #145 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #145 (line in Coconut source)
                        if _coconut_case_match_check_0:  #145 (line in Coconut source)
                            if _coconut_match_set_name_m is not _coconut_sentinel:  #145 (line in Coconut source)
                                m = _coconut_match_set_name_m  #145 (line in Coconut source)
                            if _coconut_match_set_name_func is not _coconut_sentinel:  #145 (line in Coconut source)
                                func = _coconut_match_set_name_func  #145 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #145 (line in Coconut source)
            return _coconut_tail_call(_pull, m, (_BindK(func), stack))  #146 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #147 (line in Coconut source)
        if TYPE_CHECKING:  #147 (line in Coconut source)
            fair_m = _coconut_sentinel  #147 (line in Coconut source)
            fair_func = _coconut_sentinel  #147 (line in Coconut source)
        _coconut_match_temp_43 = _FairBind  #147 (line in Coconut source)
        _coconut_match_temp_42 = _coconut.getattr(_coconut_match_temp_43, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_43)  #147 (line in Coconut source)
        _coconut_case_match_check_0 = True  #147 (line in Coconut source)
        if _coconut_case_match_check_0:  #147 (line in Coconut source)
            _coconut_case_match_check_0 = False  #147 (line in Coconut source)
            if not _coconut_case_match_check_0:  #147 (line in Coconut source)
                _coconut_match_set_name_fair_m = _coconut_sentinel  #147 (line in Coconut source)
                _coconut_match_set_name_fair_func = _coconut_sentinel  #147 (line in Coconut source)
                if (_coconut_match_temp_42) and (_coconut.isinstance(_coconut_case_match_to_0, _FairBind)) and (_coconut.len(_coconut_case_match_to_0) >= 2):  #147 (line in Coconut source)
                    _coconut_match_set_name_fair_m = _coconut_case_match_to_0[0]  #147 (line in Coconut source)
                    _coconut_match_set_name_fair_func = _coconut_case_match_to_0[1]  #147 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut.len(_coconut_case_match_to_0) <= _coconut.max(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 2  #147 (line in Coconut source)
                    if _coconut_match_temp_44:  #147 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #147 (line in Coconut source)
                if _coconut_case_match_check_0:  #147 (line in Coconut source)
                    if _coconut_match_set_name_fair_m is not _coconut_sentinel:  #147 (line in Coconut source)
                        fair_m = _coconut_match_set_name_fair_m  #147 (line in Coconut source)
                    if _coconut_match_set_name_fair_func is not _coconut_sentinel:  #147 (line in Coconut source)
                        fair_func = _coconut_match_set_name_fair_func  #147 (line in Coconut source)

            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #147 (line in Coconut source)
                if (not _coconut_match_temp_42) and (_coconut.isinstance(_coconut_case_match_to_0, _FairBind)):  #147 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #147 (line in Coconut source)
                if _coconut_case_match_check_0:  #147 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #147 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #147 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #147 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_FairBind' only supports 1)")  #147 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #147 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #147 (line in Coconut source)
                        _coconut_match_set_name_fair_m = _coconut_sentinel  #147 (line in Coconut source)
                        _coconut_match_set_name_fair_func = _coconut_sentinel  #147 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #147 (line in Coconut source)
                            _coconut_match_temp_45 = _coconut.getattr(_FairBind, '__match_args__', ())  # type: _coconut.typing.Any  #147 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_45, _coconut.tuple):  #147 (line in Coconut source)
                                raise _coconut.TypeError("_FairBind.__match_args__ must be a tuple")  #147 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_45) < 2:  #147 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_FairBind' only supports %s)" % (_coconut.len(_coconut_match_temp_45),))  #147 (line in Coconut source)
                            _coconut_match_temp_46 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_45[0], _coconut_sentinel)  #147 (line in Coconut source)
                            _coconut_match_temp_47 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_45[1], _coconut_sentinel)  #147 (line in Coconut source)
                            if (_coconut_match_temp_46 is not _coconut_sentinel) and (_coconut_match_temp_47 is not _coconut_sentinel):  #147 (line in Coconut source)
                                _coconut_match_set_name_fair_m = _coconut_match_temp_46  #147 (line in Coconut source)
                                _coconut_match_set_name_fair_func = _coconut_match_temp_47  #147 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #147 (line in Coconut source)
                        if _coconut_case_match_check_0:  #147 (line in Coconut source)
                            if _coconut_match_set_name_fair_m is not _coconut_sentinel:  #147 (line in Coconut source)
                                fair_m = _coconut_match_set_name_fair_m  #147 (line in Coconut source)
                            if _coconut_match_set_name_fair_func is not _coconut_sentinel:  #147 (line in Coconut source)
                                fair_func = _coconut_match_set_name_fair_func  #147 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #147 (line in Coconut source)
            return _coconut_tail_call(_pull, fair_m, (_FairBindK(fair_func), stack))  #148 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #129 (line in Coconut source)
        if TYPE_CHECKING:  #129 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Source):  #129 (line in Coconut source)
                _coconut.match_already_handled()  #129 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _Iter):  #129 (line in Coconut source)
                _coconut.match_already_handled()  #129 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _Pure):  #129 (line in Coconut source)
                _coconut.match_already_handled()  #129 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _Empty):  #129 (line in Coconut source)
                _coconut.match_already_handled()  #129 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _Delay):  #129 (line in Coconut source)
                _coconut.match_already_handled()  #129 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _Alt):  #129 (line in Coconut source)
                _coconut.match_already_handled()  #129 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _Interleave):  #129 (line in Coconut source)
                _coconut.match_already_handled()  #129 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _Bind):  #129 (line in Coconut source)
                _coconut.match_already_handled()  #129 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _FairBind):  #129 (line in Coconut source)
                _coconut.match_already_handled()  #129 (line in Coconut source)
            else:  #129 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #129 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #129 (line in Coconut source)

    raise TypeError("not a Logic computation: {_coconut_format_0!r}".format(_coconut_format_0=(node)))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pull)  #151 (line in Coconut source)

@_coconut_tco  #152 (line in Coconut source)
def _answer(x: T.Any, rest: Logic, stack: _Stack) -> T.Tuple[T.Any, Logic]:  #152 (line in Coconut source)
    if not stack:  #153 (line in Coconut source)
        return (x, rest)  #154 (line in Coconut source)
    frame, above = stack  #155 (line in Coconut source)
    if x is _end:  #156 (line in Coconut source)
# an exhausted left side of <|> or interleave leaves the right side;
#  an exhausted m leaves m >>= f with nothing
        _coconut_case_match_to_1 = frame  #159 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #160 (line in Coconut source)
        if TYPE_CHECKING:  #160 (line in Coconut source)
            right = _coconut_sentinel  #160 (line in Coconut source)
        _coconut_match_temp_49 = _AltK  #160 (line in Coconut source)
        _coconut_match_temp_48 = _coconut.getattr(_coconut_match_temp_49, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_49)  #160 (line in Coconut source)
        _coconut_case_match_check_1 = True  #160 (line in Coconut source)
        if _coconut_case_match_check_1:  #160 (line in Coconut source)
            _coconut_case_match_check_1 = False  #160 (line in Coconut source)
            if not _coconut_case_match_check_1:  #160 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #160 (line in Coconut source)
                if (_coconut_match_temp_48) and (_coconut.isinstance(_coconut_case_match_to_1, _AltK)) and (_coconut.len(_coconut_case_match_to_1) >= 1):  #160 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_case_match_to_1[0]  #160 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut.len(_coconut_case_match_to_1) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_case_match_to_1[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_case_match_to_1) == 1  #160 (line in Coconut source)
                    if _coconut_match_temp_50:  #160 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #160 (line in Coconut source)
                if _coconut_case_match_check_1:  #160 (line in Coconut source)
                    if _coconut_match_set_name_right is not _coconut_sentinel:  #160 (line in Coconut source)
                        right = _coconut_match_set_name_right  #160 (line in Coconut source)

            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #160 (line in Coconut source)
                if (not _coconut_match_temp_48) and (_coconut.isinstance(_coconut_case_match_to_1, _AltK)):  #160 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #160 (line in Coconut source)
                if _coconut_case_match_check_1:  #160 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #160 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #160 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_sentinel  #160 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_1) in _coconut_self_match_types:  #160 (line in Coconut source)
                            _coconut_match_set_name_right = _coconut_case_match_to_1  #160 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #160 (line in Coconut source)
                        if _coconut_case_match_check_1:  #160 (line in Coconut source)
                            if _coconut_match_set_name_right is not _coconut_sentinel:  #160 (line in Coconut source)
                                right = _coconut_match_set_name_right  #160 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #160 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_sentinel  #160 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_1) in _coconut_self_match_types:  #160 (line in Coconut source)
                            _coconut_match_temp_51 = _coconut.getattr(_AltK, '__match_args__', ())  # type: _coconut.typing.Any  #160 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_51, _coconut.tuple):  #160 (line in Coconut source)
                                raise _coconut.TypeError("_AltK.__match_args__ must be a tuple")  #160 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_51) < 1:  #160 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_AltK' only supports %s)" % (_coconut.len(_coconut_match_temp_51),))  #160 (line in Coconut source)
                            _coconut_match_temp_52 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_51[0], _coconut_sentinel)  #160 (line in Coconut source)
                            if _coconut_match_temp_52 is not _coconut_sentinel:  #160 (line in Coconut source)
                                _coconut_match_set_name_right = _coconut_match_temp_52  #160 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #160 (line in Coconut source)
                        if _coconut_case_match_check_1:  #160 (line in Coconut source)
                            if _coconut_match_set_name_right is not _coconut_sentinel:  #160 (line in Coconut source)
                                right = _coconut_match_set_name_right  #160 (line in Coconut source)




        if _coconut_case_match_check_1 is True:  #160 (line in Coconut source)
            return _coconut_tail_call(_pull, right, above)  #161 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                second = _coconut_sentinel  #162 (line in Coconut source)
            _coconut_match_temp_54 = _InterleaveK  #162 (line in Coconut source)
            _coconut_match_temp_53 = _coconut.getattr(_coconut_match_temp_54, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_54, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_54)  #162 (line in Coconut source)
            _coconut_case_match_check_1 = True  #162 (line in Coconut source)
            if _coconut_case_match_check_1:  #162 (line in Coconut source)
                _coconut_case_match_check_1 = False  #162 (line in Coconut source)
                if not _coconut_case_match_check_1:  #162 (line in Coconut source)
                    _coconut_match_set_name_second = _coconut_sentinel  #162 (line in Coconut source)
                    if (_coconut_match_temp_53) and (_coconut.isinstance(_coconut_case_match_to_1, _InterleaveK)) and (_coconut.len(_coconut_case_match_to_1) >= 1):  #162 (line in Coconut source)
                        _coconut_match_set_name_second = _coconut_case_match_to_1[0]  #162 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut.len(_coconut_case_match_to_1) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_case_match_to_1[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_case_match_to_1) == 1  #162 (line in Coconut source)
                        if _coconut_match_temp_55:  #162 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #162 (line in Coconut source)
                    if _coconut_case_match_check_1:  #162 (line in Coconut source)
                        if _coconut_match_set_name_second is not _coconut_sentinel:  #162 (line in Coconut source)
                            second = _coconut_match_set_name_second  #162 (line in Coconut source)

                if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #162 (line in Coconut source)
                    if (not _coconut_match_temp_53) and (_coconut.isinstance(_coconut_case_match_to_1, _InterleaveK)):  #162 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #162 (line in Coconut source)
                    if _coconut_case_match_check_1:  #162 (line in Coconut source)
                        _coconut_case_match_check_1 = False  #162 (line in Coconut source)
                        if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #162 (line in Coconut source)
                            _coconut_match_set_name_second = _coconut_sentinel  #162 (line in Coconut source)
                            if _coconut_type(_coconut_case_match_to_1) in _coconut_self_match_types:  #162 (line in Coconut source)
                                _coconut_match_set_name_second = _coconut_case_match_to_1  #162 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #162 (line in Coconut source)
                            if _coconut_case_match_check_1:  #162 (line in Coconut source)
                                if _coconut_match_set_name_second is not _coconut_sentinel:  #162 (line in Coconut source)
                                    second = _coconut_match_set_name_second  #162 (line in Coconut source)

                        if not _coconut_case_match_check_1:  #162 (line in Coconut source)
                            _coconut_match_set_name_second = _coconut_sentinel  #162 (line in Coconut source)
                            if not _coconut_type(_coconut_case_match_to_1) in _coconut_self_match_types:  #162 (line in Coconut source)
                                _coconut_match_temp_56 = _coconut.getattr(_InterleaveK, '__match_args__', ())  # type: _coconut.typing.Any  #162 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_56, _coconut.tuple):  #162 (line in Coconut source)
                                    raise _coconut.TypeError("_InterleaveK.__match_args__ must be a tuple")  #162 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_56) < 1:  #162 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_InterleaveK' only supports %s)" % (_coconut.len(_coconut_match_temp_56),))  #162 (line in Coconut source)
                                _coconut_match_temp_57 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_56[0], _coconut_sentinel)  #162 (line in Coconut source)
                                if _coconut_match_temp_57 is not _coconut_sentinel:  #162 (line in Coconut source)
                                    _coconut_match_set_name_second = _coconut_match_temp_57  #162 (line in Coconut source)
                                    _coconut_case_match_check_1 = True  #162 (line in Coconut source)
                            if _coconut_case_match_check_1:  #162 (line in Coconut source)
                                if _coconut_match_set_name_second is not _coconut_sentinel:  #162 (line in Coconut source)
                                    second = _coconut_match_set_name_second  #162 (line in Coconut source)




            if _coconut_case_match_check_1 is True:  #162 (line in Coconut source)
                return _coconut_tail_call(_pull, second, above)  #163 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #159 (line in Coconut source)
            if TYPE_CHECKING:  #159 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _AltK):  #159 (line in Coconut source)
                    _coconut.match_already_handled()  #159 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_1, _InterleaveK):  #159 (line in Coconut source)
                    _coconut.match_already_handled()  #159 (line in Coconut source)
                else:  #159 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #159 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #159 (line in Coconut source)

        return _coconut_tail_call(_answer, x, rest, above)  #164 (line in Coconut source)
    _coconut_case_match_to_2 = frame  #165 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #166 (line in Coconut source)
    if TYPE_CHECKING:  #166 (line in Coconut source)
        alt_right = _coconut_sentinel  #166 (line in Coconut source)
    _coconut_match_temp_59 = _AltK  #166 (line in Coconut source)
    _coconut_match_temp_58 = _coconut.getattr(_coconut_match_temp_59, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_59)  #166 (line in Coconut source)
    _coconut_case_match_check_2 = True  #166 (line in Coconut source)
    if _coconut_case_match_check_2:  #166 (line in Coconut source)
        _coconut_case_match_check_2 = False  #166 (line in Coconut source)
        if not _coconut_case_match_check_2:  #166 (line in Coconut source)
            _coconut_match_set_name_alt_right = _coconut_sentinel  #166 (line in Coconut source)
            if (_coconut_match_temp_58) and (_coconut.isinstance(_coconut_case_match_to_2, _AltK)) and (_coconut.len(_coconut_case_match_to_2) >= 1):  #166 (line in Coconut source)
                _coconut_match_set_name_alt_right = _coconut_case_match_to_2[0]  #166 (line in Coconut source)
                _coconut_match_temp_60 = _coconut.len(_coconut_case_match_to_2) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_case_match_to_2[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_case_match_to_2) == 1  #166 (line in Coconut source)
                if _coconut_match_temp_60:  #166 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #166 (line in Coconut source)
            if _coconut_case_match_check_2:  #166 (line in Coconut source)
                if _coconut_match_set_name_alt_right is not _coconut_sentinel:  #166 (line in Coconut source)
                    alt_right = _coconut_match_set_name_alt_right  #166 (line in Coconut source)

        if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #166 (line in Coconut source)
            if (not _coconut_match_temp_58) and (_coconut.isinstance(_coconut_case_match_to_2, _AltK)):  #166 (line in Coconut source)
                _coconut_case_match_check_2 = True  #166 (line in Coconut source)
            if _coconut_case_match_check_2:  #166 (line in Coconut source)
                _coconut_case_match_check_2 = False  #166 (line in Coconut source)
                if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #166 (line in Coconut source)
                    _coconut_match_set_name_alt_right = _coconut_sentinel  #166 (line in Coconut source)
                    if _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #166 (line in Coconut source)
                        _coconut_match_set_name_alt_right = _coconut_case_match_to_2  #166 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #166 (line in Coconut source)
                    if _coconut_case_match_check_2:  #166 (line in Coconut source)
                        if _coconut_match_set_name_alt_right is not _coconut_sentinel:  #166 (line in Coconut source)
                            alt_right = _coconut_match_set_name_alt_right  #166 (line in Coconut source)

                if not _coconut_case_match_check_2:  #166 (line in Coconut source)
                    _coconut_match_set_name_alt_right = _coconut_sentinel  #166 (line in Coconut source)
                    if not _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #166 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut.getattr(_AltK, '__match_args__', ())  # type: _coconut.typing.Any  #166 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_61, _coconut.tuple):  #166 (line in Coconut source)
                            raise _coconut.TypeError("_AltK.__match_args__ must be a tuple")  #166 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_61) < 1:  #166 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_AltK' only supports %s)" % (_coconut.len(_coconut_match_temp_61),))  #166 (line in Coconut source)
                        _coconut_match_temp_62 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_61[0], _coconut_sentinel)  #166 (line in Coconut source)
                        if _coconut_match_temp_62 is not _coconut_sentinel:  #166 (line in Coconut source)
                            _coconut_match_set_name_alt_right = _coconut_match_temp_62  #166 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #166 (line in Coconut source)
                    if _coconut_case_match_check_2:  #166 (line in Coconut source)
                        if _coconut_match_set_name_alt_right is not _coconut_sentinel:  #166 (line in Coconut source)
                            alt_right = _coconut_match_set_name_alt_right  #166 (line in Coconut source)




    if _coconut_case_match_check_2 is True:  #166 (line in Coconut source)
        return _coconut_tail_call(_answer, x, _alt(rest, alt_right), above)  #167 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #168 (line in Coconut source)
        if TYPE_CHECKING:  #168 (line in Coconut source)
            other = _coconut_sentinel  #168 (line in Coconut source)
        _coconut_match_temp_64 = _InterleaveK  #168 (line in Coconut source)
        _coconut_match_temp_63 = _coconut.getattr(_coconut_match_temp_64, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_64)  #168 (line in Coconut source)
        _coconut_case_match_check_2 = True  #168 (line in Coconut source)
        if _coconut_case_match_check_2:  #168 (line in Coconut source)
            _coconut_case_match_check_2 = False  #168 (line in Coconut source)
            if not _coconut_case_match_check_2:  #168 (line in Coconut source)
                _coconut_match_set_name_other = _coconut_sentinel  #168 (line in Coconut source)
                if (_coconut_match_temp_63) and (_coconut.isinstance(_coconut_case_match_to_2, _InterleaveK)) and (_coconut.len(_coconut_case_match_to_2) >= 1):  #168 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_case_match_to_2[0]  #168 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut.len(_coconut_case_match_to_2) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_case_match_to_2[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_case_match_to_2) == 1  #168 (line in Coconut source)
                    if _coconut_match_temp_65:  #168 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #168 (line in Coconut source)
                if _coconut_case_match_check_2:  #168 (line in Coconut source)
                    if _coconut_match_set_name_other is not _coconut_sentinel:  #168 (line in Coconut source)
                        other = _coconut_match_set_name_other  #168 (line in Coconut source)
# interleave m1 m2 = a <|> interleave m2 m1' where Just (a, m1') = msplit m1
            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #168 (line in Coconut source)
                if (not _coconut_match_temp_63) and (_coconut.isinstance(_coconut_case_match_to_2, _InterleaveK)):  #168 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #168 (line in Coconut source)
                if _coconut_case_match_check_2:  #168 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #168 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #168 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_sentinel  #168 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #168 (line in Coconut source)
                            _coconut_match_set_name_other = _coconut_case_match_to_2  #168 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #168 (line in Coconut source)
                        if _coconut_case_match_check_2:  #168 (line in Coconut source)
                            if _coconut_match_set_name_other is not _coconut_sentinel:  #168 (line in Coconut source)
                                other = _coconut_match_set_name_other  #168 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #168 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_sentinel  #168 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #168 (line in Coconut source)
                            _coconut_match_temp_66 = _coconut.getattr(_InterleaveK, '__match_args__', ())  # type: _coconut.typing.Any  #168 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_66, _coconut.tuple):  #168 (line in Coconut source)
                                raise _coconut.TypeError("_InterleaveK.__match_args__ must be a tuple")  #168 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_66) < 1:  #168 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_InterleaveK' only supports %s)" % (_coconut.len(_coconut_match_temp_66),))  #168 (line in Coconut source)
                            _coconut_match_temp_67 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_66[0], _coconut_sentinel)  #168 (line in Coconut source)
                            if _coconut_match_temp_67 is not _coconut_sentinel:  #168 (line in Coconut source)
                                _coconut_match_set_name_other = _coconut_match_temp_67  #168 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #168 (line in Coconut source)
                        if _coconut_case_match_check_2:  #168 (line in Coconut source)
                            if _coconut_match_set_name_other is not _coconut_sentinel:  #168 (line in Coconut source)
                                other = _coconut_match_set_name_other  #168 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #168 (line in Coconut source)
            return _coconut_tail_call(_answer, x, _interleave(other, rest), above)  #170 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #171 (line in Coconut source)
        if TYPE_CHECKING:  #171 (line in Coconut source)
            func = _coconut_sentinel  #171 (line in Coconut source)
        _coconut_match_temp_69 = _BindK  #171 (line in Coconut source)
        _coconut_match_temp_68 = _coconut.getattr(_coconut_match_temp_69, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_69, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_69)  #171 (line in Coconut source)
        _coconut_case_match_check_2 = True  #171 (line in Coconut source)
        if _coconut_case_match_check_2:  #171 (line in Coconut source)
            _coconut_case_match_check_2 = False  #171 (line in Coconut source)
            if not _coconut_case_match_check_2:  #171 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #171 (line in Coconut source)
                if (_coconut_match_temp_68) and (_coconut.isinstance(_coconut_case_match_to_2, _BindK)) and (_coconut.len(_coconut_case_match_to_2) >= 1):  #171 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_case_match_to_2[0]  #171 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut.len(_coconut_case_match_to_2) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_case_match_to_2[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_case_match_to_2) == 1  #171 (line in Coconut source)
                    if _coconut_match_temp_70:  #171 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #171 (line in Coconut source)
                if _coconut_case_match_check_2:  #171 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #171 (line in Coconut source)
                        func = _coconut_match_set_name_func  #171 (line in Coconut source)
# (a <|> m') >>= f = f a <|> (m' >>= f)
            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #171 (line in Coconut source)
                if (not _coconut_match_temp_68) and (_coconut.isinstance(_coconut_case_match_to_2, _BindK)):  #171 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #171 (line in Coconut source)
                if _coconut_case_match_check_2:  #171 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #171 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #171 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_sentinel  #171 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #171 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_case_match_to_2  #171 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #171 (line in Coconut source)
                        if _coconut_case_match_check_2:  #171 (line in Coconut source)
                            if _coconut_match_set_name_func is not _coconut_sentinel:  #171 (line in Coconut source)
                                func = _coconut_match_set_name_func  #171 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #171 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_sentinel  #171 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #171 (line in Coconut source)
                            _coconut_match_temp_71 = _coconut.getattr(_BindK, '__match_args__', ())  # type: _coconut.typing.Any  #171 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_71, _coconut.tuple):  #171 (line in Coconut source)
                                raise _coconut.TypeError("_BindK.__match_args__ must be a tuple")  #171 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_71) < 1:  #171 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_BindK' only supports %s)" % (_coconut.len(_coconut_match_temp_71),))  #171 (line in Coconut source)
                            _coconut_match_temp_72 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_71[0], _coconut_sentinel)  #171 (line in Coconut source)
                            if _coconut_match_temp_72 is not _coconut_sentinel:  #171 (line in Coconut source)
                                _coconut_match_set_name_func = _coconut_match_temp_72  #171 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #171 (line in Coconut source)
                        if _coconut_case_match_check_2:  #171 (line in Coconut source)
                            if _coconut_match_set_name_func is not _coconut_sentinel:  #171 (line in Coconut source)
                                func = _coconut_match_set_name_func  #171 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #171 (line in Coconut source)
            return _coconut_tail_call(_pull, _alt(asLogic(func(x)), _Bind(rest, func)), above)  #173 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #174 (line in Coconut source)
        if TYPE_CHECKING:  #174 (line in Coconut source)
            fair_func = _coconut_sentinel  #174 (line in Coconut source)
        _coconut_match_temp_74 = _FairBindK  #174 (line in Coconut source)
        _coconut_match_temp_73 = _coconut.getattr(_coconut_match_temp_74, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_74)  #174 (line in Coconut source)
        _coconut_case_match_check_2 = True  #174 (line in Coconut source)
        if _coconut_case_match_check_2:  #174 (line in Coconut source)
            _coconut_case_match_check_2 = False  #174 (line in Coconut source)
            if not _coconut_case_match_check_2:  #174 (line in Coconut source)
                _coconut_match_set_name_fair_func = _coconut_sentinel  #174 (line in Coconut source)
                if (_coconut_match_temp_73) and (_coconut.isinstance(_coconut_case_match_to_2, _FairBindK)) and (_coconut.len(_coconut_case_match_to_2) >= 1):  #174 (line in Coconut source)
                    _coconut_match_set_name_fair_func = _coconut_case_match_to_2[0]  #174 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut.len(_coconut_case_match_to_2) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_case_match_to_2[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_case_match_to_2) == 1  #174 (line in Coconut source)
                    if _coconut_match_temp_75:  #174 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #174 (line in Coconut source)
                if _coconut_case_match_check_2:  #174 (line in Coconut source)
                    if _coconut_match_set_name_fair_func is not _coconut_sentinel:  #174 (line in Coconut source)
                        fair_func = _coconut_match_set_name_fair_func  #174 (line in Coconut source)
# (a <|> m') >>- f = interleave (f a) (m' >>- f)
            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #174 (line in Coconut source)
                if (not _coconut_match_temp_73) and (_coconut.isinstance(_coconut_case_match_to_2, _FairBindK)):  #174 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #174 (line in Coconut source)
                if _coconut_case_match_check_2:  #174 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #174 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #174 (line in Coconut source)
                        _coconut_match_set_name_fair_func = _coconut_sentinel  #174 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #174 (line in Coconut source)
                            _coconut_match_set_name_fair_func = _coconut_case_match_to_2  #174 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #174 (line in Coconut source)
                        if _coconut_case_match_check_2:  #174 (line in Coconut source)
                            if _coconut_match_set_name_fair_func is not _coconut_sentinel:  #174 (line in Coconut source)
                                fair_func = _coconut_match_set_name_fair_func  #174 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #174 (line in Coconut source)
                        _coconut_match_set_name_fair_func = _coconut_sentinel  #174 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #174 (line in Coconut source)
                            _coconut_match_temp_76 = _coconut.getattr(_FairBindK, '__match_args__', ())  # type: _coconut.typing.Any  #174 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_76, _coconut.tuple):  #174 (line in Coconut source)
                                raise _coconut.TypeError("_FairBindK.__match_args__ must be a tuple")  #174 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_76) < 1:  #174 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_FairBindK' only supports %s)" % (_coconut.len(_coconut_match_temp_76),))  #174 (line in Coconut source)
                            _coconut_match_temp_77 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_76[0], _coconut_sentinel)  #174 (line in Coconut source)
                            if _coconut_match_temp_77 is not _coconut_sentinel:  #174 (line in Coconut source)
                                _coconut_match_set_name_fair_func = _coconut_match_temp_77  #174 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #174 (line in Coconut source)
                        if _coconut_case_match_check_2:  #174 (line in Coconut source)
                            if _coconut_match_set_name_fair_func is not _coconut_sentinel:  #174 (line in Coconut source)
                                fair_func = _coconut_match_set_name_fair_func  #174 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #174 (line in Coconut source)
            return _coconut_tail_call(_pull, _interleave(asLogic(fair_func(x)), _FairBind(rest, fair_func)), above)  #176 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #165 (line in Coconut source)
        if TYPE_CHECKING:  #165 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _AltK):  #165 (line in Coconut source)
                _coconut.match_already_handled()  #165 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_2, _InterleaveK):  #165 (line in Coconut source)
                _coconut.match_already_handled()  #165 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_2, _BindK):  #165 (line in Coconut source)
                _coconut.match_already_handled()  #165 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_2, _FairBindK):  #165 (line in Coconut source)
                _coconut.match_already_handled()  #165 (line in Coconut source)
            else:  #165 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #165 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #165 (line in Coconut source)

    raise TypeError("not a Logic frame: {_coconut_format_0!r}".format(_coconut_format_0=(frame)))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer)  #179 (line in Coconut source)

def _alt(left: Logic, right: Logic) -> Logic:  #180 (line in Coconut source)
    return (right if (isinstance)(left, _Empty) else left if (isinstance)(right, _Empty) else _Alt(left, right))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alt)  #186 (line in Coconut source)

def _interleave(left: Logic, right: Logic) -> Logic:  #187 (line in Coconut source)
    return (right if (isinstance)(left, _Empty) else left if (isinstance)(right, _Empty) else _Interleave(left, right))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interleave)  #193 (line in Coconut source)

@_coconut_tco  #194 (line in Coconut source)
def _pull_from(state: T.Tuple[T.Any, Logic]) -> T.Tuple[T.Any, Logic]:  #194 (line in Coconut source)
    return _coconut_tail_call(_pull, state[1], ())  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pull_from)  #197 (line in Coconut source)

@_coconut_tco  #198 (line in Coconut source)
def results(m: T.Any) -> T.Iterator[T.Any]:  #198 (line in Coconut source)
    """
    results :: Logic a -> [a]
    -- a lazy iterator over the results (also what toList and the other
    --  Foldable functions use)
    """  #203 (line in Coconut source)
    return _coconut_tail_call((map), _coconut.operator.itemgetter((0)), (takewhile)(((lambda _: _[0] is not _end) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _[0] is not _end)), _coconut_iter_getitem(iterate(_pull_from, (None, asLogic(m))), _coconut.slice(1, None))))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(results)  #210 (line in Coconut source)

@_coconut_tco  #211 (line in Coconut source)
def _split(m: T.Any) -> T.Tuple[T.Any, Logic]:  #211 (line in Coconut source)
    return _coconut_tail_call(_pull, asLogic(m), ())  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split)  #214 (line in Coconut source)

@_coconut_tco  #215 (line in Coconut source)
def delay(thunk: T.Callable[[], T.Any]) -> Logic:  #215 (line in Coconut source)
    """
    delay :: (() -> Logic a) -> Logic a
    -- the computation thunk() returns, computed only once its results are
    --  needed (Python is strict, so a recursive search like
    --  nats(n) = pure(n) <|> delay(() => nats(n + 1)) needs it to not
    --  unfold forever)
    """  #222 (line in Coconut source)
    return _coconut_tail_call(_Delay, thunk)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delay)  #225 (line in Coconut source)

@_coconut_tco  #226 (line in Coconut source)
def interleave(m1: T.Any, m2: T.Any) -> Logic:  #226 (line in Coconut source)
    """
    interleave :: MonadLogic m => m a -> m a -> m a
    -- fair disjunction: alternates between the results of m1 and m2
    """  #230 (line in Coconut source)
    return _coconut_tail_call(_interleave, asLogic(m1), asLogic(m2))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interleave)  #233 (line in Coconut source)

@_coconut_tco  #234 (line in Coconut source)
def fairBind(m: T.Any, func: T.Callable[[T.Any,], T.Any]) -> Logic:  #234 (line in Coconut source)
    """
    (>>-) :: MonadLogic m => m a -> (a -> m b) -> m b
    -- fair conjunction: like bind, but interleaves the results of func
    --  over m's results instead of exhausting func's first results first,
    --  so an infinite func(x) can't hide the others
    """  #240 (line in Coconut source)
    return _coconut_tail_call(_FairBind, asLogic(m), func)  #241 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(fairBind)  #245 (line in Coconut source)

@_coconut_tco  #246 (line in Coconut source)
def _coconut_op_U3e_U3e_U2d(m, func) -> Logic:  #246 (line in Coconut source)
    """
    (>>-) :: MonadLogic m => m a -> (a -> m b) -> m b
    """  #249 (line in Coconut source)
    return _coconut_tail_call(fairBind, m, func)  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U3e_U2d)  #252 (line in Coconut source)

@_coconut_tco  #253 (line in Coconut source)
def msplit(m: T.Any) -> Logic:  #253 (line in Coconut source)
    """
    msplit :: MonadLogic m => m a -> m (Maybe (a, m a))
    -- one result: Just((m's first result, a computation of the rest)),
    --  or Nothing if m has no results
    """  #258 (line in Coconut source)
    return _coconut_tail_call(_Delay, lambda: (_msplit_result)(_split(m)))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(msplit)  #261 (line in Coconut source)

@_coconut_tco  #262 (line in Coconut source)
def _msplit_result(split: T.Tuple[T.Any, Logic]) -> Logic:  #262 (line in Coconut source)
    return _coconut_tail_call(_Pure, nothing if split[0] is _end else Just(split))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_msplit_result)  #265 (line in Coconut source)

@_coconut_tco  #266 (line in Coconut source)
def ifte(cond: T.Any, then: T.Callable[[T.Any,], T.Any], else_: T.Any) -> Logic:  #266 (line in Coconut source)
    """
    ifte :: MonadLogic m => m a -> (a -> m b) -> m b -> m b
    -- logical conditional (soft cut): cond >>= then if cond has any
    --  results, otherwise else_
    """  #271 (line in Coconut source)
    return _coconut_tail_call(_Delay, lambda: (_ifte_result)(then, else_, _split(cond)))  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifte)  #274 (line in Coconut source)

def _ifte_result(then: T.Callable[[T.Any,], T.Any], else_: T.Any, split: T.Tuple[T.Any, Logic],) -> Logic:  #275 (line in Coconut source)
    _coconut_where_x_0, _coconut_where_rest_0 = split  #281 (line in Coconut source)


    return asLogic(else_) if _coconut_where_x_0 is _end else _Bind(_alt(_Pure(_coconut_where_x_0), _coconut_where_rest_0), then)  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ifte_result)  #275 (line in Coconut source)

@_coconut_tco  #280 (line in Coconut source)
def once(m: T.Any) -> Logic:  #284 (line in Coconut source)
    """
    once :: MonadLogic m => m a -> m a
    -- only m's first result (pruning the rest of the search)
    """  #288 (line in Coconut source)
    return _coconut_tail_call(_Delay, lambda: ((lambda x: _Empty() if x is _end else _Pure(x)))(_split(m)[0]))  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(once)  #291 (line in Coconut source)

@_coconut_tco  #292 (line in Coconut source)
def lnot(m: T.Any) -> Logic:  #292 (line in Coconut source)
    """
    lnot :: MonadLogic m => m a -> m ()
    -- logical negation: () if m has no results, otherwise no results
    """  #296 (line in Coconut source)
    return _coconut_tail_call(_Delay, lambda: _Pure(()) if _split(m)[0] is _end else _Empty())  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lnot)  #299 (line in Coconut source)

@_coconut_tco  #300 (line in Coconut source)
def reflect(result: T.Any) -> Logic:  #300 (line in Coconut source)
    """
    reflect :: MonadLogic m => Maybe (a, m a) -> m a
    -- undoes msplit: msplit(m) >>= reflect has the same results as m
    """  #304 (line in Coconut source)
    _coconut_case_match_to_3 = result  #305 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #306 (line in Coconut source)
    if TYPE_CHECKING:  #306 (line in Coconut source)
        x = _coconut_sentinel  #306 (line in Coconut source)
        rest = _coconut_sentinel  #306 (line in Coconut source)
    _coconut_match_temp_79 = Just  #306 (line in Coconut source)
    _coconut_match_temp_78 = _coconut.getattr(_coconut_match_temp_79, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_79, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_79)  #306 (line in Coconut source)
    _coconut_case_match_check_3 = True  #306 (line in Coconut source)
    _coconut_match_temp_87 = False  #306 (line in Coconut source)
    _coconut_match_temp_88 = False  #306 (line in Coconut source)
    if _coconut_case_match_check_3:  #306 (line in Coconut source)
        _coconut_case_match_check_3 = False  #306 (line in Coconut source)
        if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #306 (line in Coconut source)
            _coconut_match_temp_81 = False  #306 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #306 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #306 (line in Coconut source)
            if (_coconut_match_temp_78) and (_coconut.isinstance(_coconut_case_match_to_3, Just)) and (_coconut.len(_coconut_case_match_to_3) >= 1):  #306 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_case_match_to_3  #306 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_80[0], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_temp_80[0]) == 2):  #306 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut.isinstance(_coconut_match_temp_80[0], _coconut.str_like_types)  #306 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_80[0][0]  #306 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_80[0][1]  #306 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut.len(_coconut_match_temp_80) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_match_temp_80, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_80, "_coconut_data_defaults", {}) and _coconut_match_temp_80[i] == _coconut.getattr(_coconut_match_temp_80, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_80, "__match_args__")))) if _coconut.hasattr(_coconut_match_temp_80, "__match_args__") else _coconut.len(_coconut_match_temp_80) == 1  #306 (line in Coconut source)
                    if _coconut_match_temp_82:  #306 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #306 (line in Coconut source)
            if _coconut_case_match_check_3:  #306 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #306 (line in Coconut source)
                    x = _coconut_match_set_name_x  #306 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #306 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #306 (line in Coconut source)
            if _coconut_case_match_check_3 and (_coconut_match_temp_81):  #306 (line in Coconut source)
                _coconut_match_temp_87 = True  #306 (line in Coconut source)

        if not _coconut_case_match_check_3:  #306 (line in Coconut source)
            if (not _coconut_match_temp_78) and (_coconut.isinstance(_coconut_case_match_to_3, Just)):  #306 (line in Coconut source)
                _coconut_case_match_check_3 = True  #306 (line in Coconut source)
            _coconut_match_temp_89 = False  #306 (line in Coconut source)
            _coconut_match_temp_90 = False  #306 (line in Coconut source)
            if _coconut_case_match_check_3:  #306 (line in Coconut source)
                _coconut_case_match_check_3 = False  #306 (line in Coconut source)
                if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #306 (line in Coconut source)
                    _coconut_match_temp_83 = False  #306 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #306 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #306 (line in Coconut source)
                    if (_coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types) and (_coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence)) and (_coconut.len(_coconut_case_match_to_3) == 2):  #306 (line in Coconut source)
                        _coconut_match_temp_83 = _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)  #306 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_case_match_to_3[0]  #306 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_case_match_to_3[1]  #306 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #306 (line in Coconut source)
                    if _coconut_case_match_check_3:  #306 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #306 (line in Coconut source)
                            x = _coconut_match_set_name_x  #306 (line in Coconut source)
                        if _coconut_match_set_name_rest is not _coconut_sentinel:  #306 (line in Coconut source)
                            rest = _coconut_match_set_name_rest  #306 (line in Coconut source)
                    if _coconut_case_match_check_3 and (_coconut_match_temp_83):  #306 (line in Coconut source)
                        _coconut_match_temp_89 = True  #306 (line in Coconut source)

                if not _coconut_case_match_check_3:  #306 (line in Coconut source)
                    _coconut_match_temp_86 = False  #306 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #306 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #306 (line in Coconut source)
                    if not _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #306 (line in Coconut source)
                        _coconut_match_temp_84 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #306 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_84, _coconut.tuple):  #306 (line in Coconut source)
                            raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #306 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_84) < 1:  #306 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_84),))  #306 (line in Coconut source)
                        _coconut_match_temp_85 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_84[0], _coconut_sentinel)  #306 (line in Coconut source)
                        if (_coconut_match_temp_85 is not _coconut_sentinel) and (_coconut.isinstance(_coconut_match_temp_85, _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_temp_85) == 2):  #306 (line in Coconut source)
                            _coconut_match_temp_86 = _coconut.isinstance(_coconut_match_temp_85, _coconut.str_like_types)  #306 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_85[0]  #306 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_85[1]  #306 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #306 (line in Coconut source)
                    if _coconut_case_match_check_3:  #306 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #306 (line in Coconut source)
                            x = _coconut_match_set_name_x  #306 (line in Coconut source)
                        if _coconut_match_set_name_rest is not _coconut_sentinel:  #306 (line in Coconut source)
                            rest = _coconut_match_set_name_rest  #306 (line in Coconut source)
                    if _coconut_case_match_check_3 and (_coconut_match_temp_86):  #306 (line in Coconut source)
                        _coconut_match_temp_90 = True  #306 (line in Coconut source)


            if _coconut_case_match_check_3 and (_coconut_match_temp_89 or _coconut_match_temp_90):  #306 (line in Coconut source)
                _coconut_match_temp_88 = True  #306 (line in Coconut source)


    if _coconut_case_match_check_3 and (_coconut_match_temp_87 or _coconut_match_temp_88):  #306 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((x, rest)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #306 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #306 (line in Coconut source)
        return _coconut_tail_call(_alt, _Pure(x), asLogic(rest))  #307 (line in Coconut source)
    return _coconut_tail_call(_Empty)  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reflect)  #310 (line in Coconut source)

@_coconut_tco  #311 (line in Coconut source)
def observe(m: T.Any) -> T.Any:  #311 (line in Coconut source)
    """
    observe :: Logic a -> a
    -- the first result (an error if there are none)
    """  #315 (line in Coconut source)
    return _coconut_tail_call(((lambda x: error("No answer.") if x is _end else x)), _split(m)[0])  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observe)  #318 (line in Coconut source)

@_coconut_tco  #319 (line in Coconut source)
def observeMany(n: int, m: T.Any) -> T.List[T.Any]:  #319 (line in Coconut source)
    """
    observeMany :: Int -> Logic a -> [a]
    -- the first n results (fewer if there aren't that many)
    """  #323 (line in Coconut source)
    return _coconut_tail_call((list), _coconut_iter_getitem(results(m), _coconut.slice(None, n)))  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observeMany)  #326 (line in Coconut source)

@_coconut_tco  #327 (line in Coconut source)
def observeAll(m: T.Any) -> T.List[T.Any]:  #327 (line in Coconut source)
    """
    observeAll :: Logic a -> [a]
    -- all of the results (so m must have finitely many)
    """  #331 (line in Coconut source)
    return _coconut_tail_call((list), results(m))  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observeAll)  #334 (line in Coconut source)

__all__ = ["Logic", "asLogic", "choose", "delay", "interleave", "fairBind", "_coconut_op_U3e_U3e_U2d", "msplit", "ifte", "once", "lnot", "reflect", "results", "observe", "observeMany", "observeAll", "guard"]  #335 (line in Coconut source)
