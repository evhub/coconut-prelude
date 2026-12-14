#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbfe05997

# Compiled with Coconut version 3.3.1-post_dev4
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
you only ask for finitely many results (observe, observeMany, or
iterating over the computation: for x in m, m$[:10]). Since Python
is strict, a recursively defined search needs delay to stop it from
unfolding forever; with delay, the search runs in constant stack space
however deep it goes.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev4', '39', True, 'f782bac554499d29')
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #30 (line in Coconut source)
    import typing as T  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    try:  #30 (line in Coconut source)
        T = _coconut.typing  #30 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #30 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #30 (line in Coconut source)

from prelude.base.classes import asTypeOf  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.base.classes import guard  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.base.types import Just  #33 (line in Coconut source)
from prelude.base.types import nothing  #33 (line in Coconut source)
from prelude.base.types import error  #33 (line in Coconut source)


#: what _pull returns when a computation has no more results
_end: T.Any = object()  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)


class _coconut_case_data_Logic(_coconut.case_data):  #40 (line in Coconut source)
    """
    newtype Logic a
    -- a Monad, MonadPlus, MonadFail (fail is mzero), and Monoid (mappend
    --  is mplus); build one from pure, empty, choose, delay, and the
    --  functions below, and get its results with observe* or results
    --  (or toList)
    """  #47 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)

    @staticmethod  #58 (line in Coconut source)
    @_coconut_tco  #59 (line in Coconut source)
    def __pure__(x: T.Any) -> Logic:  #59 (line in Coconut source)
        return _coconut_tail_call(_Pure, x)  #59 (line in Coconut source)



    @staticmethod  #61 (line in Coconut source)
    @_coconut_tco  #62 (line in Coconut source)
    def __fail__(msg: str) -> Logic:  #62 (line in Coconut source)
        return _coconut_tail_call(_Empty)  #62 (line in Coconut source)



    @staticmethod  #64 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    def __empty__() -> Logic:  #65 (line in Coconut source)
        return _coconut_tail_call(_Empty)  #65 (line in Coconut source)



    @staticmethod  #67 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    def __mempty__() -> Logic:  #68 (line in Coconut source)
        return _coconut_tail_call(_Empty)  #68 (line in Coconut source)



    @_coconut_tco  #70 (line in Coconut source)
    def __fmap__(self, func: T.Callable[[T.Any,], T.Any]) -> Logic:  #70 (line in Coconut source)
        return _coconut_tail_call(_Bind, _this(self), _coconut_base_compose(func, (_Pure, 0, False)))  #71 (line in Coconut source)



    @_coconut_tco  #73 (line in Coconut source)
    def __bind__(self, func: T.Callable[[T.Any,], T.Any]) -> Logic:  #73 (line in Coconut source)
        return _coconut_tail_call(_Bind, _this(self), func)  #74 (line in Coconut source)



    @_coconut_tco  #76 (line in Coconut source)
    def __alt__(self, other: T.Any) -> Logic:  #76 (line in Coconut source)
        return _coconut_tail_call(_Alt, _this(self), asLogic(other))  #77 (line in Coconut source)



    @_coconut_tco  #79 (line in Coconut source)
    def __mappend__(self, other: T.Any) -> Logic:  #79 (line in Coconut source)
        return _coconut_tail_call(self.__alt__, other)  #79 (line in Coconut source)



    @_coconut_tco  # type: ignore[override]  #81 (line in Coconut source)
    def __iter__(self) -> T.Iterator[T.Any]:  # type: ignore[override]  #81 (line in Coconut source)
        return _coconut_tail_call(results, self)  # type: ignore[override]  #81 (line in Coconut source)

# a case data is a tuple, so $[...] would otherwise index its fields


    @_coconut_tco  #84 (line in Coconut source)
    def __iter_getitem__(self, index: T.Any) -> T.Any:  #84 (line in Coconut source)
        return _coconut_tail_call(_coconut_iter_getitem, results(self), index)  #84 (line in Coconut source)



    @_coconut_tco  #86 (line in Coconut source)
    def __toList__(self) -> T.Iterator[T.Any]:  #86 (line in Coconut source)
        return _coconut_tail_call(results, self)  #86 (line in Coconut source)



_coconut_case_data_Logic.__name__ = _coconut_case_data_Logic.__qualname__ = _coconut_py_str('Logic')  #40 (line in Coconut source)
class _Source(_coconut_case_data_Logic, _coconut.typing.NamedTuple("_Source", [("make", 'T.Callable[[], T.Iterable[T.Any]]')]), _coconut.case_data_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('make',)  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)

class _Iter(_coconut_case_data_Logic, _coconut.typing.NamedTuple("_Iter", [("it", 'T.Iterator[T.Any]')]), _coconut.case_data_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('it',)  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)

class _Pure(_coconut_case_data_Logic, _coconut.typing.NamedTuple("_Pure", [("x", 'T.Any')]), _coconut.case_data_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('x',)  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)

class _Empty(_coconut_case_data_Logic, _coconut.collections.namedtuple("_Empty", ()), _coconut.case_data_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ()  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)

class _Delay(_coconut_case_data_Logic, _coconut.typing.NamedTuple("_Delay", [("thunk", 'T.Callable[[], T.Any]')]), _coconut.case_data_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('thunk',)  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)

class _Alt(_coconut_case_data_Logic, _coconut.typing.NamedTuple("_Alt", [("left", 'Logic'), ("right", 'Logic')]), _coconut.case_data_variant):  #53 (line in Coconut source)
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
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)

class _Interleave(_coconut_case_data_Logic, _coconut.typing.NamedTuple("_Interleave", [("left", 'Logic'), ("right", 'Logic')]), _coconut.case_data_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('left', 'right')  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

class _Bind(_coconut_case_data_Logic, _coconut.typing.NamedTuple("_Bind", [("m", 'Logic'), ("func", 'T.Callable[[T.Any,], T.Any]')]), _coconut.case_data_variant):  #55 (line in Coconut source)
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
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)

class _FairBind(_coconut_case_data_Logic, _coconut.typing.NamedTuple("_FairBind", [("m", 'Logic'), ("func", 'T.Callable[[T.Any,], T.Any]')]), _coconut.case_data_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('m', 'func')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)


if TYPE_CHECKING:  #40 (line in Coconut source)
    Logic = _Source | _Iter | _Pure | _Empty | _Delay | _Alt | _Interleave | _Bind | _FairBind  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    Logic = _coconut_case_data_Logic  #40 (line in Coconut source)

_mzero: Logic = _Empty()  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #89 (line in Coconut source)


def _this(self: T.Any) -> Logic:  #92 (line in Coconut source)
# pyright types a case data method's self as the private base class,
#  not the union of cases that the name Logic means to it
    return self  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_this)  #92 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def choose(xs: T.Iterable[T.Any]) -> Logic:  #98 (line in Coconut source)
    """
    choose :: [a] -> Logic a
    -- the elements of xs as results (each run iterates over xs afresh; a
    --  one-shot iterator like count() is cached with reiterable, so that
    --  every run and branch sees all of it)
    """  #104 (line in Coconut source)
    return _coconut_tail_call(_Source, const(reiterable(xs) if iter(xs) is xs else xs))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choose)  #98 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def asLogic(m: T.Any) -> Logic:  #108 (line in Coconut source)
    """
    asLogic :: Logic a -> Logic a
    -- resolves placeholders like pure(x) and empty to Logic
    """  #112 (line in Coconut source)
    return _coconut_tail_call((asTypeOf), m, _mzero)  #113 (line in Coconut source)


# The interpreter: _pull(node, stack) finds node's next result, returning
# (result, the computation of the remaining results), or (_end, _Empty())
# if there are none. It descends into the first subcomputation, pushing a
# frame that says what to do with the subcomputation's answer, then (in
# _answer) pops the frames off again. Both are tail recursive, so Coconut's
# TCO runs them as a loop, and the stack is a linked list of tuples.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asLogic)  #108 (line in Coconut source)


class _coconut_case_data__Frame(_coconut.case_data):  #124 (line in Coconut source)
    __slots__ = ()  #124 (line in Coconut source)
_coconut_case_data__Frame.__name__ = _coconut_case_data__Frame.__qualname__ = _coconut_py_str('_Frame')  #124 (line in Coconut source)
class _AltK(_coconut_case_data__Frame, _coconut.typing.NamedTuple("_AltK", [("right", 'Logic')]), _coconut.case_data_variant):  #125 (line in Coconut source)
    __slots__ = ()  #125 (line in Coconut source)
    _coconut_is_data = True  #125 (line in Coconut source)
    __match_args__ = ('right',)  #125 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #125 (line in Coconut source)
    def __eq__(self, other):  #125 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #125 (line in Coconut source)
    def __hash__(self):  #125 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #125 (line in Coconut source)
    if not TYPE_CHECKING:  #125 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #125 (line in Coconut source)

class _InterleaveK(_coconut_case_data__Frame, _coconut.typing.NamedTuple("_InterleaveK", [("right", 'Logic')]), _coconut.case_data_variant):  #126 (line in Coconut source)
    __slots__ = ()  #126 (line in Coconut source)
    _coconut_is_data = True  #126 (line in Coconut source)
    __match_args__ = ('right',)  #126 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #126 (line in Coconut source)
    def __eq__(self, other):  #126 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #126 (line in Coconut source)
    def __hash__(self):  #126 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #126 (line in Coconut source)
    if not TYPE_CHECKING:  #126 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #126 (line in Coconut source)

class _BindK(_coconut_case_data__Frame, _coconut.typing.NamedTuple("_BindK", [("func", 'T.Callable[[T.Any,], T.Any]')]), _coconut.case_data_variant):  #127 (line in Coconut source)
    __slots__ = ()  #127 (line in Coconut source)
    _coconut_is_data = True  #127 (line in Coconut source)
    __match_args__ = ('func',)  #127 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #127 (line in Coconut source)
    def __eq__(self, other):  #127 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #127 (line in Coconut source)
    def __hash__(self):  #127 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #127 (line in Coconut source)
    if not TYPE_CHECKING:  #127 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #127 (line in Coconut source)

class _FairBindK(_coconut_case_data__Frame, _coconut.typing.NamedTuple("_FairBindK", [("func", 'T.Callable[[T.Any,], T.Any]')]), _coconut.case_data_variant):  #128 (line in Coconut source)
    __slots__ = ()  #128 (line in Coconut source)
    _coconut_is_data = True  #128 (line in Coconut source)
    __match_args__ = ('func',)  #128 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #128 (line in Coconut source)
    def __eq__(self, other):  #128 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)



if TYPE_CHECKING:  #124 (line in Coconut source)
    _Frame = _AltK | _InterleaveK | _BindK | _FairBindK  #124 (line in Coconut source)
else:  #124 (line in Coconut source)
    _Frame = _coconut_case_data__Frame  #124 (line in Coconut source)

_Stack = T.Tuple[T.Any, ...]  #131 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def _pull(node: Logic, stack: _Stack) -> T.Tuple[T.Any, Logic]:  #134 (line in Coconut source)
    while True:  #134 (line in Coconut source)
        _coconut_case_match_to_0 = node  #135 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #136 (line in Coconut source)
        if TYPE_CHECKING:  #136 (line in Coconut source)
            make = _coconut_sentinel  #136 (line in Coconut source)
        _coconut_match_temp_1 = _Source  #136 (line in Coconut source)
        _coconut_match_temp_0 = _coconut.getattr(_coconut_match_temp_1, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_1)  #136 (line in Coconut source)
        _coconut_case_match_check_0 = True  #136 (line in Coconut source)
        if _coconut_case_match_check_0:  #136 (line in Coconut source)
            _coconut_case_match_check_0 = False  #136 (line in Coconut source)
            if not _coconut_case_match_check_0:  #136 (line in Coconut source)
                _coconut_match_set_name_make = _coconut_sentinel  #136 (line in Coconut source)
                if (_coconut_match_temp_0) and (_coconut.isinstance(_coconut_case_match_to_0, _Source)) and (_coconut.len(_coconut_case_match_to_0) >= 1):  #136 (line in Coconut source)
                    _coconut_match_set_name_make = _coconut_case_match_to_0[0]  #136 (line in Coconut source)
                    _coconut_match_temp_2 = (_coconut.len(_coconut_case_match_to_0) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_case_match_to_0) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 1  #136 (line in Coconut source)
                    if _coconut_match_temp_2:  #136 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #136 (line in Coconut source)
                if _coconut_case_match_check_0:  #136 (line in Coconut source)
                    if _coconut_match_set_name_make is not _coconut_sentinel:  #136 (line in Coconut source)
                        make = _coconut_match_set_name_make  #136 (line in Coconut source)

            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #136 (line in Coconut source)
                if (not _coconut_match_temp_0) and (_coconut.isinstance(_coconut_case_match_to_0, _Source)):  #136 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_self_match(_Source, _coconut_case_match_to_0)  # type: _coconut.bool  #136 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #136 (line in Coconut source)
                if _coconut_case_match_check_0:  #136 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #136 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #136 (line in Coconut source)
                        _coconut_match_set_name_make = _coconut_sentinel  #136 (line in Coconut source)
                        if _coconut_match_temp_3:  #136 (line in Coconut source)
                            _coconut_match_set_name_make = _coconut_case_match_to_0  #136 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #136 (line in Coconut source)
                        if _coconut_case_match_check_0:  #136 (line in Coconut source)
                            if _coconut_match_set_name_make is not _coconut_sentinel:  #136 (line in Coconut source)
                                make = _coconut_match_set_name_make  #136 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #136 (line in Coconut source)
                        _coconut_match_set_name_make = _coconut_sentinel  #136 (line in Coconut source)
                        if not _coconut_match_temp_3:  #136 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut.getattr(_Source, '__match_args__', ())  # type: _coconut.typing.Any  #136 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_4, _coconut.tuple):  #136 (line in Coconut source)
                                raise _coconut.TypeError("_Source.__match_args__ must be a tuple")  #136 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_4) < 1:  #136 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Source' only supports %s)" % (_coconut.len(_coconut_match_temp_4),))  #136 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_4[0], _coconut_sentinel)  #136 (line in Coconut source)
                            if _coconut_match_temp_5 is not _coconut_sentinel:  #136 (line in Coconut source)
                                _coconut_match_set_name_make = _coconut_match_temp_5  #136 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #136 (line in Coconut source)
                        if _coconut_case_match_check_0:  #136 (line in Coconut source)
                            if _coconut_match_set_name_make is not _coconut_sentinel:  #136 (line in Coconut source)
                                make = _coconut_match_set_name_make  #136 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #136 (line in Coconut source)
            try:  #137 (line in Coconut source)
                _coconut_tre_check_0 = _pull is _coconut_recursive_func_10  #137 (line in Coconut source)
            except _coconut.NameError:  #137 (line in Coconut source)
                _coconut_tre_check_0 = False  #137 (line in Coconut source)
            if _coconut_tre_check_0:  #137 (line in Coconut source)
                (node, stack,) = (_Iter(iter(make())), stack,)  #137 (line in Coconut source)
                continue  #137 (line in Coconut source)
            else:  #137 (line in Coconut source)
                return _coconut_tail_call(_pull, _Iter(iter(make())), stack)  #137 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #138 (line in Coconut source)
            if TYPE_CHECKING:  #138 (line in Coconut source)
                it = _coconut_sentinel  #138 (line in Coconut source)
            _coconut_match_temp_7 = _Iter  #138 (line in Coconut source)
            _coconut_match_temp_6 = _coconut.getattr(_coconut_match_temp_7, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_7)  #138 (line in Coconut source)
            _coconut_case_match_check_0 = True  #138 (line in Coconut source)
            if _coconut_case_match_check_0:  #138 (line in Coconut source)
                _coconut_case_match_check_0 = False  #138 (line in Coconut source)
                if not _coconut_case_match_check_0:  #138 (line in Coconut source)
                    _coconut_match_set_name_it = _coconut_sentinel  #138 (line in Coconut source)
                    if (_coconut_match_temp_6) and (_coconut.isinstance(_coconut_case_match_to_0, _Iter)) and (_coconut.len(_coconut_case_match_to_0) >= 1):  #138 (line in Coconut source)
                        _coconut_match_set_name_it = _coconut_case_match_to_0[0]  #138 (line in Coconut source)
                        _coconut_match_temp_8 = (_coconut.len(_coconut_case_match_to_0) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_case_match_to_0) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 1  #138 (line in Coconut source)
                        if _coconut_match_temp_8:  #138 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #138 (line in Coconut source)
                    if _coconut_case_match_check_0:  #138 (line in Coconut source)
                        if _coconut_match_set_name_it is not _coconut_sentinel:  #138 (line in Coconut source)
                            it = _coconut_match_set_name_it  #138 (line in Coconut source)

                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #138 (line in Coconut source)
                    if (not _coconut_match_temp_6) and (_coconut.isinstance(_coconut_case_match_to_0, _Iter)):  #138 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_self_match(_Iter, _coconut_case_match_to_0)  # type: _coconut.bool  #138 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #138 (line in Coconut source)
                    if _coconut_case_match_check_0:  #138 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #138 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #138 (line in Coconut source)
                            _coconut_match_set_name_it = _coconut_sentinel  #138 (line in Coconut source)
                            if _coconut_match_temp_9:  #138 (line in Coconut source)
                                _coconut_match_set_name_it = _coconut_case_match_to_0  #138 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #138 (line in Coconut source)
                            if _coconut_case_match_check_0:  #138 (line in Coconut source)
                                if _coconut_match_set_name_it is not _coconut_sentinel:  #138 (line in Coconut source)
                                    it = _coconut_match_set_name_it  #138 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #138 (line in Coconut source)
                            _coconut_match_set_name_it = _coconut_sentinel  #138 (line in Coconut source)
                            if not _coconut_match_temp_9:  #138 (line in Coconut source)
                                _coconut_match_temp_10 = _coconut.getattr(_Iter, '__match_args__', ())  # type: _coconut.typing.Any  #138 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_10, _coconut.tuple):  #138 (line in Coconut source)
                                    raise _coconut.TypeError("_Iter.__match_args__ must be a tuple")  #138 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_10) < 1:  #138 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Iter' only supports %s)" % (_coconut.len(_coconut_match_temp_10),))  #138 (line in Coconut source)
                                _coconut_match_temp_11 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_10[0], _coconut_sentinel)  #138 (line in Coconut source)
                                if _coconut_match_temp_11 is not _coconut_sentinel:  #138 (line in Coconut source)
                                    _coconut_match_set_name_it = _coconut_match_temp_11  #138 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #138 (line in Coconut source)
                            if _coconut_case_match_check_0:  #138 (line in Coconut source)
                                if _coconut_match_set_name_it is not _coconut_sentinel:  #138 (line in Coconut source)
                                    it = _coconut_match_set_name_it  #138 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #138 (line in Coconut source)
                y = next(it, _end)  #139 (line in Coconut source)
                return _coconut_tail_call(_answer, y, _Empty() if y is _end else node, stack)  #140 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #141 (line in Coconut source)
            if TYPE_CHECKING:  #141 (line in Coconut source)
                x = _coconut_sentinel  #141 (line in Coconut source)
            _coconut_match_temp_13 = _Pure  #141 (line in Coconut source)
            _coconut_match_temp_12 = _coconut.getattr(_coconut_match_temp_13, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_13)  #141 (line in Coconut source)
            _coconut_case_match_check_0 = True  #141 (line in Coconut source)
            if _coconut_case_match_check_0:  #141 (line in Coconut source)
                _coconut_case_match_check_0 = False  #141 (line in Coconut source)
                if not _coconut_case_match_check_0:  #141 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #141 (line in Coconut source)
                    if (_coconut_match_temp_12) and (_coconut.isinstance(_coconut_case_match_to_0, _Pure)) and (_coconut.len(_coconut_case_match_to_0) >= 1):  #141 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_case_match_to_0[0]  #141 (line in Coconut source)
                        _coconut_match_temp_14 = (_coconut.len(_coconut_case_match_to_0) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_case_match_to_0) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 1  #141 (line in Coconut source)
                        if _coconut_match_temp_14:  #141 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #141 (line in Coconut source)
                    if _coconut_case_match_check_0:  #141 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #141 (line in Coconut source)
                            x = _coconut_match_set_name_x  #141 (line in Coconut source)

                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #141 (line in Coconut source)
                    if (not _coconut_match_temp_12) and (_coconut.isinstance(_coconut_case_match_to_0, _Pure)):  #141 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_self_match(_Pure, _coconut_case_match_to_0)  # type: _coconut.bool  #141 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #141 (line in Coconut source)
                    if _coconut_case_match_check_0:  #141 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #141 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #141 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #141 (line in Coconut source)
                            if _coconut_match_temp_15:  #141 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_case_match_to_0  #141 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #141 (line in Coconut source)
                            if _coconut_case_match_check_0:  #141 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #141 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #141 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #141 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #141 (line in Coconut source)
                            if not _coconut_match_temp_15:  #141 (line in Coconut source)
                                _coconut_match_temp_16 = _coconut.getattr(_Pure, '__match_args__', ())  # type: _coconut.typing.Any  #141 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_16, _coconut.tuple):  #141 (line in Coconut source)
                                    raise _coconut.TypeError("_Pure.__match_args__ must be a tuple")  #141 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_16) < 1:  #141 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Pure' only supports %s)" % (_coconut.len(_coconut_match_temp_16),))  #141 (line in Coconut source)
                                _coconut_match_temp_17 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_16[0], _coconut_sentinel)  #141 (line in Coconut source)
                                if _coconut_match_temp_17 is not _coconut_sentinel:  #141 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_17  #141 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #141 (line in Coconut source)
                            if _coconut_case_match_check_0:  #141 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #141 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #141 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #141 (line in Coconut source)
                return _coconut_tail_call(_answer, x, _Empty(), stack)  #142 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #143 (line in Coconut source)
            _coconut_match_temp_19 = _Empty  #143 (line in Coconut source)
            _coconut_match_temp_18 = _coconut.getattr(_coconut_match_temp_19, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_19)  #143 (line in Coconut source)
            _coconut_case_match_check_0 = True  #143 (line in Coconut source)
            if _coconut_case_match_check_0:  #143 (line in Coconut source)
                _coconut_case_match_check_0 = False  #143 (line in Coconut source)
                if not _coconut_case_match_check_0:  #143 (line in Coconut source)
                    if (_coconut_match_temp_18) and (_coconut.isinstance(_coconut_case_match_to_0, _Empty)):  #143 (line in Coconut source)
                        _coconut_match_temp_20 = (_coconut.len(_coconut_case_match_to_0) <= 0 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 0 else _coconut.len(_coconut_case_match_to_0) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 0  #143 (line in Coconut source)
                        if _coconut_match_temp_20:  #143 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #143 (line in Coconut source)

                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #143 (line in Coconut source)
                    if (not _coconut_match_temp_18) and (_coconut.isinstance(_coconut_case_match_to_0, _Empty)):  #143 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_self_match(_Empty, _coconut_case_match_to_0)  # type: _coconut.bool  #143 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #143 (line in Coconut source)
                    if _coconut_case_match_check_0:  #143 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #143 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #143 (line in Coconut source)
                            if _coconut_match_temp_21:  #143 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #143 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #143 (line in Coconut source)
                            if not _coconut_match_temp_21:  #143 (line in Coconut source)
                                _coconut_match_temp_22 = _coconut.getattr(_Empty, '__match_args__', ())  # type: _coconut.typing.Any  #143 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_22, _coconut.tuple):  #143 (line in Coconut source)
                                    raise _coconut.TypeError("_Empty.__match_args__ must be a tuple")  #143 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_22) < 0:  #143 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 0; '_Empty' only supports %s)" % (_coconut.len(_coconut_match_temp_22),))  #143 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #143 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #143 (line in Coconut source)
                return _coconut_tail_call(_answer, _end, node, stack)  #144 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #145 (line in Coconut source)
            if TYPE_CHECKING:  #145 (line in Coconut source)
                thunk = _coconut_sentinel  #145 (line in Coconut source)
            _coconut_match_temp_24 = _Delay  #145 (line in Coconut source)
            _coconut_match_temp_23 = _coconut.getattr(_coconut_match_temp_24, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_24)  #145 (line in Coconut source)
            _coconut_case_match_check_0 = True  #145 (line in Coconut source)
            if _coconut_case_match_check_0:  #145 (line in Coconut source)
                _coconut_case_match_check_0 = False  #145 (line in Coconut source)
                if not _coconut_case_match_check_0:  #145 (line in Coconut source)
                    _coconut_match_set_name_thunk = _coconut_sentinel  #145 (line in Coconut source)
                    if (_coconut_match_temp_23) and (_coconut.isinstance(_coconut_case_match_to_0, _Delay)) and (_coconut.len(_coconut_case_match_to_0) >= 1):  #145 (line in Coconut source)
                        _coconut_match_set_name_thunk = _coconut_case_match_to_0[0]  #145 (line in Coconut source)
                        _coconut_match_temp_25 = (_coconut.len(_coconut_case_match_to_0) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_case_match_to_0) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 1  #145 (line in Coconut source)
                        if _coconut_match_temp_25:  #145 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #145 (line in Coconut source)
                    if _coconut_case_match_check_0:  #145 (line in Coconut source)
                        if _coconut_match_set_name_thunk is not _coconut_sentinel:  #145 (line in Coconut source)
                            thunk = _coconut_match_set_name_thunk  #145 (line in Coconut source)

                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #145 (line in Coconut source)
                    if (not _coconut_match_temp_23) and (_coconut.isinstance(_coconut_case_match_to_0, _Delay)):  #145 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_self_match(_Delay, _coconut_case_match_to_0)  # type: _coconut.bool  #145 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #145 (line in Coconut source)
                    if _coconut_case_match_check_0:  #145 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #145 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #145 (line in Coconut source)
                            _coconut_match_set_name_thunk = _coconut_sentinel  #145 (line in Coconut source)
                            if _coconut_match_temp_26:  #145 (line in Coconut source)
                                _coconut_match_set_name_thunk = _coconut_case_match_to_0  #145 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #145 (line in Coconut source)
                            if _coconut_case_match_check_0:  #145 (line in Coconut source)
                                if _coconut_match_set_name_thunk is not _coconut_sentinel:  #145 (line in Coconut source)
                                    thunk = _coconut_match_set_name_thunk  #145 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #145 (line in Coconut source)
                            _coconut_match_set_name_thunk = _coconut_sentinel  #145 (line in Coconut source)
                            if not _coconut_match_temp_26:  #145 (line in Coconut source)
                                _coconut_match_temp_27 = _coconut.getattr(_Delay, '__match_args__', ())  # type: _coconut.typing.Any  #145 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_27, _coconut.tuple):  #145 (line in Coconut source)
                                    raise _coconut.TypeError("_Delay.__match_args__ must be a tuple")  #145 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_27) < 1:  #145 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Delay' only supports %s)" % (_coconut.len(_coconut_match_temp_27),))  #145 (line in Coconut source)
                                _coconut_match_temp_28 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_27[0], _coconut_sentinel)  #145 (line in Coconut source)
                                if _coconut_match_temp_28 is not _coconut_sentinel:  #145 (line in Coconut source)
                                    _coconut_match_set_name_thunk = _coconut_match_temp_28  #145 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #145 (line in Coconut source)
                            if _coconut_case_match_check_0:  #145 (line in Coconut source)
                                if _coconut_match_set_name_thunk is not _coconut_sentinel:  #145 (line in Coconut source)
                                    thunk = _coconut_match_set_name_thunk  #145 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #145 (line in Coconut source)
                try:  #146 (line in Coconut source)
                    _coconut_tre_check_0 = _pull is _coconut_recursive_func_10  #146 (line in Coconut source)
                except _coconut.NameError:  #146 (line in Coconut source)
                    _coconut_tre_check_0 = False  #146 (line in Coconut source)
                if _coconut_tre_check_0:  #146 (line in Coconut source)
                    (node, stack,) = (asLogic(thunk()), stack,)  #146 (line in Coconut source)
                    continue  #146 (line in Coconut source)
                else:  #146 (line in Coconut source)
                    return _coconut_tail_call(_pull, asLogic(thunk()), stack)  #146 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #147 (line in Coconut source)
            if TYPE_CHECKING:  #147 (line in Coconut source)
                left = _coconut_sentinel  #147 (line in Coconut source)
                right = _coconut_sentinel  #147 (line in Coconut source)
            _coconut_match_temp_30 = _Alt  #147 (line in Coconut source)
            _coconut_match_temp_29 = _coconut.getattr(_coconut_match_temp_30, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_30)  #147 (line in Coconut source)
            _coconut_case_match_check_0 = True  #147 (line in Coconut source)
            if _coconut_case_match_check_0:  #147 (line in Coconut source)
                _coconut_case_match_check_0 = False  #147 (line in Coconut source)
                if not _coconut_case_match_check_0:  #147 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_sentinel  #147 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_sentinel  #147 (line in Coconut source)
                    if (_coconut_match_temp_29) and (_coconut.isinstance(_coconut_case_match_to_0, _Alt)) and (_coconut.len(_coconut_case_match_to_0) >= 2):  #147 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_case_match_to_0[0]  #147 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_case_match_to_0[1]  #147 (line in Coconut source)
                        _coconut_match_temp_31 = (_coconut.len(_coconut_case_match_to_0) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 2 else _coconut.len(_coconut_case_match_to_0) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 2  #147 (line in Coconut source)
                        if _coconut_match_temp_31:  #147 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #147 (line in Coconut source)
                    if _coconut_case_match_check_0:  #147 (line in Coconut source)
                        if _coconut_match_set_name_left is not _coconut_sentinel:  #147 (line in Coconut source)
                            left = _coconut_match_set_name_left  #147 (line in Coconut source)
                        if _coconut_match_set_name_right is not _coconut_sentinel:  #147 (line in Coconut source)
                            right = _coconut_match_set_name_right  #147 (line in Coconut source)

                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #147 (line in Coconut source)
                    if (not _coconut_match_temp_29) and (_coconut.isinstance(_coconut_case_match_to_0, _Alt)):  #147 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_self_match(_Alt, _coconut_case_match_to_0)  # type: _coconut.bool  #147 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #147 (line in Coconut source)
                    if _coconut_case_match_check_0:  #147 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #147 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #147 (line in Coconut source)
                            if _coconut_match_temp_32:  #147 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Alt' only supports 1)")  #147 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #147 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #147 (line in Coconut source)
                            _coconut_match_set_name_left = _coconut_sentinel  #147 (line in Coconut source)
                            _coconut_match_set_name_right = _coconut_sentinel  #147 (line in Coconut source)
                            if not _coconut_match_temp_32:  #147 (line in Coconut source)
                                _coconut_match_temp_33 = _coconut.getattr(_Alt, '__match_args__', ())  # type: _coconut.typing.Any  #147 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_33, _coconut.tuple):  #147 (line in Coconut source)
                                    raise _coconut.TypeError("_Alt.__match_args__ must be a tuple")  #147 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_33) < 2:  #147 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Alt' only supports %s)" % (_coconut.len(_coconut_match_temp_33),))  #147 (line in Coconut source)
                                _coconut_match_temp_34 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_33[0], _coconut_sentinel)  #147 (line in Coconut source)
                                _coconut_match_temp_35 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_33[1], _coconut_sentinel)  #147 (line in Coconut source)
                                if (_coconut_match_temp_34 is not _coconut_sentinel) and (_coconut_match_temp_35 is not _coconut_sentinel):  #147 (line in Coconut source)
                                    _coconut_match_set_name_left = _coconut_match_temp_34  #147 (line in Coconut source)
                                    _coconut_match_set_name_right = _coconut_match_temp_35  #147 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #147 (line in Coconut source)
                            if _coconut_case_match_check_0:  #147 (line in Coconut source)
                                if _coconut_match_set_name_left is not _coconut_sentinel:  #147 (line in Coconut source)
                                    left = _coconut_match_set_name_left  #147 (line in Coconut source)
                                if _coconut_match_set_name_right is not _coconut_sentinel:  #147 (line in Coconut source)
                                    right = _coconut_match_set_name_right  #147 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #147 (line in Coconut source)
                try:  #148 (line in Coconut source)
                    _coconut_tre_check_0 = _pull is _coconut_recursive_func_10  #148 (line in Coconut source)
                except _coconut.NameError:  #148 (line in Coconut source)
                    _coconut_tre_check_0 = False  #148 (line in Coconut source)
                if _coconut_tre_check_0:  #148 (line in Coconut source)
                    (node, stack,) = (left, (_AltK(right), stack),)  #148 (line in Coconut source)
                    continue  #148 (line in Coconut source)
                else:  #148 (line in Coconut source)
                    return _coconut_tail_call(_pull, left, (_AltK(right), stack))  #148 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #149 (line in Coconut source)
            if TYPE_CHECKING:  #149 (line in Coconut source)
                first = _coconut_sentinel  #149 (line in Coconut source)
                second = _coconut_sentinel  #149 (line in Coconut source)
            _coconut_match_temp_37 = _Interleave  #149 (line in Coconut source)
            _coconut_match_temp_36 = _coconut.getattr(_coconut_match_temp_37, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_37)  #149 (line in Coconut source)
            _coconut_case_match_check_0 = True  #149 (line in Coconut source)
            if _coconut_case_match_check_0:  #149 (line in Coconut source)
                _coconut_case_match_check_0 = False  #149 (line in Coconut source)
                if not _coconut_case_match_check_0:  #149 (line in Coconut source)
                    _coconut_match_set_name_first = _coconut_sentinel  #149 (line in Coconut source)
                    _coconut_match_set_name_second = _coconut_sentinel  #149 (line in Coconut source)
                    if (_coconut_match_temp_36) and (_coconut.isinstance(_coconut_case_match_to_0, _Interleave)) and (_coconut.len(_coconut_case_match_to_0) >= 2):  #149 (line in Coconut source)
                        _coconut_match_set_name_first = _coconut_case_match_to_0[0]  #149 (line in Coconut source)
                        _coconut_match_set_name_second = _coconut_case_match_to_0[1]  #149 (line in Coconut source)
                        _coconut_match_temp_38 = (_coconut.len(_coconut_case_match_to_0) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 2 else _coconut.len(_coconut_case_match_to_0) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 2  #149 (line in Coconut source)
                        if _coconut_match_temp_38:  #149 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #149 (line in Coconut source)
                    if _coconut_case_match_check_0:  #149 (line in Coconut source)
                        if _coconut_match_set_name_first is not _coconut_sentinel:  #149 (line in Coconut source)
                            first = _coconut_match_set_name_first  #149 (line in Coconut source)
                        if _coconut_match_set_name_second is not _coconut_sentinel:  #149 (line in Coconut source)
                            second = _coconut_match_set_name_second  #149 (line in Coconut source)

                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #149 (line in Coconut source)
                    if (not _coconut_match_temp_36) and (_coconut.isinstance(_coconut_case_match_to_0, _Interleave)):  #149 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_self_match(_Interleave, _coconut_case_match_to_0)  # type: _coconut.bool  #149 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #149 (line in Coconut source)
                    if _coconut_case_match_check_0:  #149 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #149 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #149 (line in Coconut source)
                            if _coconut_match_temp_39:  #149 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Interleave' only supports 1)")  #149 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #149 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #149 (line in Coconut source)
                            _coconut_match_set_name_first = _coconut_sentinel  #149 (line in Coconut source)
                            _coconut_match_set_name_second = _coconut_sentinel  #149 (line in Coconut source)
                            if not _coconut_match_temp_39:  #149 (line in Coconut source)
                                _coconut_match_temp_40 = _coconut.getattr(_Interleave, '__match_args__', ())  # type: _coconut.typing.Any  #149 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_40, _coconut.tuple):  #149 (line in Coconut source)
                                    raise _coconut.TypeError("_Interleave.__match_args__ must be a tuple")  #149 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_40) < 2:  #149 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Interleave' only supports %s)" % (_coconut.len(_coconut_match_temp_40),))  #149 (line in Coconut source)
                                _coconut_match_temp_41 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_40[0], _coconut_sentinel)  #149 (line in Coconut source)
                                _coconut_match_temp_42 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_40[1], _coconut_sentinel)  #149 (line in Coconut source)
                                if (_coconut_match_temp_41 is not _coconut_sentinel) and (_coconut_match_temp_42 is not _coconut_sentinel):  #149 (line in Coconut source)
                                    _coconut_match_set_name_first = _coconut_match_temp_41  #149 (line in Coconut source)
                                    _coconut_match_set_name_second = _coconut_match_temp_42  #149 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #149 (line in Coconut source)
                            if _coconut_case_match_check_0:  #149 (line in Coconut source)
                                if _coconut_match_set_name_first is not _coconut_sentinel:  #149 (line in Coconut source)
                                    first = _coconut_match_set_name_first  #149 (line in Coconut source)
                                if _coconut_match_set_name_second is not _coconut_sentinel:  #149 (line in Coconut source)
                                    second = _coconut_match_set_name_second  #149 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #149 (line in Coconut source)
                try:  #150 (line in Coconut source)
                    _coconut_tre_check_0 = _pull is _coconut_recursive_func_10  #150 (line in Coconut source)
                except _coconut.NameError:  #150 (line in Coconut source)
                    _coconut_tre_check_0 = False  #150 (line in Coconut source)
                if _coconut_tre_check_0:  #150 (line in Coconut source)
                    (node, stack,) = (first, (_InterleaveK(second), stack),)  #150 (line in Coconut source)
                    continue  #150 (line in Coconut source)
                else:  #150 (line in Coconut source)
                    return _coconut_tail_call(_pull, first, (_InterleaveK(second), stack))  #150 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #151 (line in Coconut source)
            if TYPE_CHECKING:  #151 (line in Coconut source)
                m = _coconut_sentinel  #151 (line in Coconut source)
                func = _coconut_sentinel  #151 (line in Coconut source)
            _coconut_match_temp_44 = _Bind  #151 (line in Coconut source)
            _coconut_match_temp_43 = _coconut.getattr(_coconut_match_temp_44, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_44)  #151 (line in Coconut source)
            _coconut_case_match_check_0 = True  #151 (line in Coconut source)
            if _coconut_case_match_check_0:  #151 (line in Coconut source)
                _coconut_case_match_check_0 = False  #151 (line in Coconut source)
                if not _coconut_case_match_check_0:  #151 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #151 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #151 (line in Coconut source)
                    if (_coconut_match_temp_43) and (_coconut.isinstance(_coconut_case_match_to_0, _Bind)) and (_coconut.len(_coconut_case_match_to_0) >= 2):  #151 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_case_match_to_0[0]  #151 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_case_match_to_0[1]  #151 (line in Coconut source)
                        _coconut_match_temp_45 = (_coconut.len(_coconut_case_match_to_0) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 2 else _coconut.len(_coconut_case_match_to_0) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 2  #151 (line in Coconut source)
                        if _coconut_match_temp_45:  #151 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #151 (line in Coconut source)
                    if _coconut_case_match_check_0:  #151 (line in Coconut source)
                        if _coconut_match_set_name_m is not _coconut_sentinel:  #151 (line in Coconut source)
                            m = _coconut_match_set_name_m  #151 (line in Coconut source)
                        if _coconut_match_set_name_func is not _coconut_sentinel:  #151 (line in Coconut source)
                            func = _coconut_match_set_name_func  #151 (line in Coconut source)

                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #151 (line in Coconut source)
                    if (not _coconut_match_temp_43) and (_coconut.isinstance(_coconut_case_match_to_0, _Bind)):  #151 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_self_match(_Bind, _coconut_case_match_to_0)  # type: _coconut.bool  #151 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #151 (line in Coconut source)
                    if _coconut_case_match_check_0:  #151 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #151 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #151 (line in Coconut source)
                            if _coconut_match_temp_46:  #151 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Bind' only supports 1)")  #151 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #151 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #151 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_sentinel  #151 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_sentinel  #151 (line in Coconut source)
                            if not _coconut_match_temp_46:  #151 (line in Coconut source)
                                _coconut_match_temp_47 = _coconut.getattr(_Bind, '__match_args__', ())  # type: _coconut.typing.Any  #151 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_47, _coconut.tuple):  #151 (line in Coconut source)
                                    raise _coconut.TypeError("_Bind.__match_args__ must be a tuple")  #151 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_47) < 2:  #151 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Bind' only supports %s)" % (_coconut.len(_coconut_match_temp_47),))  #151 (line in Coconut source)
                                _coconut_match_temp_48 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_47[0], _coconut_sentinel)  #151 (line in Coconut source)
                                _coconut_match_temp_49 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_47[1], _coconut_sentinel)  #151 (line in Coconut source)
                                if (_coconut_match_temp_48 is not _coconut_sentinel) and (_coconut_match_temp_49 is not _coconut_sentinel):  #151 (line in Coconut source)
                                    _coconut_match_set_name_m = _coconut_match_temp_48  #151 (line in Coconut source)
                                    _coconut_match_set_name_func = _coconut_match_temp_49  #151 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #151 (line in Coconut source)
                            if _coconut_case_match_check_0:  #151 (line in Coconut source)
                                if _coconut_match_set_name_m is not _coconut_sentinel:  #151 (line in Coconut source)
                                    m = _coconut_match_set_name_m  #151 (line in Coconut source)
                                if _coconut_match_set_name_func is not _coconut_sentinel:  #151 (line in Coconut source)
                                    func = _coconut_match_set_name_func  #151 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #151 (line in Coconut source)
                try:  #152 (line in Coconut source)
                    _coconut_tre_check_0 = _pull is _coconut_recursive_func_10  #152 (line in Coconut source)
                except _coconut.NameError:  #152 (line in Coconut source)
                    _coconut_tre_check_0 = False  #152 (line in Coconut source)
                if _coconut_tre_check_0:  #152 (line in Coconut source)
                    (node, stack,) = (m, (_BindK(func), stack),)  #152 (line in Coconut source)
                    continue  #152 (line in Coconut source)
                else:  #152 (line in Coconut source)
                    return _coconut_tail_call(_pull, m, (_BindK(func), stack))  #152 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #153 (line in Coconut source)
            if TYPE_CHECKING:  #153 (line in Coconut source)
                fair_m = _coconut_sentinel  #153 (line in Coconut source)
                fair_func = _coconut_sentinel  #153 (line in Coconut source)
            _coconut_match_temp_51 = _FairBind  #153 (line in Coconut source)
            _coconut_match_temp_50 = _coconut.getattr(_coconut_match_temp_51, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_51, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_51)  #153 (line in Coconut source)
            _coconut_case_match_check_0 = True  #153 (line in Coconut source)
            if _coconut_case_match_check_0:  #153 (line in Coconut source)
                _coconut_case_match_check_0 = False  #153 (line in Coconut source)
                if not _coconut_case_match_check_0:  #153 (line in Coconut source)
                    _coconut_match_set_name_fair_m = _coconut_sentinel  #153 (line in Coconut source)
                    _coconut_match_set_name_fair_func = _coconut_sentinel  #153 (line in Coconut source)
                    if (_coconut_match_temp_50) and (_coconut.isinstance(_coconut_case_match_to_0, _FairBind)) and (_coconut.len(_coconut_case_match_to_0) >= 2):  #153 (line in Coconut source)
                        _coconut_match_set_name_fair_m = _coconut_case_match_to_0[0]  #153 (line in Coconut source)
                        _coconut_match_set_name_fair_func = _coconut_case_match_to_0[1]  #153 (line in Coconut source)
                        _coconut_match_temp_52 = (_coconut.len(_coconut_case_match_to_0) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 2 else _coconut.len(_coconut_case_match_to_0) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 2  #153 (line in Coconut source)
                        if _coconut_match_temp_52:  #153 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #153 (line in Coconut source)
                    if _coconut_case_match_check_0:  #153 (line in Coconut source)
                        if _coconut_match_set_name_fair_m is not _coconut_sentinel:  #153 (line in Coconut source)
                            fair_m = _coconut_match_set_name_fair_m  #153 (line in Coconut source)
                        if _coconut_match_set_name_fair_func is not _coconut_sentinel:  #153 (line in Coconut source)
                            fair_func = _coconut_match_set_name_fair_func  #153 (line in Coconut source)

                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #153 (line in Coconut source)
                    if (not _coconut_match_temp_50) and (_coconut.isinstance(_coconut_case_match_to_0, _FairBind)):  #153 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_self_match(_FairBind, _coconut_case_match_to_0)  # type: _coconut.bool  #153 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #153 (line in Coconut source)
                    if _coconut_case_match_check_0:  #153 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #153 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #153 (line in Coconut source)
                            if _coconut_match_temp_53:  #153 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_FairBind' only supports 1)")  #153 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #153 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #153 (line in Coconut source)
                            _coconut_match_set_name_fair_m = _coconut_sentinel  #153 (line in Coconut source)
                            _coconut_match_set_name_fair_func = _coconut_sentinel  #153 (line in Coconut source)
                            if not _coconut_match_temp_53:  #153 (line in Coconut source)
                                _coconut_match_temp_54 = _coconut.getattr(_FairBind, '__match_args__', ())  # type: _coconut.typing.Any  #153 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_54, _coconut.tuple):  #153 (line in Coconut source)
                                    raise _coconut.TypeError("_FairBind.__match_args__ must be a tuple")  #153 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_54) < 2:  #153 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_FairBind' only supports %s)" % (_coconut.len(_coconut_match_temp_54),))  #153 (line in Coconut source)
                                _coconut_match_temp_55 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_54[0], _coconut_sentinel)  #153 (line in Coconut source)
                                _coconut_match_temp_56 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_54[1], _coconut_sentinel)  #153 (line in Coconut source)
                                if (_coconut_match_temp_55 is not _coconut_sentinel) and (_coconut_match_temp_56 is not _coconut_sentinel):  #153 (line in Coconut source)
                                    _coconut_match_set_name_fair_m = _coconut_match_temp_55  #153 (line in Coconut source)
                                    _coconut_match_set_name_fair_func = _coconut_match_temp_56  #153 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #153 (line in Coconut source)
                            if _coconut_case_match_check_0:  #153 (line in Coconut source)
                                if _coconut_match_set_name_fair_m is not _coconut_sentinel:  #153 (line in Coconut source)
                                    fair_m = _coconut_match_set_name_fair_m  #153 (line in Coconut source)
                                if _coconut_match_set_name_fair_func is not _coconut_sentinel:  #153 (line in Coconut source)
                                    fair_func = _coconut_match_set_name_fair_func  #153 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #153 (line in Coconut source)
                try:  #154 (line in Coconut source)
                    _coconut_tre_check_0 = _pull is _coconut_recursive_func_10  #154 (line in Coconut source)
                except _coconut.NameError:  #154 (line in Coconut source)
                    _coconut_tre_check_0 = False  #154 (line in Coconut source)
                if _coconut_tre_check_0:  #154 (line in Coconut source)
                    (node, stack,) = (fair_m, (_FairBindK(fair_func), stack),)  #154 (line in Coconut source)
                    continue  #154 (line in Coconut source)
                else:  #154 (line in Coconut source)
                    return _coconut_tail_call(_pull, fair_m, (_FairBindK(fair_func), stack))  #154 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #135 (line in Coconut source)
            if TYPE_CHECKING:  #135 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _Source):  #135 (line in Coconut source)
                    _coconut.match_already_handled()  #135 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _Iter):  #135 (line in Coconut source)
                    _coconut.match_already_handled()  #135 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _Pure):  #135 (line in Coconut source)
                    _coconut.match_already_handled()  #135 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _Empty):  #135 (line in Coconut source)
                    _coconut.match_already_handled()  #135 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _Delay):  #135 (line in Coconut source)
                    _coconut.match_already_handled()  #135 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _Alt):  #135 (line in Coconut source)
                    _coconut.match_already_handled()  #135 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _Interleave):  #135 (line in Coconut source)
                    _coconut.match_already_handled()  #135 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _Bind):  #135 (line in Coconut source)
                    _coconut.match_already_handled()  #135 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _FairBind):  #135 (line in Coconut source)
                    _coconut.match_already_handled()  #135 (line in Coconut source)
                else:  #135 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #135 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #135 (line in Coconut source)

        raise TypeError("not a Logic computation: {_coconut_format_0!r}".format(_coconut_format_0=(node)))  #155 (line in Coconut source)
        return None  #134 (line in Coconut source)


_coconut_recursive_func_10 = _pull  #134 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pull)  #134 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def _answer(x: T.Any, rest: Logic, stack: _Stack) -> T.Tuple[T.Any, Logic]:  #158 (line in Coconut source)
    while True:  #158 (line in Coconut source)
        if not stack:  #159 (line in Coconut source)
            return (x, rest)  #160 (line in Coconut source)
        frame, above = stack  #161 (line in Coconut source)
        if x is _end:  #162 (line in Coconut source)
# an exhausted left side of <|> or interleave leaves the right side;
#  an exhausted m leaves m >>= f with nothing
            _coconut_case_match_to_1 = frame  #165 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #166 (line in Coconut source)
            if TYPE_CHECKING:  #166 (line in Coconut source)
                right = _coconut_sentinel  #166 (line in Coconut source)
            _coconut_match_temp_58 = _AltK  #166 (line in Coconut source)
            _coconut_match_temp_57 = _coconut.getattr(_coconut_match_temp_58, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_58)  #166 (line in Coconut source)
            _coconut_case_match_check_1 = True  #166 (line in Coconut source)
            if _coconut_case_match_check_1:  #166 (line in Coconut source)
                _coconut_case_match_check_1 = False  #166 (line in Coconut source)
                if not _coconut_case_match_check_1:  #166 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_sentinel  #166 (line in Coconut source)
                    if (_coconut_match_temp_57) and (_coconut.isinstance(_coconut_case_match_to_1, _AltK)) and (_coconut.len(_coconut_case_match_to_1) >= 1):  #166 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_case_match_to_1[0]  #166 (line in Coconut source)
                        _coconut_match_temp_59 = (_coconut.len(_coconut_case_match_to_1) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 1 else _coconut.len(_coconut_case_match_to_1) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_case_match_to_1[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_case_match_to_1) == 1  #166 (line in Coconut source)
                        if _coconut_match_temp_59:  #166 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #166 (line in Coconut source)
                    if _coconut_case_match_check_1:  #166 (line in Coconut source)
                        if _coconut_match_set_name_right is not _coconut_sentinel:  #166 (line in Coconut source)
                            right = _coconut_match_set_name_right  #166 (line in Coconut source)

                if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #166 (line in Coconut source)
                    if (not _coconut_match_temp_57) and (_coconut.isinstance(_coconut_case_match_to_1, _AltK)):  #166 (line in Coconut source)
                        _coconut_match_temp_60 = _coconut_self_match(_AltK, _coconut_case_match_to_1)  # type: _coconut.bool  #166 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #166 (line in Coconut source)
                    if _coconut_case_match_check_1:  #166 (line in Coconut source)
                        _coconut_case_match_check_1 = False  #166 (line in Coconut source)
                        if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #166 (line in Coconut source)
                            _coconut_match_set_name_right = _coconut_sentinel  #166 (line in Coconut source)
                            if _coconut_match_temp_60:  #166 (line in Coconut source)
                                _coconut_match_set_name_right = _coconut_case_match_to_1  #166 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #166 (line in Coconut source)
                            if _coconut_case_match_check_1:  #166 (line in Coconut source)
                                if _coconut_match_set_name_right is not _coconut_sentinel:  #166 (line in Coconut source)
                                    right = _coconut_match_set_name_right  #166 (line in Coconut source)

                        if not _coconut_case_match_check_1:  #166 (line in Coconut source)
                            _coconut_match_set_name_right = _coconut_sentinel  #166 (line in Coconut source)
                            if not _coconut_match_temp_60:  #166 (line in Coconut source)
                                _coconut_match_temp_61 = _coconut.getattr(_AltK, '__match_args__', ())  # type: _coconut.typing.Any  #166 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_61, _coconut.tuple):  #166 (line in Coconut source)
                                    raise _coconut.TypeError("_AltK.__match_args__ must be a tuple")  #166 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_61) < 1:  #166 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_AltK' only supports %s)" % (_coconut.len(_coconut_match_temp_61),))  #166 (line in Coconut source)
                                _coconut_match_temp_62 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_61[0], _coconut_sentinel)  #166 (line in Coconut source)
                                if _coconut_match_temp_62 is not _coconut_sentinel:  #166 (line in Coconut source)
                                    _coconut_match_set_name_right = _coconut_match_temp_62  #166 (line in Coconut source)
                                    _coconut_case_match_check_1 = True  #166 (line in Coconut source)
                            if _coconut_case_match_check_1:  #166 (line in Coconut source)
                                if _coconut_match_set_name_right is not _coconut_sentinel:  #166 (line in Coconut source)
                                    right = _coconut_match_set_name_right  #166 (line in Coconut source)




            if _coconut_case_match_check_1 is True:  #166 (line in Coconut source)
                return _coconut_tail_call(_pull, right, above)  #167 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #168 (line in Coconut source)
                if TYPE_CHECKING:  #168 (line in Coconut source)
                    second = _coconut_sentinel  #168 (line in Coconut source)
                _coconut_match_temp_64 = _InterleaveK  #168 (line in Coconut source)
                _coconut_match_temp_63 = _coconut.getattr(_coconut_match_temp_64, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_64)  #168 (line in Coconut source)
                _coconut_case_match_check_1 = True  #168 (line in Coconut source)
                if _coconut_case_match_check_1:  #168 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #168 (line in Coconut source)
                    if not _coconut_case_match_check_1:  #168 (line in Coconut source)
                        _coconut_match_set_name_second = _coconut_sentinel  #168 (line in Coconut source)
                        if (_coconut_match_temp_63) and (_coconut.isinstance(_coconut_case_match_to_1, _InterleaveK)) and (_coconut.len(_coconut_case_match_to_1) >= 1):  #168 (line in Coconut source)
                            _coconut_match_set_name_second = _coconut_case_match_to_1[0]  #168 (line in Coconut source)
                            _coconut_match_temp_65 = (_coconut.len(_coconut_case_match_to_1) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 1 else _coconut.len(_coconut_case_match_to_1) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_case_match_to_1[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_case_match_to_1) == 1  #168 (line in Coconut source)
                            if _coconut_match_temp_65:  #168 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #168 (line in Coconut source)
                        if _coconut_case_match_check_1:  #168 (line in Coconut source)
                            if _coconut_match_set_name_second is not _coconut_sentinel:  #168 (line in Coconut source)
                                second = _coconut_match_set_name_second  #168 (line in Coconut source)

                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #168 (line in Coconut source)
                        if (not _coconut_match_temp_63) and (_coconut.isinstance(_coconut_case_match_to_1, _InterleaveK)):  #168 (line in Coconut source)
                            _coconut_match_temp_66 = _coconut_self_match(_InterleaveK, _coconut_case_match_to_1)  # type: _coconut.bool  #168 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #168 (line in Coconut source)
                        if _coconut_case_match_check_1:  #168 (line in Coconut source)
                            _coconut_case_match_check_1 = False  #168 (line in Coconut source)
                            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #168 (line in Coconut source)
                                _coconut_match_set_name_second = _coconut_sentinel  #168 (line in Coconut source)
                                if _coconut_match_temp_66:  #168 (line in Coconut source)
                                    _coconut_match_set_name_second = _coconut_case_match_to_1  #168 (line in Coconut source)
                                    _coconut_case_match_check_1 = True  #168 (line in Coconut source)
                                if _coconut_case_match_check_1:  #168 (line in Coconut source)
                                    if _coconut_match_set_name_second is not _coconut_sentinel:  #168 (line in Coconut source)
                                        second = _coconut_match_set_name_second  #168 (line in Coconut source)

                            if not _coconut_case_match_check_1:  #168 (line in Coconut source)
                                _coconut_match_set_name_second = _coconut_sentinel  #168 (line in Coconut source)
                                if not _coconut_match_temp_66:  #168 (line in Coconut source)
                                    _coconut_match_temp_67 = _coconut.getattr(_InterleaveK, '__match_args__', ())  # type: _coconut.typing.Any  #168 (line in Coconut source)
                                    if not _coconut.isinstance(_coconut_match_temp_67, _coconut.tuple):  #168 (line in Coconut source)
                                        raise _coconut.TypeError("_InterleaveK.__match_args__ must be a tuple")  #168 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_67) < 1:  #168 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_InterleaveK' only supports %s)" % (_coconut.len(_coconut_match_temp_67),))  #168 (line in Coconut source)
                                    _coconut_match_temp_68 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_67[0], _coconut_sentinel)  #168 (line in Coconut source)
                                    if _coconut_match_temp_68 is not _coconut_sentinel:  #168 (line in Coconut source)
                                        _coconut_match_set_name_second = _coconut_match_temp_68  #168 (line in Coconut source)
                                        _coconut_case_match_check_1 = True  #168 (line in Coconut source)
                                if _coconut_case_match_check_1:  #168 (line in Coconut source)
                                    if _coconut_match_set_name_second is not _coconut_sentinel:  #168 (line in Coconut source)
                                        second = _coconut_match_set_name_second  #168 (line in Coconut source)




                if _coconut_case_match_check_1 is True:  #168 (line in Coconut source)
                    return _coconut_tail_call(_pull, second, above)  #169 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #165 (line in Coconut source)
                if TYPE_CHECKING:  #165 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, _AltK):  #165 (line in Coconut source)
                        _coconut.match_already_handled()  #165 (line in Coconut source)
                    elif _coconut.isinstance(_coconut_case_match_to_1, _InterleaveK):  #165 (line in Coconut source)
                        _coconut.match_already_handled()  #165 (line in Coconut source)
                    else:  #165 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_1)  #165 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_1)  #165 (line in Coconut source)

            try:  #170 (line in Coconut source)
                _coconut_tre_check_0 = _answer is _coconut_recursive_func_11  #170 (line in Coconut source)
            except _coconut.NameError:  #170 (line in Coconut source)
                _coconut_tre_check_0 = False  #170 (line in Coconut source)
            if _coconut_tre_check_0:  #170 (line in Coconut source)
                (x, rest, stack,) = (x, rest, above,)  #170 (line in Coconut source)
                continue  #170 (line in Coconut source)
            else:  #170 (line in Coconut source)
                return _coconut_tail_call(_answer, x, rest, above)  #170 (line in Coconut source)

        _coconut_case_match_to_2 = frame  #171 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #172 (line in Coconut source)
        if TYPE_CHECKING:  #172 (line in Coconut source)
            alt_right = _coconut_sentinel  #172 (line in Coconut source)
        _coconut_match_temp_70 = _AltK  #172 (line in Coconut source)
        _coconut_match_temp_69 = _coconut.getattr(_coconut_match_temp_70, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_70, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_70)  #172 (line in Coconut source)
        _coconut_case_match_check_2 = True  #172 (line in Coconut source)
        if _coconut_case_match_check_2:  #172 (line in Coconut source)
            _coconut_case_match_check_2 = False  #172 (line in Coconut source)
            if not _coconut_case_match_check_2:  #172 (line in Coconut source)
                _coconut_match_set_name_alt_right = _coconut_sentinel  #172 (line in Coconut source)
                if (_coconut_match_temp_69) and (_coconut.isinstance(_coconut_case_match_to_2, _AltK)) and (_coconut.len(_coconut_case_match_to_2) >= 1):  #172 (line in Coconut source)
                    _coconut_match_set_name_alt_right = _coconut_case_match_to_2[0]  #172 (line in Coconut source)
                    _coconut_match_temp_71 = (_coconut.len(_coconut_case_match_to_2) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 1 else _coconut.len(_coconut_case_match_to_2) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_case_match_to_2[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_case_match_to_2) == 1  #172 (line in Coconut source)
                    if _coconut_match_temp_71:  #172 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #172 (line in Coconut source)
                if _coconut_case_match_check_2:  #172 (line in Coconut source)
                    if _coconut_match_set_name_alt_right is not _coconut_sentinel:  #172 (line in Coconut source)
                        alt_right = _coconut_match_set_name_alt_right  #172 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #172 (line in Coconut source)
                if (not _coconut_match_temp_69) and (_coconut.isinstance(_coconut_case_match_to_2, _AltK)):  #172 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_self_match(_AltK, _coconut_case_match_to_2)  # type: _coconut.bool  #172 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #172 (line in Coconut source)
                if _coconut_case_match_check_2:  #172 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #172 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #172 (line in Coconut source)
                        _coconut_match_set_name_alt_right = _coconut_sentinel  #172 (line in Coconut source)
                        if _coconut_match_temp_72:  #172 (line in Coconut source)
                            _coconut_match_set_name_alt_right = _coconut_case_match_to_2  #172 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #172 (line in Coconut source)
                        if _coconut_case_match_check_2:  #172 (line in Coconut source)
                            if _coconut_match_set_name_alt_right is not _coconut_sentinel:  #172 (line in Coconut source)
                                alt_right = _coconut_match_set_name_alt_right  #172 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #172 (line in Coconut source)
                        _coconut_match_set_name_alt_right = _coconut_sentinel  #172 (line in Coconut source)
                        if not _coconut_match_temp_72:  #172 (line in Coconut source)
                            _coconut_match_temp_73 = _coconut.getattr(_AltK, '__match_args__', ())  # type: _coconut.typing.Any  #172 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_73, _coconut.tuple):  #172 (line in Coconut source)
                                raise _coconut.TypeError("_AltK.__match_args__ must be a tuple")  #172 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_73) < 1:  #172 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_AltK' only supports %s)" % (_coconut.len(_coconut_match_temp_73),))  #172 (line in Coconut source)
                            _coconut_match_temp_74 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_73[0], _coconut_sentinel)  #172 (line in Coconut source)
                            if _coconut_match_temp_74 is not _coconut_sentinel:  #172 (line in Coconut source)
                                _coconut_match_set_name_alt_right = _coconut_match_temp_74  #172 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #172 (line in Coconut source)
                        if _coconut_case_match_check_2:  #172 (line in Coconut source)
                            if _coconut_match_set_name_alt_right is not _coconut_sentinel:  #172 (line in Coconut source)
                                alt_right = _coconut_match_set_name_alt_right  #172 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #172 (line in Coconut source)
            try:  #173 (line in Coconut source)
                _coconut_tre_check_0 = _answer is _coconut_recursive_func_11  #173 (line in Coconut source)
            except _coconut.NameError:  #173 (line in Coconut source)
                _coconut_tre_check_0 = False  #173 (line in Coconut source)
            if _coconut_tre_check_0:  #173 (line in Coconut source)
                (x, rest, stack,) = (x, _alt(rest, alt_right), above,)  #173 (line in Coconut source)
                continue  #173 (line in Coconut source)
            else:  #173 (line in Coconut source)
                return _coconut_tail_call(_answer, x, _alt(rest, alt_right), above)  #173 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #174 (line in Coconut source)
            if TYPE_CHECKING:  #174 (line in Coconut source)
                other = _coconut_sentinel  #174 (line in Coconut source)
            _coconut_match_temp_76 = _InterleaveK  #174 (line in Coconut source)
            _coconut_match_temp_75 = _coconut.getattr(_coconut_match_temp_76, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_76, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_76)  #174 (line in Coconut source)
            _coconut_case_match_check_2 = True  #174 (line in Coconut source)
            if _coconut_case_match_check_2:  #174 (line in Coconut source)
                _coconut_case_match_check_2 = False  #174 (line in Coconut source)
                if not _coconut_case_match_check_2:  #174 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_sentinel  #174 (line in Coconut source)
                    if (_coconut_match_temp_75) and (_coconut.isinstance(_coconut_case_match_to_2, _InterleaveK)) and (_coconut.len(_coconut_case_match_to_2) >= 1):  #174 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_case_match_to_2[0]  #174 (line in Coconut source)
                        _coconut_match_temp_77 = (_coconut.len(_coconut_case_match_to_2) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 1 else _coconut.len(_coconut_case_match_to_2) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_case_match_to_2[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_case_match_to_2) == 1  #174 (line in Coconut source)
                        if _coconut_match_temp_77:  #174 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #174 (line in Coconut source)
                    if _coconut_case_match_check_2:  #174 (line in Coconut source)
                        if _coconut_match_set_name_other is not _coconut_sentinel:  #174 (line in Coconut source)
                            other = _coconut_match_set_name_other  #174 (line in Coconut source)
# interleave m1 m2 = a <|> interleave m2 m1' where Just (a, m1') = msplit m1
                if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #174 (line in Coconut source)
                    if (not _coconut_match_temp_75) and (_coconut.isinstance(_coconut_case_match_to_2, _InterleaveK)):  #174 (line in Coconut source)
                        _coconut_match_temp_78 = _coconut_self_match(_InterleaveK, _coconut_case_match_to_2)  # type: _coconut.bool  #174 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #174 (line in Coconut source)
                    if _coconut_case_match_check_2:  #174 (line in Coconut source)
                        _coconut_case_match_check_2 = False  #174 (line in Coconut source)
                        if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #174 (line in Coconut source)
                            _coconut_match_set_name_other = _coconut_sentinel  #174 (line in Coconut source)
                            if _coconut_match_temp_78:  #174 (line in Coconut source)
                                _coconut_match_set_name_other = _coconut_case_match_to_2  #174 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #174 (line in Coconut source)
                            if _coconut_case_match_check_2:  #174 (line in Coconut source)
                                if _coconut_match_set_name_other is not _coconut_sentinel:  #174 (line in Coconut source)
                                    other = _coconut_match_set_name_other  #174 (line in Coconut source)

                        if not _coconut_case_match_check_2:  #174 (line in Coconut source)
                            _coconut_match_set_name_other = _coconut_sentinel  #174 (line in Coconut source)
                            if not _coconut_match_temp_78:  #174 (line in Coconut source)
                                _coconut_match_temp_79 = _coconut.getattr(_InterleaveK, '__match_args__', ())  # type: _coconut.typing.Any  #174 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_79, _coconut.tuple):  #174 (line in Coconut source)
                                    raise _coconut.TypeError("_InterleaveK.__match_args__ must be a tuple")  #174 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_79) < 1:  #174 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_InterleaveK' only supports %s)" % (_coconut.len(_coconut_match_temp_79),))  #174 (line in Coconut source)
                                _coconut_match_temp_80 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_79[0], _coconut_sentinel)  #174 (line in Coconut source)
                                if _coconut_match_temp_80 is not _coconut_sentinel:  #174 (line in Coconut source)
                                    _coconut_match_set_name_other = _coconut_match_temp_80  #174 (line in Coconut source)
                                    _coconut_case_match_check_2 = True  #174 (line in Coconut source)
                            if _coconut_case_match_check_2:  #174 (line in Coconut source)
                                if _coconut_match_set_name_other is not _coconut_sentinel:  #174 (line in Coconut source)
                                    other = _coconut_match_set_name_other  #174 (line in Coconut source)




            if _coconut_case_match_check_2 is True:  #174 (line in Coconut source)
                try:  #176 (line in Coconut source)
                    _coconut_tre_check_0 = _answer is _coconut_recursive_func_11  #176 (line in Coconut source)
                except _coconut.NameError:  #176 (line in Coconut source)
                    _coconut_tre_check_0 = False  #176 (line in Coconut source)
                if _coconut_tre_check_0:  #176 (line in Coconut source)
                    (x, rest, stack,) = (x, _interleave(other, rest), above,)  #176 (line in Coconut source)
                    continue  #176 (line in Coconut source)
                else:  #176 (line in Coconut source)
                    return _coconut_tail_call(_answer, x, _interleave(other, rest), above)  #176 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #177 (line in Coconut source)
            if TYPE_CHECKING:  #177 (line in Coconut source)
                func = _coconut_sentinel  #177 (line in Coconut source)
            _coconut_match_temp_82 = _BindK  #177 (line in Coconut source)
            _coconut_match_temp_81 = _coconut.getattr(_coconut_match_temp_82, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_82, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_82)  #177 (line in Coconut source)
            _coconut_case_match_check_2 = True  #177 (line in Coconut source)
            if _coconut_case_match_check_2:  #177 (line in Coconut source)
                _coconut_case_match_check_2 = False  #177 (line in Coconut source)
                if not _coconut_case_match_check_2:  #177 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #177 (line in Coconut source)
                    if (_coconut_match_temp_81) and (_coconut.isinstance(_coconut_case_match_to_2, _BindK)) and (_coconut.len(_coconut_case_match_to_2) >= 1):  #177 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_case_match_to_2[0]  #177 (line in Coconut source)
                        _coconut_match_temp_83 = (_coconut.len(_coconut_case_match_to_2) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 1 else _coconut.len(_coconut_case_match_to_2) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_case_match_to_2[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_case_match_to_2) == 1  #177 (line in Coconut source)
                        if _coconut_match_temp_83:  #177 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #177 (line in Coconut source)
                    if _coconut_case_match_check_2:  #177 (line in Coconut source)
                        if _coconut_match_set_name_func is not _coconut_sentinel:  #177 (line in Coconut source)
                            func = _coconut_match_set_name_func  #177 (line in Coconut source)
# (a <|> m') >>= f = f a <|> (m' >>= f)
                if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #177 (line in Coconut source)
                    if (not _coconut_match_temp_81) and (_coconut.isinstance(_coconut_case_match_to_2, _BindK)):  #177 (line in Coconut source)
                        _coconut_match_temp_84 = _coconut_self_match(_BindK, _coconut_case_match_to_2)  # type: _coconut.bool  #177 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #177 (line in Coconut source)
                    if _coconut_case_match_check_2:  #177 (line in Coconut source)
                        _coconut_case_match_check_2 = False  #177 (line in Coconut source)
                        if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #177 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_sentinel  #177 (line in Coconut source)
                            if _coconut_match_temp_84:  #177 (line in Coconut source)
                                _coconut_match_set_name_func = _coconut_case_match_to_2  #177 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #177 (line in Coconut source)
                            if _coconut_case_match_check_2:  #177 (line in Coconut source)
                                if _coconut_match_set_name_func is not _coconut_sentinel:  #177 (line in Coconut source)
                                    func = _coconut_match_set_name_func  #177 (line in Coconut source)

                        if not _coconut_case_match_check_2:  #177 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_sentinel  #177 (line in Coconut source)
                            if not _coconut_match_temp_84:  #177 (line in Coconut source)
                                _coconut_match_temp_85 = _coconut.getattr(_BindK, '__match_args__', ())  # type: _coconut.typing.Any  #177 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_85, _coconut.tuple):  #177 (line in Coconut source)
                                    raise _coconut.TypeError("_BindK.__match_args__ must be a tuple")  #177 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_85) < 1:  #177 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_BindK' only supports %s)" % (_coconut.len(_coconut_match_temp_85),))  #177 (line in Coconut source)
                                _coconut_match_temp_86 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_85[0], _coconut_sentinel)  #177 (line in Coconut source)
                                if _coconut_match_temp_86 is not _coconut_sentinel:  #177 (line in Coconut source)
                                    _coconut_match_set_name_func = _coconut_match_temp_86  #177 (line in Coconut source)
                                    _coconut_case_match_check_2 = True  #177 (line in Coconut source)
                            if _coconut_case_match_check_2:  #177 (line in Coconut source)
                                if _coconut_match_set_name_func is not _coconut_sentinel:  #177 (line in Coconut source)
                                    func = _coconut_match_set_name_func  #177 (line in Coconut source)




            if _coconut_case_match_check_2 is True:  #177 (line in Coconut source)
                return _coconut_tail_call(_pull, _alt(asLogic(func(x)), _Bind(rest, func)), above)  #179 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #180 (line in Coconut source)
            if TYPE_CHECKING:  #180 (line in Coconut source)
                fair_func = _coconut_sentinel  #180 (line in Coconut source)
            _coconut_match_temp_88 = _FairBindK  #180 (line in Coconut source)
            _coconut_match_temp_87 = _coconut.getattr(_coconut_match_temp_88, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_88, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_88)  #180 (line in Coconut source)
            _coconut_case_match_check_2 = True  #180 (line in Coconut source)
            if _coconut_case_match_check_2:  #180 (line in Coconut source)
                _coconut_case_match_check_2 = False  #180 (line in Coconut source)
                if not _coconut_case_match_check_2:  #180 (line in Coconut source)
                    _coconut_match_set_name_fair_func = _coconut_sentinel  #180 (line in Coconut source)
                    if (_coconut_match_temp_87) and (_coconut.isinstance(_coconut_case_match_to_2, _FairBindK)) and (_coconut.len(_coconut_case_match_to_2) >= 1):  #180 (line in Coconut source)
                        _coconut_match_set_name_fair_func = _coconut_case_match_to_2[0]  #180 (line in Coconut source)
                        _coconut_match_temp_89 = (_coconut.len(_coconut_case_match_to_2) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 1 else _coconut.len(_coconut_case_match_to_2) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_case_match_to_2[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_case_match_to_2) == 1  #180 (line in Coconut source)
                        if _coconut_match_temp_89:  #180 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #180 (line in Coconut source)
                    if _coconut_case_match_check_2:  #180 (line in Coconut source)
                        if _coconut_match_set_name_fair_func is not _coconut_sentinel:  #180 (line in Coconut source)
                            fair_func = _coconut_match_set_name_fair_func  #180 (line in Coconut source)
# (a <|> m') >>- f = interleave (f a) (m' >>- f)
                if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #180 (line in Coconut source)
                    if (not _coconut_match_temp_87) and (_coconut.isinstance(_coconut_case_match_to_2, _FairBindK)):  #180 (line in Coconut source)
                        _coconut_match_temp_90 = _coconut_self_match(_FairBindK, _coconut_case_match_to_2)  # type: _coconut.bool  #180 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #180 (line in Coconut source)
                    if _coconut_case_match_check_2:  #180 (line in Coconut source)
                        _coconut_case_match_check_2 = False  #180 (line in Coconut source)
                        if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #180 (line in Coconut source)
                            _coconut_match_set_name_fair_func = _coconut_sentinel  #180 (line in Coconut source)
                            if _coconut_match_temp_90:  #180 (line in Coconut source)
                                _coconut_match_set_name_fair_func = _coconut_case_match_to_2  #180 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #180 (line in Coconut source)
                            if _coconut_case_match_check_2:  #180 (line in Coconut source)
                                if _coconut_match_set_name_fair_func is not _coconut_sentinel:  #180 (line in Coconut source)
                                    fair_func = _coconut_match_set_name_fair_func  #180 (line in Coconut source)

                        if not _coconut_case_match_check_2:  #180 (line in Coconut source)
                            _coconut_match_set_name_fair_func = _coconut_sentinel  #180 (line in Coconut source)
                            if not _coconut_match_temp_90:  #180 (line in Coconut source)
                                _coconut_match_temp_91 = _coconut.getattr(_FairBindK, '__match_args__', ())  # type: _coconut.typing.Any  #180 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_91, _coconut.tuple):  #180 (line in Coconut source)
                                    raise _coconut.TypeError("_FairBindK.__match_args__ must be a tuple")  #180 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_91) < 1:  #180 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_FairBindK' only supports %s)" % (_coconut.len(_coconut_match_temp_91),))  #180 (line in Coconut source)
                                _coconut_match_temp_92 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_91[0], _coconut_sentinel)  #180 (line in Coconut source)
                                if _coconut_match_temp_92 is not _coconut_sentinel:  #180 (line in Coconut source)
                                    _coconut_match_set_name_fair_func = _coconut_match_temp_92  #180 (line in Coconut source)
                                    _coconut_case_match_check_2 = True  #180 (line in Coconut source)
                            if _coconut_case_match_check_2:  #180 (line in Coconut source)
                                if _coconut_match_set_name_fair_func is not _coconut_sentinel:  #180 (line in Coconut source)
                                    fair_func = _coconut_match_set_name_fair_func  #180 (line in Coconut source)




            if _coconut_case_match_check_2 is True:  #180 (line in Coconut source)
                return _coconut_tail_call(_pull, _interleave(asLogic(fair_func(x)), _FairBind(rest, fair_func)), above)  #182 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #171 (line in Coconut source)
            if TYPE_CHECKING:  #171 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _AltK):  #171 (line in Coconut source)
                    _coconut.match_already_handled()  #171 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_2, _InterleaveK):  #171 (line in Coconut source)
                    _coconut.match_already_handled()  #171 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_2, _BindK):  #171 (line in Coconut source)
                    _coconut.match_already_handled()  #171 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_2, _FairBindK):  #171 (line in Coconut source)
                    _coconut.match_already_handled()  #171 (line in Coconut source)
                else:  #171 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #171 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #171 (line in Coconut source)

        raise TypeError("not a Logic frame: {_coconut_format_0!r}".format(_coconut_format_0=(frame)))  #183 (line in Coconut source)
        return None  #158 (line in Coconut source)


_coconut_recursive_func_11 = _answer  #158 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer)  #158 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def _alt(left: Logic, right: Logic) -> Logic:  #186 (line in Coconut source)
    if (isinstance)(left, _Empty):  #186 (line in Coconut source)
        return right  #186 (line in Coconut source)
    if (isinstance)(right, _Empty):  #186 (line in Coconut source)
        return left  #186 (line in Coconut source)
    return _coconut_tail_call(_Alt, left, right)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alt)  #186 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def _interleave(left: Logic, right: Logic) -> Logic:  #193 (line in Coconut source)
    if (isinstance)(left, _Empty):  #193 (line in Coconut source)
        return right  #193 (line in Coconut source)
    if (isinstance)(right, _Empty):  #193 (line in Coconut source)
        return left  #193 (line in Coconut source)
    return _coconut_tail_call(_Interleave, left, right)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interleave)  #193 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def _pull_from(state: T.Tuple[T.Any, Logic]) -> T.Tuple[T.Any, Logic]:  #200 (line in Coconut source)
    return _coconut_tail_call(_pull, state[1], ())  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pull_from)  #200 (line in Coconut source)


def results(m: T.Any) -> T.Iterator[T.Any]:  #204 (line in Coconut source)
    """
    results :: Logic a -> [a]
    -- a lazy iterator over the results (also what toList and the other
    --  Foldable functions use)
    """  #209 (line in Coconut source)
    return ((map)(_coconut.operator.itemgetter((0)), (takewhile)(((lambda _: _[0] is not _end) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _[0] is not _end)), _coconut_iter_getitem(iterate(_pull_from, (None, asLogic(m))), _coconut.slice(1, None)))))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(results)  #204 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def _split(m: T.Any) -> T.Tuple[T.Any, Logic]:  #217 (line in Coconut source)
    return _coconut_tail_call(_pull, asLogic(m), ())  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split)  #217 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def delay(thunk: T.Callable[[], T.Any]) -> Logic:  #221 (line in Coconut source)
    """
    delay :: (() -> Logic a) -> Logic a
    -- the computation thunk() returns, computed only once its results are
    --  needed (Python is strict, so a recursive search like
    --  nats(n) = pure(n) <|> delay(() => nats(n + 1)) needs it to not
    --  unfold forever)
    """  #228 (line in Coconut source)
    return _coconut_tail_call(_Delay, thunk)  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delay)  #221 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def interleave(m1: T.Any, m2: T.Any) -> Logic:  #232 (line in Coconut source)
    """
    interleave :: MonadLogic m => m a -> m a -> m a
    -- fair disjunction: alternates between the results of m1 and m2
    """  #236 (line in Coconut source)
    return _coconut_tail_call(_interleave, asLogic(m1), asLogic(m2))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interleave)  #232 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def fairBind(m: T.Any, func: T.Callable[[T.Any,], T.Any]) -> Logic:  #240 (line in Coconut source)
    """
    (>>-) :: MonadLogic m => m a -> (a -> m b) -> m b
    -- fair conjunction: like bind, but interleaves the results of func
    --  over m's results instead of exhausting func's first results first,
    --  so an infinite func(x) can't hide the others
    """  #246 (line in Coconut source)
    return _coconut_tail_call(_FairBind, asLogic(m), func)  #247 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(fairBind)  #240 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def _coconut_op_U3e_U3e_U2d(m, func) -> Logic:  #253 (line in Coconut source)
    """
    (>>-) :: MonadLogic m => m a -> (a -> m b) -> m b
    """  #256 (line in Coconut source)
    return _coconut_tail_call(fairBind, m, func)  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U3e_U2d)  #253 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def msplit(m: T.Any) -> Logic:  #260 (line in Coconut source)
    """
    msplit :: MonadLogic m => m a -> m (Maybe (a, m a))
    -- one result: Just((m's first result, a computation of the rest)),
    --  or Nothing if m has no results
    """  #265 (line in Coconut source)
    return _coconut_tail_call(_Delay, lambda: (_msplit_result)(_split(m)))  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(msplit)  #260 (line in Coconut source)


@_coconut_tco  #269 (line in Coconut source)
def _msplit_result(split: T.Tuple[T.Any, Logic]) -> Logic:  #269 (line in Coconut source)
    return _coconut_tail_call(_Pure, nothing if split[0] is _end else Just(split))  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_msplit_result)  #269 (line in Coconut source)


@_coconut_tco  #273 (line in Coconut source)
def ifte(cond: T.Any, then: T.Callable[[T.Any,], T.Any], else_: T.Any) -> Logic:  #273 (line in Coconut source)
    """
    ifte :: MonadLogic m => m a -> (a -> m b) -> m b -> m b
    -- logical conditional (soft cut): cond >>= then if cond has any
    --  results, otherwise else_
    """  #278 (line in Coconut source)
    return _coconut_tail_call(_Delay, lambda: (_ifte_result)(then, else_, _split(cond)))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifte)  #273 (line in Coconut source)


def _ifte_result(then: T.Callable[[T.Any,], T.Any], else_: T.Any, split: T.Tuple[T.Any, Logic],) -> Logic:  #282 (line in Coconut source)
    _coconut_where_x_0, _coconut_where_rest_0 = split  #288 (line in Coconut source)


    return asLogic(else_) if _coconut_where_x_0 is _end else _Bind(_alt(_Pure(_coconut_where_x_0), _coconut_where_rest_0), then)  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ifte_result)  #282 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def once(m: T.Any) -> Logic:  #291 (line in Coconut source)
    """
    once :: MonadLogic m => m a -> m a
    -- only m's first result (pruning the rest of the search)
    """  #295 (line in Coconut source)
    return _coconut_tail_call(_Delay, lambda: ((lambda x: _Empty() if x is _end else _Pure(x)))(_split(m)[0]))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(once)  #291 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def lnot(m: T.Any) -> Logic:  #299 (line in Coconut source)
    """
    lnot :: MonadLogic m => m a -> m ()
    -- logical negation: () if m has no results, otherwise no results
    """  #303 (line in Coconut source)
    return _coconut_tail_call(_Delay, lambda: _Pure(()) if _split(m)[0] is _end else _Empty())  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lnot)  #299 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def reflect(result: T.Any) -> Logic:  #307 (line in Coconut source)
    """
    reflect :: MonadLogic m => Maybe (a, m a) -> m a
    -- undoes msplit: msplit(m) >>= reflect has the same results as m
    """  #311 (line in Coconut source)
    _coconut_case_match_to_3 = result  #312 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #313 (line in Coconut source)
    if TYPE_CHECKING:  #313 (line in Coconut source)
        x = _coconut_sentinel  #313 (line in Coconut source)
        rest = _coconut_sentinel  #313 (line in Coconut source)
    _coconut_match_temp_94 = Just  #313 (line in Coconut source)
    _coconut_match_temp_93 = _coconut.getattr(_coconut_match_temp_94, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_94, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_94)  #313 (line in Coconut source)
    _coconut_case_match_check_3 = True  #313 (line in Coconut source)
    _coconut_match_temp_104 = False  #313 (line in Coconut source)
    _coconut_match_temp_105 = False  #313 (line in Coconut source)
    if _coconut_case_match_check_3:  #313 (line in Coconut source)
        _coconut_case_match_check_3 = False  #313 (line in Coconut source)
        if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #313 (line in Coconut source)
            _coconut_match_temp_97 = False  #313 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #313 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #313 (line in Coconut source)
            if (_coconut_match_temp_93) and (_coconut.isinstance(_coconut_case_match_to_3, Just)) and (_coconut.len(_coconut_case_match_to_3) >= 1):  #313 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_case_match_to_3  #313 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_temp_95[0]  #313 (line in Coconut source)
                _coconut_match_temp_98 = (_coconut.len(_coconut_match_temp_95) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_95, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_95) <= _coconut.len(_coconut.getattr(_coconut_match_temp_95, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_95, "_coconut_data_defaults", {}) and _coconut_match_temp_95[i] == _coconut.getattr(_coconut_match_temp_95, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_95, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_95, "__match_args__") else _coconut.len(_coconut_match_temp_95) == 1  #313 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_96, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_96, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_96) == 2) and (_coconut_match_temp_98):  #313 (line in Coconut source)
                    _coconut_match_temp_97 = _coconut.isinstance(_coconut_match_temp_96, _coconut.str_like_types)  #313 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_96[0]  #313 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_96[1]  #313 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #313 (line in Coconut source)
            if _coconut_case_match_check_3:  #313 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #313 (line in Coconut source)
                    x = _coconut_match_set_name_x  #313 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #313 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #313 (line in Coconut source)
            if _coconut_case_match_check_3 and (_coconut_match_temp_97):  #313 (line in Coconut source)
                _coconut_match_temp_104 = True  #313 (line in Coconut source)

        if not _coconut_case_match_check_3:  #313 (line in Coconut source)
            if (not _coconut_match_temp_93) and (_coconut.isinstance(_coconut_case_match_to_3, Just)):  #313 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_self_match(Just, _coconut_case_match_to_3)  # type: _coconut.bool  #313 (line in Coconut source)
                _coconut_case_match_check_3 = True  #313 (line in Coconut source)
            _coconut_match_temp_106 = False  #313 (line in Coconut source)
            _coconut_match_temp_107 = False  #313 (line in Coconut source)
            if _coconut_case_match_check_3:  #313 (line in Coconut source)
                _coconut_case_match_check_3 = False  #313 (line in Coconut source)
                if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #313 (line in Coconut source)
                    _coconut_match_temp_100 = False  #313 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #313 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #313 (line in Coconut source)
                    if (_coconut_match_temp_99) and ((_coconut.isinstance(_coconut_case_match_to_3, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_3) == 2):  #313 (line in Coconut source)
                        _coconut_match_temp_100 = _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)  #313 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_case_match_to_3[0]  #313 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_case_match_to_3[1]  #313 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #313 (line in Coconut source)
                    if _coconut_case_match_check_3:  #313 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #313 (line in Coconut source)
                            x = _coconut_match_set_name_x  #313 (line in Coconut source)
                        if _coconut_match_set_name_rest is not _coconut_sentinel:  #313 (line in Coconut source)
                            rest = _coconut_match_set_name_rest  #313 (line in Coconut source)
                    if _coconut_case_match_check_3 and (_coconut_match_temp_100):  #313 (line in Coconut source)
                        _coconut_match_temp_106 = True  #313 (line in Coconut source)

                if not _coconut_case_match_check_3:  #313 (line in Coconut source)
                    _coconut_match_temp_103 = False  #313 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #313 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #313 (line in Coconut source)
                    if not _coconut_match_temp_99:  #313 (line in Coconut source)
                        _coconut_match_temp_101 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #313 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_101, _coconut.tuple):  #313 (line in Coconut source)
                            raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #313 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_101) < 1:  #313 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_101),))  #313 (line in Coconut source)
                        _coconut_match_temp_102 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_101[0], _coconut_sentinel)  #313 (line in Coconut source)
                        if (_coconut_match_temp_102 is not _coconut_sentinel) and ((_coconut.isinstance(_coconut_match_temp_102, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_102, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_102) == 2):  #313 (line in Coconut source)
                            _coconut_match_temp_103 = _coconut.isinstance(_coconut_match_temp_102, _coconut.str_like_types)  #313 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_102[0]  #313 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_102[1]  #313 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #313 (line in Coconut source)
                    if _coconut_case_match_check_3:  #313 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #313 (line in Coconut source)
                            x = _coconut_match_set_name_x  #313 (line in Coconut source)
                        if _coconut_match_set_name_rest is not _coconut_sentinel:  #313 (line in Coconut source)
                            rest = _coconut_match_set_name_rest  #313 (line in Coconut source)
                    if _coconut_case_match_check_3 and (_coconut_match_temp_103):  #313 (line in Coconut source)
                        _coconut_match_temp_107 = True  #313 (line in Coconut source)


            if _coconut_case_match_check_3 and (_coconut_match_temp_106 or _coconut_match_temp_107):  #313 (line in Coconut source)
                _coconut_match_temp_105 = True  #313 (line in Coconut source)


    if _coconut_case_match_check_3 and (_coconut_match_temp_104 or _coconut_match_temp_105):  #313 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((x, rest)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #313 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #313 (line in Coconut source)
        return _coconut_tail_call(_alt, _Pure(x), asLogic(rest))  #314 (line in Coconut source)
    return _coconut_tail_call(_Empty)  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reflect)  #307 (line in Coconut source)


@_coconut_tco  #318 (line in Coconut source)
def observe(m: T.Any) -> T.Any:  #318 (line in Coconut source)
    """
    observe :: Logic a -> a
    -- the first result (an error if there are none)
    """  #322 (line in Coconut source)
    return _coconut_tail_call(((lambda x: error("No answer.") if x is _end else x)), _split(m)[0])  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observe)  #318 (line in Coconut source)


def observeMany(n: int, m: T.Any) -> T.List[T.Any]:  #326 (line in Coconut source)
    """
    observeMany :: Int -> Logic a -> [a]
    -- the first n results (fewer if there aren't that many)
    """  #330 (line in Coconut source)
    return (list)(_coconut_iter_getitem(results(m), _coconut.slice(None, n)))  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observeMany)  #326 (line in Coconut source)


def observeAll(m: T.Any) -> T.List[T.Any]:  #334 (line in Coconut source)
    """
    observeAll :: Logic a -> [a]
    -- all of the results (so m must have finitely many)
    """  #338 (line in Coconut source)
    return (list)(results(m))  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observeAll)  #334 (line in Coconut source)


__all__ = ["Logic", "asLogic", "choose", "delay", "interleave", "fairBind", "_coconut_op_U3e_U3e_U2d", "msplit", "ifte", "once", "lnot", "reflect", "results", "observe", "observeMany", "observeAll", "guard"]  #342 (line in Coconut source)
