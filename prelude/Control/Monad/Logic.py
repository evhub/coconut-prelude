#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x54d7cb00

# Compiled with Coconut version 3.3.1-post_dev8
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
Since Python is strict, a recursively defined search needs delay to stop
it from unfolding forever; with delay, the search runs in constant stack space
however deep it goes.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev8', '39', True)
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
    def __fmap__(self: Logic, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Logic:  # pyright: ignore[reportGeneralTypeIssues]  #70 (line in Coconut source)
        return _coconut_tail_call(_Bind, self, _coconut_base_compose(func, (_Pure, 0, False)))  #71 (line in Coconut source)



    @_coconut_tco  #73 (line in Coconut source)
    def __bind__(self: Logic, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Logic:  # pyright: ignore[reportGeneralTypeIssues]  #73 (line in Coconut source)
        return _coconut_tail_call(_Bind, self, func)  #74 (line in Coconut source)



    @_coconut_tco  #76 (line in Coconut source)
    def __alt__(self: Logic, other: T.Any) -> Logic:  # pyright: ignore[reportGeneralTypeIssues]  #76 (line in Coconut source)
        return _coconut_tail_call(_Alt, self, asLogic(other))  #77 (line in Coconut source)



    @_coconut_tco  #79 (line in Coconut source)
    def __mappend__(self: Logic, other: T.Any) -> Logic:  # pyright: ignore[reportGeneralTypeIssues]  #79 (line in Coconut source)
        return _coconut_tail_call(self.__alt__, other)  #79 (line in Coconut source)



    @_coconut_tco  #81 (line in Coconut source)
    def __toList__(self: Logic) -> T.Iterator[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #81 (line in Coconut source)
        return _coconut_tail_call(results, self)  #81 (line in Coconut source)



_coconut_case_data_Logic.__name__ = _coconut_case_data_Logic.__qualname__ = _coconut_py_str('Logic')  #40 (line in Coconut source)
class _Source(_coconut_case_data_Logic, _coconut.typing.NamedTuple("_Source", [("make", '_coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]')]), _coconut.case_data_variant):  #48 (line in Coconut source)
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
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (make,) = _coconut.data_field_getters(1)  #48 (line in Coconut source)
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
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (it,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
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
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #50 (line in Coconut source)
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
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)

class _Delay(_coconut_case_data_Logic, _coconut.typing.NamedTuple("_Delay", [("thunk", '_coconut.typing.Callable[[], T.Any]')]), _coconut.case_data_variant):  #52 (line in Coconut source)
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
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (thunk,) = _coconut.data_field_getters(1)  #52 (line in Coconut source)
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
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #53 (line in Coconut source)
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
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

class _Bind(_coconut_case_data_Logic, _coconut.typing.NamedTuple("_Bind", [("m", 'Logic'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.case_data_variant):  #55 (line in Coconut source)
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
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m, func,) = _coconut.data_field_getters(2)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)

class _FairBind(_coconut_case_data_Logic, _coconut.typing.NamedTuple("_FairBind", [("m", 'Logic'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.case_data_variant):  #56 (line in Coconut source)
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
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m, func,) = _coconut.data_field_getters(2)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)


if TYPE_CHECKING:  #40 (line in Coconut source)
    Logic = _Source | _Iter | _Pure | _Empty | _Delay | _Alt | _Interleave | _Bind | _FairBind  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    Logic = _coconut_case_data_Logic  #40 (line in Coconut source)

_mzero: Logic = _Empty()  #84 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def choose(xs: _coconut.typing.Iterable[T.Any]) -> Logic:  #87 (line in Coconut source)
    """
    choose :: [a] -> Logic a
    -- the elements of xs as results (each run iterates over xs afresh; a
    --  one-shot iterator like count() is cached with reiterable, so that
    --  every run and branch sees all of it)
    """  #93 (line in Coconut source)
    return _coconut_tail_call(_Source, const(reiterable(xs) if iter(xs) is xs else xs))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choose)  #87 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def asLogic(m: T.Any) -> Logic:  #97 (line in Coconut source)
    """
    asLogic :: Logic a -> Logic a
    -- resolves placeholders like pure(x) and empty to Logic
    """  #101 (line in Coconut source)
    return _coconut_tail_call((asTypeOf), m, _mzero)  #102 (line in Coconut source)


# The interpreter: _pull(node, stack) finds node's next result, returning
# (result, the computation of the remaining results), or (_end, _Empty())
# if there are none. It descends into the first subcomputation, pushing a
# frame that says what to do with the subcomputation's answer, then (in
# _answer) pops the frames off again. Both are tail recursive, so Coconut's
# TCO runs them as a loop, and the stack is a linked list of tuples.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asLogic)  #97 (line in Coconut source)


class _coconut_case_data__Frame(_coconut.case_data):  #113 (line in Coconut source)
    __slots__ = ()  #113 (line in Coconut source)
_coconut_case_data__Frame.__name__ = _coconut_case_data__Frame.__qualname__ = _coconut_py_str('_Frame')  #113 (line in Coconut source)
class _AltK(_coconut_case_data__Frame, _coconut.typing.NamedTuple("_AltK", [("right", 'Logic')]), _coconut.case_data_variant):  #114 (line in Coconut source)
    __slots__ = ()  #114 (line in Coconut source)
    _coconut_is_data = True  #114 (line in Coconut source)
    __match_args__ = ('right',)  #114 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #114 (line in Coconut source)
    def __eq__(self, other):  #114 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #114 (line in Coconut source)
    def __hash__(self):  #114 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #114 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #114 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #114 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #114 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (right,) = _coconut.data_field_getters(1)  #114 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #114 (line in Coconut source)

class _InterleaveK(_coconut_case_data__Frame, _coconut.typing.NamedTuple("_InterleaveK", [("right", 'Logic')]), _coconut.case_data_variant):  #115 (line in Coconut source)
    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ('right',)  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (right,) = _coconut.data_field_getters(1)  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)

class _BindK(_coconut_case_data__Frame, _coconut.typing.NamedTuple("_BindK", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.case_data_variant):  #116 (line in Coconut source)
    __slots__ = ()  #116 (line in Coconut source)
    _coconut_is_data = True  #116 (line in Coconut source)
    __match_args__ = ('func',)  #116 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #116 (line in Coconut source)
    def __eq__(self, other):  #116 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #116 (line in Coconut source)
    def __hash__(self):  #116 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #116 (line in Coconut source)
    if not TYPE_CHECKING:  #116 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #116 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #116 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #116 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #116 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #116 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #116 (line in Coconut source)

class _FairBindK(_coconut_case_data__Frame, _coconut.typing.NamedTuple("_FairBindK", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.case_data_variant):  #117 (line in Coconut source)
    __slots__ = ()  #117 (line in Coconut source)
    _coconut_is_data = True  #117 (line in Coconut source)
    __match_args__ = ('func',)  #117 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #117 (line in Coconut source)
    def __eq__(self, other):  #117 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #117 (line in Coconut source)
    def __hash__(self):  #117 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #117 (line in Coconut source)
    if not TYPE_CHECKING:  #117 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #117 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #117 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #117 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #117 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #117 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #117 (line in Coconut source)



if TYPE_CHECKING:  #113 (line in Coconut source)
    _Frame = _AltK | _InterleaveK | _BindK | _FairBindK  #113 (line in Coconut source)
else:  #113 (line in Coconut source)
    _Frame = _coconut_case_data__Frame  #113 (line in Coconut source)

if TYPE_CHECKING:  #120 (line in Coconut source)
    _Stack: _coconut.typing.TypeAlias = 'T.Tuple[T.Any, ...]'  #120 (line in Coconut source)
else:  #120 (line in Coconut source)
    _Stack = _coconut_type_alias('_Stack', 'T.Tuple[T.Any, ...]', _coconut.globals())  #120 (line in Coconut source)



@_coconut_tco  #123 (line in Coconut source)
def _pull(node: Logic, stack: _Stack) -> (_coconut.typing.Tuple[T.Any, Logic]):  #123 (line in Coconut source)
    while True:  #123 (line in Coconut source)
        _coconut_case_match_to_0 = node  #124 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #125 (line in Coconut source)
        if TYPE_CHECKING:  #125 (line in Coconut source)
            make = _coconut_sentinel  #125 (line in Coconut source)
        _coconut_match_temp_0 = _Source  #125 (line in Coconut source)
        _coconut_match_temp_1 = _coconut.getattr(_coconut_match_temp_0, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_0)  #125 (line in Coconut source)
        _coconut_case_match_check_0 = True  #125 (line in Coconut source)
        if _coconut_case_match_check_0:  #125 (line in Coconut source)
            _coconut_case_match_check_0 = False  #125 (line in Coconut source)
            if not _coconut_case_match_check_0:  #125 (line in Coconut source)
                _coconut_match_set_name_make = _coconut_sentinel  #125 (line in Coconut source)
                if (_coconut_match_temp_1) and (_coconut.isinstance(_coconut_case_match_to_0, _Source)):  #125 (line in Coconut source)
                    if TYPE_CHECKING:  #125 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_case_match_to_0  #125 (line in Coconut source)
                    else:  #125 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #125 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_2) >= 1:  #125 (line in Coconut source)
                        _coconut_match_set_name_make = _coconut_match_temp_2[0]  #125 (line in Coconut source)
                        _coconut_match_temp_3 = (_coconut.len(_coconut_match_temp_2) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_2) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_2[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_2) == 1  #125 (line in Coconut source)
                        if _coconut_match_temp_3:  #125 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #125 (line in Coconut source)
                if _coconut_case_match_check_0:  #125 (line in Coconut source)
                    if _coconut_match_set_name_make is not _coconut_sentinel:  #125 (line in Coconut source)
                        make = _coconut_match_set_name_make  #125 (line in Coconut source)

            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #125 (line in Coconut source)
                if (not _coconut_match_temp_1) and (_coconut.isinstance(_coconut_case_match_to_0, _Source)):  #125 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_self_match(_Source, _coconut_case_match_to_0)  # type: _coconut.bool  #125 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #125 (line in Coconut source)
                if _coconut_case_match_check_0:  #125 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #125 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #125 (line in Coconut source)
                        _coconut_match_set_name_make = _coconut_sentinel  #125 (line in Coconut source)
                        if _coconut_match_temp_4:  #125 (line in Coconut source)
                            _coconut_match_set_name_make = _coconut_case_match_to_0  #125 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #125 (line in Coconut source)
                        if _coconut_case_match_check_0:  #125 (line in Coconut source)
                            if _coconut_match_set_name_make is not _coconut_sentinel:  #125 (line in Coconut source)
                                make = _coconut_match_set_name_make  #125 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #125 (line in Coconut source)
                        _coconut_match_set_name_make = _coconut_sentinel  #125 (line in Coconut source)
                        if not _coconut_match_temp_4:  #125 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut.getattr(_Source, '__match_args__', ())  # type: _coconut.typing.Any  #125 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_5, _coconut.tuple):  #125 (line in Coconut source)
                                raise _coconut.TypeError("_Source.__match_args__ must be a tuple")  #125 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_5) < 1:  #125 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Source' only supports %s)" % (_coconut.len(_coconut_match_temp_5),))  #125 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_5[0], _coconut_sentinel)  #125 (line in Coconut source)
                            if _coconut_match_temp_6 is not _coconut_sentinel:  #125 (line in Coconut source)
                                _coconut_match_set_name_make = _coconut_match_temp_6  #125 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #125 (line in Coconut source)
                        if _coconut_case_match_check_0:  #125 (line in Coconut source)
                            if _coconut_match_set_name_make is not _coconut_sentinel:  #125 (line in Coconut source)
                                make = _coconut_match_set_name_make  #125 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #125 (line in Coconut source)
            try:  #126 (line in Coconut source)
                _coconut_tre_check_0 = _pull is _coconut_recursive_func_0  #126 (line in Coconut source)
            except _coconut.NameError:  #126 (line in Coconut source)
                _coconut_tre_check_0 = False  #126 (line in Coconut source)
            if _coconut_tre_check_0:  #126 (line in Coconut source)
                (node, stack,) = (_Iter(iter(make())), stack,)  #126 (line in Coconut source)
                continue  #126 (line in Coconut source)
            else:  #126 (line in Coconut source)
                return _coconut_tail_call(_pull, _Iter(iter(make())), stack)  #126 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #127 (line in Coconut source)
            if TYPE_CHECKING:  #127 (line in Coconut source)
                it = _coconut_sentinel  #127 (line in Coconut source)
            _coconut_match_temp_7 = _Iter  #127 (line in Coconut source)
            _coconut_match_temp_8 = _coconut.getattr(_coconut_match_temp_7, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_7)  #127 (line in Coconut source)
            _coconut_case_match_check_0 = True  #127 (line in Coconut source)
            if _coconut_case_match_check_0:  #127 (line in Coconut source)
                _coconut_case_match_check_0 = False  #127 (line in Coconut source)
                if not _coconut_case_match_check_0:  #127 (line in Coconut source)
                    _coconut_match_set_name_it = _coconut_sentinel  #127 (line in Coconut source)
                    if (_coconut_match_temp_8) and (_coconut.isinstance(_coconut_case_match_to_0, _Iter)):  #127 (line in Coconut source)
                        if TYPE_CHECKING:  #127 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_case_match_to_0  #127 (line in Coconut source)
                        else:  #127 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #127 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_9) >= 1:  #127 (line in Coconut source)
                            _coconut_match_set_name_it = _coconut_match_temp_9[0]  #127 (line in Coconut source)
                            _coconut_match_temp_10 = (_coconut.len(_coconut_match_temp_9) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_9) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_9[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_9) == 1  #127 (line in Coconut source)
                            if _coconut_match_temp_10:  #127 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #127 (line in Coconut source)
                    if _coconut_case_match_check_0:  #127 (line in Coconut source)
                        if _coconut_match_set_name_it is not _coconut_sentinel:  #127 (line in Coconut source)
                            it = _coconut_match_set_name_it  #127 (line in Coconut source)

                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #127 (line in Coconut source)
                    if (not _coconut_match_temp_8) and (_coconut.isinstance(_coconut_case_match_to_0, _Iter)):  #127 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_self_match(_Iter, _coconut_case_match_to_0)  # type: _coconut.bool  #127 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #127 (line in Coconut source)
                    if _coconut_case_match_check_0:  #127 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #127 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #127 (line in Coconut source)
                            _coconut_match_set_name_it = _coconut_sentinel  #127 (line in Coconut source)
                            if _coconut_match_temp_11:  #127 (line in Coconut source)
                                _coconut_match_set_name_it = _coconut_case_match_to_0  #127 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #127 (line in Coconut source)
                            if _coconut_case_match_check_0:  #127 (line in Coconut source)
                                if _coconut_match_set_name_it is not _coconut_sentinel:  #127 (line in Coconut source)
                                    it = _coconut_match_set_name_it  #127 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #127 (line in Coconut source)
                            _coconut_match_set_name_it = _coconut_sentinel  #127 (line in Coconut source)
                            if not _coconut_match_temp_11:  #127 (line in Coconut source)
                                _coconut_match_temp_12 = _coconut.getattr(_Iter, '__match_args__', ())  # type: _coconut.typing.Any  #127 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_12, _coconut.tuple):  #127 (line in Coconut source)
                                    raise _coconut.TypeError("_Iter.__match_args__ must be a tuple")  #127 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_12) < 1:  #127 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Iter' only supports %s)" % (_coconut.len(_coconut_match_temp_12),))  #127 (line in Coconut source)
                                _coconut_match_temp_13 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_12[0], _coconut_sentinel)  #127 (line in Coconut source)
                                if _coconut_match_temp_13 is not _coconut_sentinel:  #127 (line in Coconut source)
                                    _coconut_match_set_name_it = _coconut_match_temp_13  #127 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #127 (line in Coconut source)
                            if _coconut_case_match_check_0:  #127 (line in Coconut source)
                                if _coconut_match_set_name_it is not _coconut_sentinel:  #127 (line in Coconut source)
                                    it = _coconut_match_set_name_it  #127 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #127 (line in Coconut source)
                y = next(it, _end)  #128 (line in Coconut source)
                return _coconut_tail_call(_answer, y, _Empty() if y is _end else node, stack)  #129 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #130 (line in Coconut source)
            if TYPE_CHECKING:  #130 (line in Coconut source)
                x = _coconut_sentinel  #130 (line in Coconut source)
            _coconut_match_temp_14 = _Pure  #130 (line in Coconut source)
            _coconut_match_temp_15 = _coconut.getattr(_coconut_match_temp_14, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_14)  #130 (line in Coconut source)
            _coconut_case_match_check_0 = True  #130 (line in Coconut source)
            if _coconut_case_match_check_0:  #130 (line in Coconut source)
                _coconut_case_match_check_0 = False  #130 (line in Coconut source)
                if not _coconut_case_match_check_0:  #130 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #130 (line in Coconut source)
                    if (_coconut_match_temp_15) and (_coconut.isinstance(_coconut_case_match_to_0, _Pure)):  #130 (line in Coconut source)
                        if TYPE_CHECKING:  #130 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_case_match_to_0  #130 (line in Coconut source)
                        else:  #130 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #130 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_16) >= 1:  #130 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_16[0]  #130 (line in Coconut source)
                            _coconut_match_temp_17 = (_coconut.len(_coconut_match_temp_16) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_16) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_16[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_16) == 1  #130 (line in Coconut source)
                            if _coconut_match_temp_17:  #130 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #130 (line in Coconut source)
                    if _coconut_case_match_check_0:  #130 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #130 (line in Coconut source)
                            x = _coconut_match_set_name_x  #130 (line in Coconut source)

                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #130 (line in Coconut source)
                    if (not _coconut_match_temp_15) and (_coconut.isinstance(_coconut_case_match_to_0, _Pure)):  #130 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_self_match(_Pure, _coconut_case_match_to_0)  # type: _coconut.bool  #130 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #130 (line in Coconut source)
                    if _coconut_case_match_check_0:  #130 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #130 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #130 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #130 (line in Coconut source)
                            if _coconut_match_temp_18:  #130 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_case_match_to_0  #130 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #130 (line in Coconut source)
                            if _coconut_case_match_check_0:  #130 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #130 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #130 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #130 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #130 (line in Coconut source)
                            if not _coconut_match_temp_18:  #130 (line in Coconut source)
                                _coconut_match_temp_19 = _coconut.getattr(_Pure, '__match_args__', ())  # type: _coconut.typing.Any  #130 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_19, _coconut.tuple):  #130 (line in Coconut source)
                                    raise _coconut.TypeError("_Pure.__match_args__ must be a tuple")  #130 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_19) < 1:  #130 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Pure' only supports %s)" % (_coconut.len(_coconut_match_temp_19),))  #130 (line in Coconut source)
                                _coconut_match_temp_20 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_19[0], _coconut_sentinel)  #130 (line in Coconut source)
                                if _coconut_match_temp_20 is not _coconut_sentinel:  #130 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_20  #130 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #130 (line in Coconut source)
                            if _coconut_case_match_check_0:  #130 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #130 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #130 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #130 (line in Coconut source)
                return _coconut_tail_call(_answer, x, _Empty(), stack)  #131 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #132 (line in Coconut source)
            _coconut_match_temp_21 = _Empty  #132 (line in Coconut source)
            _coconut_match_temp_22 = _coconut.getattr(_coconut_match_temp_21, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_21)  #132 (line in Coconut source)
            _coconut_case_match_check_0 = True  #132 (line in Coconut source)
            if _coconut_case_match_check_0:  #132 (line in Coconut source)
                _coconut_case_match_check_0 = False  #132 (line in Coconut source)
                if not _coconut_case_match_check_0:  #132 (line in Coconut source)
                    if (_coconut_match_temp_22) and (_coconut.isinstance(_coconut_case_match_to_0, _Empty)):  #132 (line in Coconut source)
                        _coconut_match_temp_23 = (_coconut_tuple_len(_coconut_case_match_to_0) <= 0 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_case_match_to_0) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_case_match_to_0, i) == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut_tuple_len(_coconut_case_match_to_0) == 0  #132 (line in Coconut source)
                        if _coconut_match_temp_23:  #132 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #132 (line in Coconut source)

                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #132 (line in Coconut source)
                    if (not _coconut_match_temp_22) and (_coconut.isinstance(_coconut_case_match_to_0, _Empty)):  #132 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_self_match(_Empty, _coconut_case_match_to_0)  # type: _coconut.bool  #132 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #132 (line in Coconut source)
                    if _coconut_case_match_check_0:  #132 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #132 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #132 (line in Coconut source)
                            if _coconut_match_temp_24:  #132 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #132 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #132 (line in Coconut source)
                            if not _coconut_match_temp_24:  #132 (line in Coconut source)
                                _coconut_match_temp_25 = _coconut.getattr(_Empty, '__match_args__', ())  # type: _coconut.typing.Any  #132 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_25, _coconut.tuple):  #132 (line in Coconut source)
                                    raise _coconut.TypeError("_Empty.__match_args__ must be a tuple")  #132 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_25) < 0:  #132 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 0; '_Empty' only supports %s)" % (_coconut.len(_coconut_match_temp_25),))  #132 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #132 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #132 (line in Coconut source)
                return _coconut_tail_call(_answer, _end, node, stack)  #133 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #134 (line in Coconut source)
            if TYPE_CHECKING:  #134 (line in Coconut source)
                thunk = _coconut_sentinel  #134 (line in Coconut source)
            _coconut_match_temp_26 = _Delay  #134 (line in Coconut source)
            _coconut_match_temp_27 = _coconut.getattr(_coconut_match_temp_26, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_26)  #134 (line in Coconut source)
            _coconut_case_match_check_0 = True  #134 (line in Coconut source)
            if _coconut_case_match_check_0:  #134 (line in Coconut source)
                _coconut_case_match_check_0 = False  #134 (line in Coconut source)
                if not _coconut_case_match_check_0:  #134 (line in Coconut source)
                    _coconut_match_set_name_thunk = _coconut_sentinel  #134 (line in Coconut source)
                    if (_coconut_match_temp_27) and (_coconut.isinstance(_coconut_case_match_to_0, _Delay)):  #134 (line in Coconut source)
                        if TYPE_CHECKING:  #134 (line in Coconut source)
                            _coconut_match_temp_28 = _coconut_case_match_to_0  #134 (line in Coconut source)
                        else:  #134 (line in Coconut source)
                            _coconut_match_temp_28 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #134 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_28) >= 1:  #134 (line in Coconut source)
                            _coconut_match_set_name_thunk = _coconut_match_temp_28[0]  #134 (line in Coconut source)
                            _coconut_match_temp_29 = (_coconut.len(_coconut_match_temp_28) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_28) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_28[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_28) == 1  #134 (line in Coconut source)
                            if _coconut_match_temp_29:  #134 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #134 (line in Coconut source)
                    if _coconut_case_match_check_0:  #134 (line in Coconut source)
                        if _coconut_match_set_name_thunk is not _coconut_sentinel:  #134 (line in Coconut source)
                            thunk = _coconut_match_set_name_thunk  #134 (line in Coconut source)

                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #134 (line in Coconut source)
                    if (not _coconut_match_temp_27) and (_coconut.isinstance(_coconut_case_match_to_0, _Delay)):  #134 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_self_match(_Delay, _coconut_case_match_to_0)  # type: _coconut.bool  #134 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #134 (line in Coconut source)
                    if _coconut_case_match_check_0:  #134 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #134 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #134 (line in Coconut source)
                            _coconut_match_set_name_thunk = _coconut_sentinel  #134 (line in Coconut source)
                            if _coconut_match_temp_30:  #134 (line in Coconut source)
                                _coconut_match_set_name_thunk = _coconut_case_match_to_0  #134 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #134 (line in Coconut source)
                            if _coconut_case_match_check_0:  #134 (line in Coconut source)
                                if _coconut_match_set_name_thunk is not _coconut_sentinel:  #134 (line in Coconut source)
                                    thunk = _coconut_match_set_name_thunk  #134 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #134 (line in Coconut source)
                            _coconut_match_set_name_thunk = _coconut_sentinel  #134 (line in Coconut source)
                            if not _coconut_match_temp_30:  #134 (line in Coconut source)
                                _coconut_match_temp_31 = _coconut.getattr(_Delay, '__match_args__', ())  # type: _coconut.typing.Any  #134 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_31, _coconut.tuple):  #134 (line in Coconut source)
                                    raise _coconut.TypeError("_Delay.__match_args__ must be a tuple")  #134 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_31) < 1:  #134 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Delay' only supports %s)" % (_coconut.len(_coconut_match_temp_31),))  #134 (line in Coconut source)
                                _coconut_match_temp_32 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_31[0], _coconut_sentinel)  #134 (line in Coconut source)
                                if _coconut_match_temp_32 is not _coconut_sentinel:  #134 (line in Coconut source)
                                    _coconut_match_set_name_thunk = _coconut_match_temp_32  #134 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #134 (line in Coconut source)
                            if _coconut_case_match_check_0:  #134 (line in Coconut source)
                                if _coconut_match_set_name_thunk is not _coconut_sentinel:  #134 (line in Coconut source)
                                    thunk = _coconut_match_set_name_thunk  #134 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #134 (line in Coconut source)
                try:  #135 (line in Coconut source)
                    _coconut_tre_check_0 = _pull is _coconut_recursive_func_0  #135 (line in Coconut source)
                except _coconut.NameError:  #135 (line in Coconut source)
                    _coconut_tre_check_0 = False  #135 (line in Coconut source)
                if _coconut_tre_check_0:  #135 (line in Coconut source)
                    (node, stack,) = (asLogic(thunk()), stack,)  #135 (line in Coconut source)
                    continue  #135 (line in Coconut source)
                else:  #135 (line in Coconut source)
                    return _coconut_tail_call(_pull, asLogic(thunk()), stack)  #135 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #136 (line in Coconut source)
            if TYPE_CHECKING:  #136 (line in Coconut source)
                left = _coconut_sentinel  #136 (line in Coconut source)
                right = _coconut_sentinel  #136 (line in Coconut source)
            _coconut_match_temp_33 = _Alt  #136 (line in Coconut source)
            _coconut_match_temp_34 = _coconut.getattr(_coconut_match_temp_33, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_33)  #136 (line in Coconut source)
            _coconut_case_match_check_0 = True  #136 (line in Coconut source)
            if _coconut_case_match_check_0:  #136 (line in Coconut source)
                _coconut_case_match_check_0 = False  #136 (line in Coconut source)
                if not _coconut_case_match_check_0:  #136 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_sentinel  #136 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_sentinel  #136 (line in Coconut source)
                    if (_coconut_match_temp_34) and (_coconut.isinstance(_coconut_case_match_to_0, _Alt)):  #136 (line in Coconut source)
                        if TYPE_CHECKING:  #136 (line in Coconut source)
                            _coconut_match_temp_35 = _coconut_case_match_to_0  #136 (line in Coconut source)
                        else:  #136 (line in Coconut source)
                            _coconut_match_temp_35 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #136 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_35) >= 2:  #136 (line in Coconut source)
                            _coconut_match_set_name_left = _coconut_match_temp_35[0]  #136 (line in Coconut source)
                            _coconut_match_set_name_right = _coconut_match_temp_35[1]  #136 (line in Coconut source)
                            _coconut_match_temp_36 = (_coconut.len(_coconut_match_temp_35) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_35) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_35[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_35) == 2  #136 (line in Coconut source)
                            if _coconut_match_temp_36:  #136 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #136 (line in Coconut source)
                    if _coconut_case_match_check_0:  #136 (line in Coconut source)
                        if _coconut_match_set_name_left is not _coconut_sentinel:  #136 (line in Coconut source)
                            left = _coconut_match_set_name_left  #136 (line in Coconut source)
                        if _coconut_match_set_name_right is not _coconut_sentinel:  #136 (line in Coconut source)
                            right = _coconut_match_set_name_right  #136 (line in Coconut source)

                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #136 (line in Coconut source)
                    if (not _coconut_match_temp_34) and (_coconut.isinstance(_coconut_case_match_to_0, _Alt)):  #136 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_self_match(_Alt, _coconut_case_match_to_0)  # type: _coconut.bool  #136 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #136 (line in Coconut source)
                    if _coconut_case_match_check_0:  #136 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #136 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #136 (line in Coconut source)
                            if _coconut_match_temp_37:  #136 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Alt' only supports 1)")  #136 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #136 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #136 (line in Coconut source)
                            _coconut_match_set_name_left = _coconut_sentinel  #136 (line in Coconut source)
                            _coconut_match_set_name_right = _coconut_sentinel  #136 (line in Coconut source)
                            if not _coconut_match_temp_37:  #136 (line in Coconut source)
                                _coconut_match_temp_38 = _coconut.getattr(_Alt, '__match_args__', ())  # type: _coconut.typing.Any  #136 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_38, _coconut.tuple):  #136 (line in Coconut source)
                                    raise _coconut.TypeError("_Alt.__match_args__ must be a tuple")  #136 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_38) < 2:  #136 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Alt' only supports %s)" % (_coconut.len(_coconut_match_temp_38),))  #136 (line in Coconut source)
                                _coconut_match_temp_39 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_38[0], _coconut_sentinel)  #136 (line in Coconut source)
                                _coconut_match_temp_40 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_38[1], _coconut_sentinel)  #136 (line in Coconut source)
                                if (_coconut_match_temp_39 is not _coconut_sentinel) and (_coconut_match_temp_40 is not _coconut_sentinel):  #136 (line in Coconut source)
                                    _coconut_match_set_name_left = _coconut_match_temp_39  #136 (line in Coconut source)
                                    _coconut_match_set_name_right = _coconut_match_temp_40  #136 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #136 (line in Coconut source)
                            if _coconut_case_match_check_0:  #136 (line in Coconut source)
                                if _coconut_match_set_name_left is not _coconut_sentinel:  #136 (line in Coconut source)
                                    left = _coconut_match_set_name_left  #136 (line in Coconut source)
                                if _coconut_match_set_name_right is not _coconut_sentinel:  #136 (line in Coconut source)
                                    right = _coconut_match_set_name_right  #136 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #136 (line in Coconut source)
                try:  #137 (line in Coconut source)
                    _coconut_tre_check_0 = _pull is _coconut_recursive_func_0  #137 (line in Coconut source)
                except _coconut.NameError:  #137 (line in Coconut source)
                    _coconut_tre_check_0 = False  #137 (line in Coconut source)
                if _coconut_tre_check_0:  #137 (line in Coconut source)
                    (node, stack,) = (left, (_AltK(right), stack),)  #137 (line in Coconut source)
                    continue  #137 (line in Coconut source)
                else:  #137 (line in Coconut source)
                    return _coconut_tail_call(_pull, left, (_AltK(right), stack))  #137 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #138 (line in Coconut source)
            if TYPE_CHECKING:  #138 (line in Coconut source)
                first = _coconut_sentinel  #138 (line in Coconut source)
                second = _coconut_sentinel  #138 (line in Coconut source)
            _coconut_match_temp_41 = _Interleave  #138 (line in Coconut source)
            _coconut_match_temp_42 = _coconut.getattr(_coconut_match_temp_41, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_41)  #138 (line in Coconut source)
            _coconut_case_match_check_0 = True  #138 (line in Coconut source)
            if _coconut_case_match_check_0:  #138 (line in Coconut source)
                _coconut_case_match_check_0 = False  #138 (line in Coconut source)
                if not _coconut_case_match_check_0:  #138 (line in Coconut source)
                    _coconut_match_set_name_first = _coconut_sentinel  #138 (line in Coconut source)
                    _coconut_match_set_name_second = _coconut_sentinel  #138 (line in Coconut source)
                    if (_coconut_match_temp_42) and (_coconut.isinstance(_coconut_case_match_to_0, _Interleave)):  #138 (line in Coconut source)
                        if TYPE_CHECKING:  #138 (line in Coconut source)
                            _coconut_match_temp_43 = _coconut_case_match_to_0  #138 (line in Coconut source)
                        else:  #138 (line in Coconut source)
                            _coconut_match_temp_43 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #138 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_43) >= 2:  #138 (line in Coconut source)
                            _coconut_match_set_name_first = _coconut_match_temp_43[0]  #138 (line in Coconut source)
                            _coconut_match_set_name_second = _coconut_match_temp_43[1]  #138 (line in Coconut source)
                            _coconut_match_temp_44 = (_coconut.len(_coconut_match_temp_43) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_43) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_43[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_43) == 2  #138 (line in Coconut source)
                            if _coconut_match_temp_44:  #138 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #138 (line in Coconut source)
                    if _coconut_case_match_check_0:  #138 (line in Coconut source)
                        if _coconut_match_set_name_first is not _coconut_sentinel:  #138 (line in Coconut source)
                            first = _coconut_match_set_name_first  #138 (line in Coconut source)
                        if _coconut_match_set_name_second is not _coconut_sentinel:  #138 (line in Coconut source)
                            second = _coconut_match_set_name_second  #138 (line in Coconut source)

                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #138 (line in Coconut source)
                    if (not _coconut_match_temp_42) and (_coconut.isinstance(_coconut_case_match_to_0, _Interleave)):  #138 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_self_match(_Interleave, _coconut_case_match_to_0)  # type: _coconut.bool  #138 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #138 (line in Coconut source)
                    if _coconut_case_match_check_0:  #138 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #138 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #138 (line in Coconut source)
                            if _coconut_match_temp_45:  #138 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Interleave' only supports 1)")  #138 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #138 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #138 (line in Coconut source)
                            _coconut_match_set_name_first = _coconut_sentinel  #138 (line in Coconut source)
                            _coconut_match_set_name_second = _coconut_sentinel  #138 (line in Coconut source)
                            if not _coconut_match_temp_45:  #138 (line in Coconut source)
                                _coconut_match_temp_46 = _coconut.getattr(_Interleave, '__match_args__', ())  # type: _coconut.typing.Any  #138 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_46, _coconut.tuple):  #138 (line in Coconut source)
                                    raise _coconut.TypeError("_Interleave.__match_args__ must be a tuple")  #138 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_46) < 2:  #138 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Interleave' only supports %s)" % (_coconut.len(_coconut_match_temp_46),))  #138 (line in Coconut source)
                                _coconut_match_temp_47 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_46[0], _coconut_sentinel)  #138 (line in Coconut source)
                                _coconut_match_temp_48 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_46[1], _coconut_sentinel)  #138 (line in Coconut source)
                                if (_coconut_match_temp_47 is not _coconut_sentinel) and (_coconut_match_temp_48 is not _coconut_sentinel):  #138 (line in Coconut source)
                                    _coconut_match_set_name_first = _coconut_match_temp_47  #138 (line in Coconut source)
                                    _coconut_match_set_name_second = _coconut_match_temp_48  #138 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #138 (line in Coconut source)
                            if _coconut_case_match_check_0:  #138 (line in Coconut source)
                                if _coconut_match_set_name_first is not _coconut_sentinel:  #138 (line in Coconut source)
                                    first = _coconut_match_set_name_first  #138 (line in Coconut source)
                                if _coconut_match_set_name_second is not _coconut_sentinel:  #138 (line in Coconut source)
                                    second = _coconut_match_set_name_second  #138 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #138 (line in Coconut source)
                try:  #139 (line in Coconut source)
                    _coconut_tre_check_0 = _pull is _coconut_recursive_func_0  #139 (line in Coconut source)
                except _coconut.NameError:  #139 (line in Coconut source)
                    _coconut_tre_check_0 = False  #139 (line in Coconut source)
                if _coconut_tre_check_0:  #139 (line in Coconut source)
                    (node, stack,) = (first, (_InterleaveK(second), stack),)  #139 (line in Coconut source)
                    continue  #139 (line in Coconut source)
                else:  #139 (line in Coconut source)
                    return _coconut_tail_call(_pull, first, (_InterleaveK(second), stack))  #139 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #140 (line in Coconut source)
            if TYPE_CHECKING:  #140 (line in Coconut source)
                m = _coconut_sentinel  #140 (line in Coconut source)
                func = _coconut_sentinel  #140 (line in Coconut source)
            _coconut_match_temp_49 = _Bind  #140 (line in Coconut source)
            _coconut_match_temp_50 = _coconut.getattr(_coconut_match_temp_49, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_49)  #140 (line in Coconut source)
            _coconut_case_match_check_0 = True  #140 (line in Coconut source)
            if _coconut_case_match_check_0:  #140 (line in Coconut source)
                _coconut_case_match_check_0 = False  #140 (line in Coconut source)
                if not _coconut_case_match_check_0:  #140 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #140 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #140 (line in Coconut source)
                    if (_coconut_match_temp_50) and (_coconut.isinstance(_coconut_case_match_to_0, _Bind)):  #140 (line in Coconut source)
                        if TYPE_CHECKING:  #140 (line in Coconut source)
                            _coconut_match_temp_51 = _coconut_case_match_to_0  #140 (line in Coconut source)
                        else:  #140 (line in Coconut source)
                            _coconut_match_temp_51 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #140 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_51) >= 2:  #140 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_51[0]  #140 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_51[1]  #140 (line in Coconut source)
                            _coconut_match_temp_52 = (_coconut.len(_coconut_match_temp_51) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_51) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_51[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_51) == 2  #140 (line in Coconut source)
                            if _coconut_match_temp_52:  #140 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #140 (line in Coconut source)
                    if _coconut_case_match_check_0:  #140 (line in Coconut source)
                        if _coconut_match_set_name_m is not _coconut_sentinel:  #140 (line in Coconut source)
                            m = _coconut_match_set_name_m  #140 (line in Coconut source)
                        if _coconut_match_set_name_func is not _coconut_sentinel:  #140 (line in Coconut source)
                            func = _coconut_match_set_name_func  #140 (line in Coconut source)

                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #140 (line in Coconut source)
                    if (not _coconut_match_temp_50) and (_coconut.isinstance(_coconut_case_match_to_0, _Bind)):  #140 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_self_match(_Bind, _coconut_case_match_to_0)  # type: _coconut.bool  #140 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #140 (line in Coconut source)
                    if _coconut_case_match_check_0:  #140 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #140 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #140 (line in Coconut source)
                            if _coconut_match_temp_53:  #140 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Bind' only supports 1)")  #140 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #140 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #140 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_sentinel  #140 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_sentinel  #140 (line in Coconut source)
                            if not _coconut_match_temp_53:  #140 (line in Coconut source)
                                _coconut_match_temp_54 = _coconut.getattr(_Bind, '__match_args__', ())  # type: _coconut.typing.Any  #140 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_54, _coconut.tuple):  #140 (line in Coconut source)
                                    raise _coconut.TypeError("_Bind.__match_args__ must be a tuple")  #140 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_54) < 2:  #140 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Bind' only supports %s)" % (_coconut.len(_coconut_match_temp_54),))  #140 (line in Coconut source)
                                _coconut_match_temp_55 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_54[0], _coconut_sentinel)  #140 (line in Coconut source)
                                _coconut_match_temp_56 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_54[1], _coconut_sentinel)  #140 (line in Coconut source)
                                if (_coconut_match_temp_55 is not _coconut_sentinel) and (_coconut_match_temp_56 is not _coconut_sentinel):  #140 (line in Coconut source)
                                    _coconut_match_set_name_m = _coconut_match_temp_55  #140 (line in Coconut source)
                                    _coconut_match_set_name_func = _coconut_match_temp_56  #140 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #140 (line in Coconut source)
                            if _coconut_case_match_check_0:  #140 (line in Coconut source)
                                if _coconut_match_set_name_m is not _coconut_sentinel:  #140 (line in Coconut source)
                                    m = _coconut_match_set_name_m  #140 (line in Coconut source)
                                if _coconut_match_set_name_func is not _coconut_sentinel:  #140 (line in Coconut source)
                                    func = _coconut_match_set_name_func  #140 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #140 (line in Coconut source)
                try:  #141 (line in Coconut source)
                    _coconut_tre_check_0 = _pull is _coconut_recursive_func_0  #141 (line in Coconut source)
                except _coconut.NameError:  #141 (line in Coconut source)
                    _coconut_tre_check_0 = False  #141 (line in Coconut source)
                if _coconut_tre_check_0:  #141 (line in Coconut source)
                    (node, stack,) = (m, (_BindK(func), stack),)  #141 (line in Coconut source)
                    continue  #141 (line in Coconut source)
                else:  #141 (line in Coconut source)
                    return _coconut_tail_call(_pull, m, (_BindK(func), stack))  #141 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #142 (line in Coconut source)
            if TYPE_CHECKING:  #142 (line in Coconut source)
                fair_m = _coconut_sentinel  #142 (line in Coconut source)
                fair_func = _coconut_sentinel  #142 (line in Coconut source)
            _coconut_match_temp_57 = _FairBind  #142 (line in Coconut source)
            _coconut_match_temp_58 = _coconut.getattr(_coconut_match_temp_57, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_57)  #142 (line in Coconut source)
            _coconut_case_match_check_0 = True  #142 (line in Coconut source)
            if _coconut_case_match_check_0:  #142 (line in Coconut source)
                _coconut_case_match_check_0 = False  #142 (line in Coconut source)
                if not _coconut_case_match_check_0:  #142 (line in Coconut source)
                    _coconut_match_set_name_fair_m = _coconut_sentinel  #142 (line in Coconut source)
                    _coconut_match_set_name_fair_func = _coconut_sentinel  #142 (line in Coconut source)
                    if (_coconut_match_temp_58) and (_coconut.isinstance(_coconut_case_match_to_0, _FairBind)):  #142 (line in Coconut source)
                        if TYPE_CHECKING:  #142 (line in Coconut source)
                            _coconut_match_temp_59 = _coconut_case_match_to_0  #142 (line in Coconut source)
                        else:  #142 (line in Coconut source)
                            _coconut_match_temp_59 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #142 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_59) >= 2:  #142 (line in Coconut source)
                            _coconut_match_set_name_fair_m = _coconut_match_temp_59[0]  #142 (line in Coconut source)
                            _coconut_match_set_name_fair_func = _coconut_match_temp_59[1]  #142 (line in Coconut source)
                            _coconut_match_temp_60 = (_coconut.len(_coconut_match_temp_59) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_59) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_59[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_59) == 2  #142 (line in Coconut source)
                            if _coconut_match_temp_60:  #142 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #142 (line in Coconut source)
                    if _coconut_case_match_check_0:  #142 (line in Coconut source)
                        if _coconut_match_set_name_fair_m is not _coconut_sentinel:  #142 (line in Coconut source)
                            fair_m = _coconut_match_set_name_fair_m  #142 (line in Coconut source)
                        if _coconut_match_set_name_fair_func is not _coconut_sentinel:  #142 (line in Coconut source)
                            fair_func = _coconut_match_set_name_fair_func  #142 (line in Coconut source)

                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #142 (line in Coconut source)
                    if (not _coconut_match_temp_58) and (_coconut.isinstance(_coconut_case_match_to_0, _FairBind)):  #142 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_self_match(_FairBind, _coconut_case_match_to_0)  # type: _coconut.bool  #142 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #142 (line in Coconut source)
                    if _coconut_case_match_check_0:  #142 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #142 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #142 (line in Coconut source)
                            if _coconut_match_temp_61:  #142 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_FairBind' only supports 1)")  #142 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #142 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #142 (line in Coconut source)
                            _coconut_match_set_name_fair_m = _coconut_sentinel  #142 (line in Coconut source)
                            _coconut_match_set_name_fair_func = _coconut_sentinel  #142 (line in Coconut source)
                            if not _coconut_match_temp_61:  #142 (line in Coconut source)
                                _coconut_match_temp_62 = _coconut.getattr(_FairBind, '__match_args__', ())  # type: _coconut.typing.Any  #142 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_62, _coconut.tuple):  #142 (line in Coconut source)
                                    raise _coconut.TypeError("_FairBind.__match_args__ must be a tuple")  #142 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_62) < 2:  #142 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_FairBind' only supports %s)" % (_coconut.len(_coconut_match_temp_62),))  #142 (line in Coconut source)
                                _coconut_match_temp_63 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_62[0], _coconut_sentinel)  #142 (line in Coconut source)
                                _coconut_match_temp_64 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_62[1], _coconut_sentinel)  #142 (line in Coconut source)
                                if (_coconut_match_temp_63 is not _coconut_sentinel) and (_coconut_match_temp_64 is not _coconut_sentinel):  #142 (line in Coconut source)
                                    _coconut_match_set_name_fair_m = _coconut_match_temp_63  #142 (line in Coconut source)
                                    _coconut_match_set_name_fair_func = _coconut_match_temp_64  #142 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #142 (line in Coconut source)
                            if _coconut_case_match_check_0:  #142 (line in Coconut source)
                                if _coconut_match_set_name_fair_m is not _coconut_sentinel:  #142 (line in Coconut source)
                                    fair_m = _coconut_match_set_name_fair_m  #142 (line in Coconut source)
                                if _coconut_match_set_name_fair_func is not _coconut_sentinel:  #142 (line in Coconut source)
                                    fair_func = _coconut_match_set_name_fair_func  #142 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #142 (line in Coconut source)
                try:  #143 (line in Coconut source)
                    _coconut_tre_check_0 = _pull is _coconut_recursive_func_0  #143 (line in Coconut source)
                except _coconut.NameError:  #143 (line in Coconut source)
                    _coconut_tre_check_0 = False  #143 (line in Coconut source)
                if _coconut_tre_check_0:  #143 (line in Coconut source)
                    (node, stack,) = (fair_m, (_FairBindK(fair_func), stack),)  #143 (line in Coconut source)
                    continue  #143 (line in Coconut source)
                else:  #143 (line in Coconut source)
                    return _coconut_tail_call(_pull, fair_m, (_FairBindK(fair_func), stack))  #143 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #124 (line in Coconut source)
            if TYPE_CHECKING:  #124 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _Source):  #124 (line in Coconut source)
                    _coconut.match_already_handled()  #124 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _Iter):  #124 (line in Coconut source)
                    _coconut.match_already_handled()  #124 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _Pure):  #124 (line in Coconut source)
                    _coconut.match_already_handled()  #124 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _Empty):  #124 (line in Coconut source)
                    _coconut.match_already_handled()  #124 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _Delay):  #124 (line in Coconut source)
                    _coconut.match_already_handled()  #124 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _Alt):  #124 (line in Coconut source)
                    _coconut.match_already_handled()  #124 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _Interleave):  #124 (line in Coconut source)
                    _coconut.match_already_handled()  #124 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _Bind):  #124 (line in Coconut source)
                    _coconut.match_already_handled()  #124 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _FairBind):  #124 (line in Coconut source)
                    _coconut.match_already_handled()  #124 (line in Coconut source)
                else:  #124 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #124 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #124 (line in Coconut source)

        raise TypeError("not a Logic computation: {_coconut_format_0!r}".format(_coconut_format_0=(node)))  #144 (line in Coconut source)
        return None  #123 (line in Coconut source)


_coconut_recursive_func_0 = _pull  #123 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pull)  #123 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def _answer(x: T.Any, rest: Logic, stack: _Stack) -> (_coconut.typing.Tuple[T.Any, Logic]):  #147 (line in Coconut source)
    while True:  #147 (line in Coconut source)
        if not stack:  #148 (line in Coconut source)
            return (x, rest)  #149 (line in Coconut source)
        frame, above = stack  #150 (line in Coconut source)
        if x is _end:  #151 (line in Coconut source)
# an exhausted left side of <|> or interleave leaves the right side;
#  an exhausted m leaves m >>= f with nothing
            _coconut_case_match_to_1 = frame  #154 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #155 (line in Coconut source)
            if TYPE_CHECKING:  #155 (line in Coconut source)
                right = _coconut_sentinel  #155 (line in Coconut source)
            _coconut_match_temp_65 = _AltK  #155 (line in Coconut source)
            _coconut_match_temp_66 = _coconut.getattr(_coconut_match_temp_65, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_65)  #155 (line in Coconut source)
            _coconut_case_match_check_1 = True  #155 (line in Coconut source)
            if _coconut_case_match_check_1:  #155 (line in Coconut source)
                _coconut_case_match_check_1 = False  #155 (line in Coconut source)
                if not _coconut_case_match_check_1:  #155 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_sentinel  #155 (line in Coconut source)
                    if (_coconut_match_temp_66) and (_coconut.isinstance(_coconut_case_match_to_1, _AltK)):  #155 (line in Coconut source)
                        if TYPE_CHECKING:  #155 (line in Coconut source)
                            _coconut_match_temp_67 = _coconut_case_match_to_1  #155 (line in Coconut source)
                        else:  #155 (line in Coconut source)
                            _coconut_match_temp_67 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #155 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_67) >= 1:  #155 (line in Coconut source)
                            _coconut_match_set_name_right = _coconut_match_temp_67[0]  #155 (line in Coconut source)
                            _coconut_match_temp_68 = (_coconut.len(_coconut_match_temp_67) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_67) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_67[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_67) == 1  #155 (line in Coconut source)
                            if _coconut_match_temp_68:  #155 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #155 (line in Coconut source)
                    if _coconut_case_match_check_1:  #155 (line in Coconut source)
                        if _coconut_match_set_name_right is not _coconut_sentinel:  #155 (line in Coconut source)
                            right = _coconut_match_set_name_right  #155 (line in Coconut source)

                if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #155 (line in Coconut source)
                    if (not _coconut_match_temp_66) and (_coconut.isinstance(_coconut_case_match_to_1, _AltK)):  #155 (line in Coconut source)
                        _coconut_match_temp_69 = _coconut_self_match(_AltK, _coconut_case_match_to_1)  # type: _coconut.bool  #155 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #155 (line in Coconut source)
                    if _coconut_case_match_check_1:  #155 (line in Coconut source)
                        _coconut_case_match_check_1 = False  #155 (line in Coconut source)
                        if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #155 (line in Coconut source)
                            _coconut_match_set_name_right = _coconut_sentinel  #155 (line in Coconut source)
                            if _coconut_match_temp_69:  #155 (line in Coconut source)
                                _coconut_match_set_name_right = _coconut_case_match_to_1  #155 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #155 (line in Coconut source)
                            if _coconut_case_match_check_1:  #155 (line in Coconut source)
                                if _coconut_match_set_name_right is not _coconut_sentinel:  #155 (line in Coconut source)
                                    right = _coconut_match_set_name_right  #155 (line in Coconut source)

                        if not _coconut_case_match_check_1:  #155 (line in Coconut source)
                            _coconut_match_set_name_right = _coconut_sentinel  #155 (line in Coconut source)
                            if not _coconut_match_temp_69:  #155 (line in Coconut source)
                                _coconut_match_temp_70 = _coconut.getattr(_AltK, '__match_args__', ())  # type: _coconut.typing.Any  #155 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_70, _coconut.tuple):  #155 (line in Coconut source)
                                    raise _coconut.TypeError("_AltK.__match_args__ must be a tuple")  #155 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_70) < 1:  #155 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_AltK' only supports %s)" % (_coconut.len(_coconut_match_temp_70),))  #155 (line in Coconut source)
                                _coconut_match_temp_71 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_70[0], _coconut_sentinel)  #155 (line in Coconut source)
                                if _coconut_match_temp_71 is not _coconut_sentinel:  #155 (line in Coconut source)
                                    _coconut_match_set_name_right = _coconut_match_temp_71  #155 (line in Coconut source)
                                    _coconut_case_match_check_1 = True  #155 (line in Coconut source)
                            if _coconut_case_match_check_1:  #155 (line in Coconut source)
                                if _coconut_match_set_name_right is not _coconut_sentinel:  #155 (line in Coconut source)
                                    right = _coconut_match_set_name_right  #155 (line in Coconut source)




            if _coconut_case_match_check_1 is True:  #155 (line in Coconut source)
                return _coconut_tail_call(_pull, right, above)  #156 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #157 (line in Coconut source)
                if TYPE_CHECKING:  #157 (line in Coconut source)
                    second = _coconut_sentinel  #157 (line in Coconut source)
                _coconut_match_temp_72 = _InterleaveK  #157 (line in Coconut source)
                _coconut_match_temp_73 = _coconut.getattr(_coconut_match_temp_72, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_72, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_72)  #157 (line in Coconut source)
                _coconut_case_match_check_1 = True  #157 (line in Coconut source)
                if _coconut_case_match_check_1:  #157 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #157 (line in Coconut source)
                    if not _coconut_case_match_check_1:  #157 (line in Coconut source)
                        _coconut_match_set_name_second = _coconut_sentinel  #157 (line in Coconut source)
                        if (_coconut_match_temp_73) and (_coconut.isinstance(_coconut_case_match_to_1, _InterleaveK)):  #157 (line in Coconut source)
                            if TYPE_CHECKING:  #157 (line in Coconut source)
                                _coconut_match_temp_74 = _coconut_case_match_to_1  #157 (line in Coconut source)
                            else:  #157 (line in Coconut source)
                                _coconut_match_temp_74 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #157 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_74) >= 1:  #157 (line in Coconut source)
                                _coconut_match_set_name_second = _coconut_match_temp_74[0]  #157 (line in Coconut source)
                                _coconut_match_temp_75 = (_coconut.len(_coconut_match_temp_74) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_74) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_74[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_74) == 1  #157 (line in Coconut source)
                                if _coconut_match_temp_75:  #157 (line in Coconut source)
                                    _coconut_case_match_check_1 = True  #157 (line in Coconut source)
                        if _coconut_case_match_check_1:  #157 (line in Coconut source)
                            if _coconut_match_set_name_second is not _coconut_sentinel:  #157 (line in Coconut source)
                                second = _coconut_match_set_name_second  #157 (line in Coconut source)

                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #157 (line in Coconut source)
                        if (not _coconut_match_temp_73) and (_coconut.isinstance(_coconut_case_match_to_1, _InterleaveK)):  #157 (line in Coconut source)
                            _coconut_match_temp_76 = _coconut_self_match(_InterleaveK, _coconut_case_match_to_1)  # type: _coconut.bool  #157 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #157 (line in Coconut source)
                        if _coconut_case_match_check_1:  #157 (line in Coconut source)
                            _coconut_case_match_check_1 = False  #157 (line in Coconut source)
                            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #157 (line in Coconut source)
                                _coconut_match_set_name_second = _coconut_sentinel  #157 (line in Coconut source)
                                if _coconut_match_temp_76:  #157 (line in Coconut source)
                                    _coconut_match_set_name_second = _coconut_case_match_to_1  #157 (line in Coconut source)
                                    _coconut_case_match_check_1 = True  #157 (line in Coconut source)
                                if _coconut_case_match_check_1:  #157 (line in Coconut source)
                                    if _coconut_match_set_name_second is not _coconut_sentinel:  #157 (line in Coconut source)
                                        second = _coconut_match_set_name_second  #157 (line in Coconut source)

                            if not _coconut_case_match_check_1:  #157 (line in Coconut source)
                                _coconut_match_set_name_second = _coconut_sentinel  #157 (line in Coconut source)
                                if not _coconut_match_temp_76:  #157 (line in Coconut source)
                                    _coconut_match_temp_77 = _coconut.getattr(_InterleaveK, '__match_args__', ())  # type: _coconut.typing.Any  #157 (line in Coconut source)
                                    if not _coconut.isinstance(_coconut_match_temp_77, _coconut.tuple):  #157 (line in Coconut source)
                                        raise _coconut.TypeError("_InterleaveK.__match_args__ must be a tuple")  #157 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_77) < 1:  #157 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_InterleaveK' only supports %s)" % (_coconut.len(_coconut_match_temp_77),))  #157 (line in Coconut source)
                                    _coconut_match_temp_78 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_77[0], _coconut_sentinel)  #157 (line in Coconut source)
                                    if _coconut_match_temp_78 is not _coconut_sentinel:  #157 (line in Coconut source)
                                        _coconut_match_set_name_second = _coconut_match_temp_78  #157 (line in Coconut source)
                                        _coconut_case_match_check_1 = True  #157 (line in Coconut source)
                                if _coconut_case_match_check_1:  #157 (line in Coconut source)
                                    if _coconut_match_set_name_second is not _coconut_sentinel:  #157 (line in Coconut source)
                                        second = _coconut_match_set_name_second  #157 (line in Coconut source)




                if _coconut_case_match_check_1 is True:  #157 (line in Coconut source)
                    return _coconut_tail_call(_pull, second, above)  #158 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #154 (line in Coconut source)
                if TYPE_CHECKING:  #154 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, _AltK):  #154 (line in Coconut source)
                        _coconut.match_already_handled()  #154 (line in Coconut source)
                    elif _coconut.isinstance(_coconut_case_match_to_1, _InterleaveK):  #154 (line in Coconut source)
                        _coconut.match_already_handled()  #154 (line in Coconut source)
                    else:  #154 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_1)  #154 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_1)  #154 (line in Coconut source)

            try:  #159 (line in Coconut source)
                _coconut_tre_check_0 = _answer is _coconut_recursive_func_1  #159 (line in Coconut source)
            except _coconut.NameError:  #159 (line in Coconut source)
                _coconut_tre_check_0 = False  #159 (line in Coconut source)
            if _coconut_tre_check_0:  #159 (line in Coconut source)
                (x, rest, stack,) = (x, rest, above,)  #159 (line in Coconut source)
                continue  #159 (line in Coconut source)
            else:  #159 (line in Coconut source)
                return _coconut_tail_call(_answer, x, rest, above)  #159 (line in Coconut source)

        _coconut_case_match_to_2 = frame  #160 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #161 (line in Coconut source)
        if TYPE_CHECKING:  #161 (line in Coconut source)
            alt_right = _coconut_sentinel  #161 (line in Coconut source)
        _coconut_match_temp_79 = _AltK  #161 (line in Coconut source)
        _coconut_match_temp_80 = _coconut.getattr(_coconut_match_temp_79, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_79, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_79)  #161 (line in Coconut source)
        _coconut_case_match_check_2 = True  #161 (line in Coconut source)
        if _coconut_case_match_check_2:  #161 (line in Coconut source)
            _coconut_case_match_check_2 = False  #161 (line in Coconut source)
            if not _coconut_case_match_check_2:  #161 (line in Coconut source)
                _coconut_match_set_name_alt_right = _coconut_sentinel  #161 (line in Coconut source)
                if (_coconut_match_temp_80) and (_coconut.isinstance(_coconut_case_match_to_2, _AltK)):  #161 (line in Coconut source)
                    if TYPE_CHECKING:  #161 (line in Coconut source)
                        _coconut_match_temp_81 = _coconut_case_match_to_2  #161 (line in Coconut source)
                    else:  #161 (line in Coconut source)
                        _coconut_match_temp_81 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #161 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_81) >= 1:  #161 (line in Coconut source)
                        _coconut_match_set_name_alt_right = _coconut_match_temp_81[0]  #161 (line in Coconut source)
                        _coconut_match_temp_82 = (_coconut.len(_coconut_match_temp_81) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_81) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_81[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_81) == 1  #161 (line in Coconut source)
                        if _coconut_match_temp_82:  #161 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #161 (line in Coconut source)
                if _coconut_case_match_check_2:  #161 (line in Coconut source)
                    if _coconut_match_set_name_alt_right is not _coconut_sentinel:  #161 (line in Coconut source)
                        alt_right = _coconut_match_set_name_alt_right  #161 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #161 (line in Coconut source)
                if (not _coconut_match_temp_80) and (_coconut.isinstance(_coconut_case_match_to_2, _AltK)):  #161 (line in Coconut source)
                    _coconut_match_temp_83 = _coconut_self_match(_AltK, _coconut_case_match_to_2)  # type: _coconut.bool  #161 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #161 (line in Coconut source)
                if _coconut_case_match_check_2:  #161 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #161 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #161 (line in Coconut source)
                        _coconut_match_set_name_alt_right = _coconut_sentinel  #161 (line in Coconut source)
                        if _coconut_match_temp_83:  #161 (line in Coconut source)
                            _coconut_match_set_name_alt_right = _coconut_case_match_to_2  #161 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #161 (line in Coconut source)
                        if _coconut_case_match_check_2:  #161 (line in Coconut source)
                            if _coconut_match_set_name_alt_right is not _coconut_sentinel:  #161 (line in Coconut source)
                                alt_right = _coconut_match_set_name_alt_right  #161 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #161 (line in Coconut source)
                        _coconut_match_set_name_alt_right = _coconut_sentinel  #161 (line in Coconut source)
                        if not _coconut_match_temp_83:  #161 (line in Coconut source)
                            _coconut_match_temp_84 = _coconut.getattr(_AltK, '__match_args__', ())  # type: _coconut.typing.Any  #161 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_84, _coconut.tuple):  #161 (line in Coconut source)
                                raise _coconut.TypeError("_AltK.__match_args__ must be a tuple")  #161 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_84) < 1:  #161 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_AltK' only supports %s)" % (_coconut.len(_coconut_match_temp_84),))  #161 (line in Coconut source)
                            _coconut_match_temp_85 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_84[0], _coconut_sentinel)  #161 (line in Coconut source)
                            if _coconut_match_temp_85 is not _coconut_sentinel:  #161 (line in Coconut source)
                                _coconut_match_set_name_alt_right = _coconut_match_temp_85  #161 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #161 (line in Coconut source)
                        if _coconut_case_match_check_2:  #161 (line in Coconut source)
                            if _coconut_match_set_name_alt_right is not _coconut_sentinel:  #161 (line in Coconut source)
                                alt_right = _coconut_match_set_name_alt_right  #161 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #161 (line in Coconut source)
            try:  #162 (line in Coconut source)
                _coconut_tre_check_0 = _answer is _coconut_recursive_func_1  #162 (line in Coconut source)
            except _coconut.NameError:  #162 (line in Coconut source)
                _coconut_tre_check_0 = False  #162 (line in Coconut source)
            if _coconut_tre_check_0:  #162 (line in Coconut source)
                (x, rest, stack,) = (x, _alt(rest, alt_right), above,)  #162 (line in Coconut source)
                continue  #162 (line in Coconut source)
            else:  #162 (line in Coconut source)
                return _coconut_tail_call(_answer, x, _alt(rest, alt_right), above)  #162 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #163 (line in Coconut source)
            if TYPE_CHECKING:  #163 (line in Coconut source)
                other = _coconut_sentinel  #163 (line in Coconut source)
            _coconut_match_temp_86 = _InterleaveK  #163 (line in Coconut source)
            _coconut_match_temp_87 = _coconut.getattr(_coconut_match_temp_86, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_86, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_86)  #163 (line in Coconut source)
            _coconut_case_match_check_2 = True  #163 (line in Coconut source)
            if _coconut_case_match_check_2:  #163 (line in Coconut source)
                _coconut_case_match_check_2 = False  #163 (line in Coconut source)
                if not _coconut_case_match_check_2:  #163 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_sentinel  #163 (line in Coconut source)
                    if (_coconut_match_temp_87) and (_coconut.isinstance(_coconut_case_match_to_2, _InterleaveK)):  #163 (line in Coconut source)
                        if TYPE_CHECKING:  #163 (line in Coconut source)
                            _coconut_match_temp_88 = _coconut_case_match_to_2  #163 (line in Coconut source)
                        else:  #163 (line in Coconut source)
                            _coconut_match_temp_88 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #163 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_88) >= 1:  #163 (line in Coconut source)
                            _coconut_match_set_name_other = _coconut_match_temp_88[0]  #163 (line in Coconut source)
                            _coconut_match_temp_89 = (_coconut.len(_coconut_match_temp_88) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_88) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_88[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_88) == 1  #163 (line in Coconut source)
                            if _coconut_match_temp_89:  #163 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #163 (line in Coconut source)
                    if _coconut_case_match_check_2:  #163 (line in Coconut source)
                        if _coconut_match_set_name_other is not _coconut_sentinel:  #163 (line in Coconut source)
                            other = _coconut_match_set_name_other  #163 (line in Coconut source)
# interleave m1 m2 = a <|> interleave m2 m1' where Just (a, m1') = msplit m1
                if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #163 (line in Coconut source)
                    if (not _coconut_match_temp_87) and (_coconut.isinstance(_coconut_case_match_to_2, _InterleaveK)):  #163 (line in Coconut source)
                        _coconut_match_temp_90 = _coconut_self_match(_InterleaveK, _coconut_case_match_to_2)  # type: _coconut.bool  #163 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #163 (line in Coconut source)
                    if _coconut_case_match_check_2:  #163 (line in Coconut source)
                        _coconut_case_match_check_2 = False  #163 (line in Coconut source)
                        if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #163 (line in Coconut source)
                            _coconut_match_set_name_other = _coconut_sentinel  #163 (line in Coconut source)
                            if _coconut_match_temp_90:  #163 (line in Coconut source)
                                _coconut_match_set_name_other = _coconut_case_match_to_2  #163 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #163 (line in Coconut source)
                            if _coconut_case_match_check_2:  #163 (line in Coconut source)
                                if _coconut_match_set_name_other is not _coconut_sentinel:  #163 (line in Coconut source)
                                    other = _coconut_match_set_name_other  #163 (line in Coconut source)

                        if not _coconut_case_match_check_2:  #163 (line in Coconut source)
                            _coconut_match_set_name_other = _coconut_sentinel  #163 (line in Coconut source)
                            if not _coconut_match_temp_90:  #163 (line in Coconut source)
                                _coconut_match_temp_91 = _coconut.getattr(_InterleaveK, '__match_args__', ())  # type: _coconut.typing.Any  #163 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_91, _coconut.tuple):  #163 (line in Coconut source)
                                    raise _coconut.TypeError("_InterleaveK.__match_args__ must be a tuple")  #163 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_91) < 1:  #163 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_InterleaveK' only supports %s)" % (_coconut.len(_coconut_match_temp_91),))  #163 (line in Coconut source)
                                _coconut_match_temp_92 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_91[0], _coconut_sentinel)  #163 (line in Coconut source)
                                if _coconut_match_temp_92 is not _coconut_sentinel:  #163 (line in Coconut source)
                                    _coconut_match_set_name_other = _coconut_match_temp_92  #163 (line in Coconut source)
                                    _coconut_case_match_check_2 = True  #163 (line in Coconut source)
                            if _coconut_case_match_check_2:  #163 (line in Coconut source)
                                if _coconut_match_set_name_other is not _coconut_sentinel:  #163 (line in Coconut source)
                                    other = _coconut_match_set_name_other  #163 (line in Coconut source)




            if _coconut_case_match_check_2 is True:  #163 (line in Coconut source)
                try:  #165 (line in Coconut source)
                    _coconut_tre_check_0 = _answer is _coconut_recursive_func_1  #165 (line in Coconut source)
                except _coconut.NameError:  #165 (line in Coconut source)
                    _coconut_tre_check_0 = False  #165 (line in Coconut source)
                if _coconut_tre_check_0:  #165 (line in Coconut source)
                    (x, rest, stack,) = (x, _interleave(other, rest), above,)  #165 (line in Coconut source)
                    continue  #165 (line in Coconut source)
                else:  #165 (line in Coconut source)
                    return _coconut_tail_call(_answer, x, _interleave(other, rest), above)  #165 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #166 (line in Coconut source)
            if TYPE_CHECKING:  #166 (line in Coconut source)
                func = _coconut_sentinel  #166 (line in Coconut source)
            _coconut_match_temp_93 = _BindK  #166 (line in Coconut source)
            _coconut_match_temp_94 = _coconut.getattr(_coconut_match_temp_93, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_93, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_93)  #166 (line in Coconut source)
            _coconut_case_match_check_2 = True  #166 (line in Coconut source)
            if _coconut_case_match_check_2:  #166 (line in Coconut source)
                _coconut_case_match_check_2 = False  #166 (line in Coconut source)
                if not _coconut_case_match_check_2:  #166 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #166 (line in Coconut source)
                    if (_coconut_match_temp_94) and (_coconut.isinstance(_coconut_case_match_to_2, _BindK)):  #166 (line in Coconut source)
                        if TYPE_CHECKING:  #166 (line in Coconut source)
                            _coconut_match_temp_95 = _coconut_case_match_to_2  #166 (line in Coconut source)
                        else:  #166 (line in Coconut source)
                            _coconut_match_temp_95 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #166 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_95) >= 1:  #166 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_95[0]  #166 (line in Coconut source)
                            _coconut_match_temp_96 = (_coconut.len(_coconut_match_temp_95) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_95) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_95[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_95) == 1  #166 (line in Coconut source)
                            if _coconut_match_temp_96:  #166 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #166 (line in Coconut source)
                    if _coconut_case_match_check_2:  #166 (line in Coconut source)
                        if _coconut_match_set_name_func is not _coconut_sentinel:  #166 (line in Coconut source)
                            func = _coconut_match_set_name_func  #166 (line in Coconut source)
# (a <|> m') >>= f = f a <|> (m' >>= f)
                if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #166 (line in Coconut source)
                    if (not _coconut_match_temp_94) and (_coconut.isinstance(_coconut_case_match_to_2, _BindK)):  #166 (line in Coconut source)
                        _coconut_match_temp_97 = _coconut_self_match(_BindK, _coconut_case_match_to_2)  # type: _coconut.bool  #166 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #166 (line in Coconut source)
                    if _coconut_case_match_check_2:  #166 (line in Coconut source)
                        _coconut_case_match_check_2 = False  #166 (line in Coconut source)
                        if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #166 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_sentinel  #166 (line in Coconut source)
                            if _coconut_match_temp_97:  #166 (line in Coconut source)
                                _coconut_match_set_name_func = _coconut_case_match_to_2  #166 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #166 (line in Coconut source)
                            if _coconut_case_match_check_2:  #166 (line in Coconut source)
                                if _coconut_match_set_name_func is not _coconut_sentinel:  #166 (line in Coconut source)
                                    func = _coconut_match_set_name_func  #166 (line in Coconut source)

                        if not _coconut_case_match_check_2:  #166 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_sentinel  #166 (line in Coconut source)
                            if not _coconut_match_temp_97:  #166 (line in Coconut source)
                                _coconut_match_temp_98 = _coconut.getattr(_BindK, '__match_args__', ())  # type: _coconut.typing.Any  #166 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_98, _coconut.tuple):  #166 (line in Coconut source)
                                    raise _coconut.TypeError("_BindK.__match_args__ must be a tuple")  #166 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_98) < 1:  #166 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_BindK' only supports %s)" % (_coconut.len(_coconut_match_temp_98),))  #166 (line in Coconut source)
                                _coconut_match_temp_99 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_98[0], _coconut_sentinel)  #166 (line in Coconut source)
                                if _coconut_match_temp_99 is not _coconut_sentinel:  #166 (line in Coconut source)
                                    _coconut_match_set_name_func = _coconut_match_temp_99  #166 (line in Coconut source)
                                    _coconut_case_match_check_2 = True  #166 (line in Coconut source)
                            if _coconut_case_match_check_2:  #166 (line in Coconut source)
                                if _coconut_match_set_name_func is not _coconut_sentinel:  #166 (line in Coconut source)
                                    func = _coconut_match_set_name_func  #166 (line in Coconut source)




            if _coconut_case_match_check_2 is True:  #166 (line in Coconut source)
                return _coconut_tail_call(_pull, _alt(asLogic(func(x)), _Bind(rest, func)), above)  #168 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #169 (line in Coconut source)
            if TYPE_CHECKING:  #169 (line in Coconut source)
                fair_func = _coconut_sentinel  #169 (line in Coconut source)
            _coconut_match_temp_100 = _FairBindK  #169 (line in Coconut source)
            _coconut_match_temp_101 = _coconut.getattr(_coconut_match_temp_100, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_100, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_100)  #169 (line in Coconut source)
            _coconut_case_match_check_2 = True  #169 (line in Coconut source)
            if _coconut_case_match_check_2:  #169 (line in Coconut source)
                _coconut_case_match_check_2 = False  #169 (line in Coconut source)
                if not _coconut_case_match_check_2:  #169 (line in Coconut source)
                    _coconut_match_set_name_fair_func = _coconut_sentinel  #169 (line in Coconut source)
                    if (_coconut_match_temp_101) and (_coconut.isinstance(_coconut_case_match_to_2, _FairBindK)):  #169 (line in Coconut source)
                        if TYPE_CHECKING:  #169 (line in Coconut source)
                            _coconut_match_temp_102 = _coconut_case_match_to_2  #169 (line in Coconut source)
                        else:  #169 (line in Coconut source)
                            _coconut_match_temp_102 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #169 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_102) >= 1:  #169 (line in Coconut source)
                            _coconut_match_set_name_fair_func = _coconut_match_temp_102[0]  #169 (line in Coconut source)
                            _coconut_match_temp_103 = (_coconut.len(_coconut_match_temp_102) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_102) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_102[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_102) == 1  #169 (line in Coconut source)
                            if _coconut_match_temp_103:  #169 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #169 (line in Coconut source)
                    if _coconut_case_match_check_2:  #169 (line in Coconut source)
                        if _coconut_match_set_name_fair_func is not _coconut_sentinel:  #169 (line in Coconut source)
                            fair_func = _coconut_match_set_name_fair_func  #169 (line in Coconut source)
# (a <|> m') >>- f = interleave (f a) (m' >>- f)
                if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #169 (line in Coconut source)
                    if (not _coconut_match_temp_101) and (_coconut.isinstance(_coconut_case_match_to_2, _FairBindK)):  #169 (line in Coconut source)
                        _coconut_match_temp_104 = _coconut_self_match(_FairBindK, _coconut_case_match_to_2)  # type: _coconut.bool  #169 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #169 (line in Coconut source)
                    if _coconut_case_match_check_2:  #169 (line in Coconut source)
                        _coconut_case_match_check_2 = False  #169 (line in Coconut source)
                        if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #169 (line in Coconut source)
                            _coconut_match_set_name_fair_func = _coconut_sentinel  #169 (line in Coconut source)
                            if _coconut_match_temp_104:  #169 (line in Coconut source)
                                _coconut_match_set_name_fair_func = _coconut_case_match_to_2  #169 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #169 (line in Coconut source)
                            if _coconut_case_match_check_2:  #169 (line in Coconut source)
                                if _coconut_match_set_name_fair_func is not _coconut_sentinel:  #169 (line in Coconut source)
                                    fair_func = _coconut_match_set_name_fair_func  #169 (line in Coconut source)

                        if not _coconut_case_match_check_2:  #169 (line in Coconut source)
                            _coconut_match_set_name_fair_func = _coconut_sentinel  #169 (line in Coconut source)
                            if not _coconut_match_temp_104:  #169 (line in Coconut source)
                                _coconut_match_temp_105 = _coconut.getattr(_FairBindK, '__match_args__', ())  # type: _coconut.typing.Any  #169 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_105, _coconut.tuple):  #169 (line in Coconut source)
                                    raise _coconut.TypeError("_FairBindK.__match_args__ must be a tuple")  #169 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_105) < 1:  #169 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_FairBindK' only supports %s)" % (_coconut.len(_coconut_match_temp_105),))  #169 (line in Coconut source)
                                _coconut_match_temp_106 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_105[0], _coconut_sentinel)  #169 (line in Coconut source)
                                if _coconut_match_temp_106 is not _coconut_sentinel:  #169 (line in Coconut source)
                                    _coconut_match_set_name_fair_func = _coconut_match_temp_106  #169 (line in Coconut source)
                                    _coconut_case_match_check_2 = True  #169 (line in Coconut source)
                            if _coconut_case_match_check_2:  #169 (line in Coconut source)
                                if _coconut_match_set_name_fair_func is not _coconut_sentinel:  #169 (line in Coconut source)
                                    fair_func = _coconut_match_set_name_fair_func  #169 (line in Coconut source)




            if _coconut_case_match_check_2 is True:  #169 (line in Coconut source)
                return _coconut_tail_call(_pull, _interleave(asLogic(fair_func(x)), _FairBind(rest, fair_func)), above)  #171 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _AltK):  #160 (line in Coconut source)
                    _coconut.match_already_handled()  #160 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_2, _InterleaveK):  #160 (line in Coconut source)
                    _coconut.match_already_handled()  #160 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_2, _BindK):  #160 (line in Coconut source)
                    _coconut.match_already_handled()  #160 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_2, _FairBindK):  #160 (line in Coconut source)
                    _coconut.match_already_handled()  #160 (line in Coconut source)
                else:  #160 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #160 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #160 (line in Coconut source)

        raise TypeError("not a Logic frame: {_coconut_format_0!r}".format(_coconut_format_0=(frame)))  #172 (line in Coconut source)
        return None  #147 (line in Coconut source)


_coconut_recursive_func_1 = _answer  #147 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer)  #147 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def _alt(left: Logic, right: Logic) -> Logic:  #175 (line in Coconut source)
    if (isinstance)(left, _Empty):  #175 (line in Coconut source)
        return right  #175 (line in Coconut source)
    if (isinstance)(right, _Empty):  #175 (line in Coconut source)
        return left  #175 (line in Coconut source)
    return _coconut_tail_call(_Alt, left, right)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alt)  #175 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def _interleave(left: Logic, right: Logic) -> Logic:  #182 (line in Coconut source)
    if (isinstance)(left, _Empty):  #182 (line in Coconut source)
        return right  #182 (line in Coconut source)
    if (isinstance)(right, _Empty):  #182 (line in Coconut source)
        return left  #182 (line in Coconut source)
    return _coconut_tail_call(_Interleave, left, right)  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interleave)  #182 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def _pull_from(state: (_coconut.typing.Tuple[T.Any, Logic])) -> (_coconut.typing.Tuple[T.Any, Logic]):  #189 (line in Coconut source)
    return _coconut_tail_call(_pull, state[1], ())  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pull_from)  #189 (line in Coconut source)


def results(m: T.Any) -> T.Iterator[T.Any]:  #193 (line in Coconut source)
    """
    results :: Logic a -> [a]
    -- a lazy iterator over the results (also what toList and the other
    --  Foldable functions use)
    """  #198 (line in Coconut source)
    return ((map)(_coconut.operator.itemgetter((0)), (takewhile)(((lambda _: _[0] is not _end) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _[0] is not _end)), _coconut_iter_getitem(iterate(_pull_from, (None, asLogic(m))), _coconut.slice(1, None)))))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(results)  #193 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def _split(m: T.Any) -> (_coconut.typing.Tuple[T.Any, Logic]):  #206 (line in Coconut source)
    return _coconut_tail_call(_pull, asLogic(m), ())  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split)  #206 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def delay(thunk: _coconut.typing.Callable[[], T.Any]) -> Logic:  #210 (line in Coconut source)
    """
    delay :: (() -> Logic a) -> Logic a
    -- the computation thunk() returns, computed only once its results are
    --  needed (Python is strict, so a recursive search like
    --  nats(n) = pure(n) <|> delay(() => nats(n + 1)) needs it to not
    --  unfold forever)
    """  #217 (line in Coconut source)
    return _coconut_tail_call(_Delay, thunk)  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delay)  #210 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def interleave(m1: T.Any, m2: T.Any) -> Logic:  #221 (line in Coconut source)
    """
    interleave :: MonadLogic m => m a -> m a -> m a
    -- fair disjunction: alternates between the results of m1 and m2
    """  #225 (line in Coconut source)
    return _coconut_tail_call(_interleave, asLogic(m1), asLogic(m2))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interleave)  #221 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def fairBind(m: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Logic:  #229 (line in Coconut source)
    """
    (>>-) :: MonadLogic m => m a -> (a -> m b) -> m b
    -- fair conjunction: like bind, but interleaves the results of func
    --  over m's results instead of exhausting func's first results first,
    --  so an infinite func(x) can't hide the others
    """  #235 (line in Coconut source)
    return _coconut_tail_call(_FairBind, asLogic(m), func)  #236 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(fairBind)  #229 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def _coconut_op_U3e_U3e_U2d(m, func) -> Logic:  #242 (line in Coconut source)
    """
    (>>-) :: MonadLogic m => m a -> (a -> m b) -> m b
    """  #245 (line in Coconut source)
    return _coconut_tail_call(fairBind, m, func)  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U3e_U2d)  #242 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def msplit(m: T.Any) -> Logic:  #249 (line in Coconut source)
    """
    msplit :: MonadLogic m => m a -> m (Maybe (a, m a))
    -- one result: Just((m's first result, a computation of the rest)),
    --  or Nothing if m has no results
    """  #254 (line in Coconut source)
    return _coconut_tail_call(_Delay, lambda: (_msplit_result)(_split(m)))  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(msplit)  #249 (line in Coconut source)


@_coconut_tco  #258 (line in Coconut source)
def _msplit_result(split: (_coconut.typing.Tuple[T.Any, Logic])) -> Logic:  #258 (line in Coconut source)
    return _coconut_tail_call(_Pure, nothing if split[0] is _end else Just(split))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_msplit_result)  #258 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def ifte(cond: T.Any, then: _coconut.typing.Callable[[T.Any], T.Any], else_: T.Any) -> Logic:  #262 (line in Coconut source)
    """
    ifte :: MonadLogic m => m a -> (a -> m b) -> m b -> m b
    -- logical conditional (soft cut): cond >>= then if cond has any
    --  results, otherwise else_
    """  #267 (line in Coconut source)
    return _coconut_tail_call(_Delay, lambda: (_ifte_result)(then, else_, _split(cond)))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifte)  #262 (line in Coconut source)


def _ifte_result(then: _coconut.typing.Callable[[T.Any], T.Any], else_: T.Any, split: (_coconut.typing.Tuple[T.Any, Logic]),) -> Logic:  #271 (line in Coconut source)
    _coconut_where_x_0, _coconut_where_rest_0 = split  #277 (line in Coconut source)


    return asLogic(else_) if _coconut_where_x_0 is _end else _Bind(_alt(_Pure(_coconut_where_x_0), _coconut_where_rest_0), then)  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ifte_result)  #271 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def once(m: T.Any) -> Logic:  #280 (line in Coconut source)
    """
    once :: MonadLogic m => m a -> m a
    -- only m's first result (pruning the rest of the search)
    """  #284 (line in Coconut source)
    return _coconut_tail_call(_Delay, lambda: ((lambda x: _Empty() if x is _end else _Pure(x)))(_split(m)[0]))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(once)  #280 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def lnot(m: T.Any) -> Logic:  #288 (line in Coconut source)
    """
    lnot :: MonadLogic m => m a -> m ()
    -- logical negation: () if m has no results, otherwise no results
    """  #292 (line in Coconut source)
    return _coconut_tail_call(_Delay, lambda: _Pure(()) if _split(m)[0] is _end else _Empty())  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lnot)  #288 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def reflect(result: T.Any) -> Logic:  #296 (line in Coconut source)
    """
    reflect :: MonadLogic m => Maybe (a, m a) -> m a
    -- undoes msplit: msplit(m) >>= reflect has the same results as m
    """  #300 (line in Coconut source)
    _coconut_case_match_to_3 = result  #301 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #302 (line in Coconut source)
    if TYPE_CHECKING:  #302 (line in Coconut source)
        x = _coconut_sentinel  #302 (line in Coconut source)
        rest = _coconut_sentinel  #302 (line in Coconut source)
    _coconut_match_temp_107 = Just  #302 (line in Coconut source)
    _coconut_match_temp_108 = _coconut.getattr(_coconut_match_temp_107, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_107, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_107)  #302 (line in Coconut source)
    _coconut_case_match_check_3 = True  #302 (line in Coconut source)
    _coconut_match_temp_109 = False  #302 (line in Coconut source)
    _coconut_match_temp_110 = False  #302 (line in Coconut source)
    if _coconut_case_match_check_3:  #302 (line in Coconut source)
        _coconut_case_match_check_3 = False  #302 (line in Coconut source)
        if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #302 (line in Coconut source)
            _coconut_match_temp_111 = False  #302 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #302 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #302 (line in Coconut source)
            if (_coconut_match_temp_108) and (_coconut.isinstance(_coconut_case_match_to_3, Just)):  #302 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_case_match_to_3  #302 (line in Coconut source)
                if TYPE_CHECKING:  #302 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_match_temp_112  #302 (line in Coconut source)
                else:  #302 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_tuple_getitem(_coconut_match_temp_112, _coconut_all_fields)  #302 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_113) >= 1:  #302 (line in Coconut source)
                    _coconut_match_temp_114 = _coconut_match_temp_113[0]  #302 (line in Coconut source)
                    _coconut_match_temp_115 = (_coconut.len(_coconut_match_temp_113) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_112, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_113) <= _coconut.len(_coconut.getattr(_coconut_match_temp_112, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_112, "_coconut_data_defaults", {}) and _coconut_match_temp_113[i] == _coconut.getattr(_coconut_match_temp_112, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_112, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_112, "__match_args__") else _coconut.len(_coconut_match_temp_113) == 1  #302 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_114, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_114, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_114) == 2) and (_coconut_match_temp_115):  #302 (line in Coconut source)
                        _coconut_match_temp_111 = _coconut.isinstance(_coconut_match_temp_114, _coconut.str_like_types)  #302 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_114[0]  #302 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_114[1]  #302 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #302 (line in Coconut source)
            if _coconut_case_match_check_3:  #302 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #302 (line in Coconut source)
                    x = _coconut_match_set_name_x  #302 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #302 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #302 (line in Coconut source)
            if _coconut_case_match_check_3 and (_coconut_match_temp_111):  #302 (line in Coconut source)
                _coconut_match_temp_109 = True  #302 (line in Coconut source)

        if not _coconut_case_match_check_3:  #302 (line in Coconut source)
            if (not _coconut_match_temp_108) and (_coconut.isinstance(_coconut_case_match_to_3, Just)):  #302 (line in Coconut source)
                _coconut_match_temp_116 = _coconut_self_match(Just, _coconut_case_match_to_3)  # type: _coconut.bool  #302 (line in Coconut source)
                _coconut_case_match_check_3 = True  #302 (line in Coconut source)
            _coconut_match_temp_117 = False  #302 (line in Coconut source)
            _coconut_match_temp_118 = False  #302 (line in Coconut source)
            if _coconut_case_match_check_3:  #302 (line in Coconut source)
                _coconut_case_match_check_3 = False  #302 (line in Coconut source)
                if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #302 (line in Coconut source)
                    _coconut_match_temp_119 = False  #302 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #302 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #302 (line in Coconut source)
                    if (_coconut_match_temp_116) and ((_coconut.isinstance(_coconut_case_match_to_3, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_3) == 2):  #302 (line in Coconut source)
                        _coconut_match_temp_119 = _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)  #302 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_case_match_to_3[0]  #302 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_case_match_to_3[1]  #302 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #302 (line in Coconut source)
                    if _coconut_case_match_check_3:  #302 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #302 (line in Coconut source)
                            x = _coconut_match_set_name_x  #302 (line in Coconut source)
                        if _coconut_match_set_name_rest is not _coconut_sentinel:  #302 (line in Coconut source)
                            rest = _coconut_match_set_name_rest  #302 (line in Coconut source)
                    if _coconut_case_match_check_3 and (_coconut_match_temp_119):  #302 (line in Coconut source)
                        _coconut_match_temp_117 = True  #302 (line in Coconut source)

                if not _coconut_case_match_check_3:  #302 (line in Coconut source)
                    _coconut_match_temp_120 = False  #302 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #302 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #302 (line in Coconut source)
                    if not _coconut_match_temp_116:  #302 (line in Coconut source)
                        _coconut_match_temp_121 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #302 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_121, _coconut.tuple):  #302 (line in Coconut source)
                            raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #302 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_121) < 1:  #302 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_121),))  #302 (line in Coconut source)
                        _coconut_match_temp_122 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_121[0], _coconut_sentinel)  #302 (line in Coconut source)
                        if (_coconut_match_temp_122 is not _coconut_sentinel) and ((_coconut.isinstance(_coconut_match_temp_122, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_122, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_122) == 2):  #302 (line in Coconut source)
                            _coconut_match_temp_120 = _coconut.isinstance(_coconut_match_temp_122, _coconut.str_like_types)  #302 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_122[0]  #302 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_122[1]  #302 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #302 (line in Coconut source)
                    if _coconut_case_match_check_3:  #302 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #302 (line in Coconut source)
                            x = _coconut_match_set_name_x  #302 (line in Coconut source)
                        if _coconut_match_set_name_rest is not _coconut_sentinel:  #302 (line in Coconut source)
                            rest = _coconut_match_set_name_rest  #302 (line in Coconut source)
                    if _coconut_case_match_check_3 and (_coconut_match_temp_120):  #302 (line in Coconut source)
                        _coconut_match_temp_118 = True  #302 (line in Coconut source)


            if _coconut_case_match_check_3 and (_coconut_match_temp_117 or _coconut_match_temp_118):  #302 (line in Coconut source)
                _coconut_match_temp_110 = True  #302 (line in Coconut source)


    if _coconut_case_match_check_3 and (_coconut_match_temp_109 or _coconut_match_temp_110):  #302 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((x, rest)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #302 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #302 (line in Coconut source)
        return _coconut_tail_call(_alt, _Pure(x), asLogic(rest))  #303 (line in Coconut source)
    return _coconut_tail_call(_Empty)  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reflect)  #296 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def observe(m: T.Any) -> T.Any:  #307 (line in Coconut source)
    """
    observe :: Logic a -> a
    -- the first result (an error if there are none)
    """  #311 (line in Coconut source)
    return _coconut_tail_call(((lambda x: error("No answer.") if x is _end else x)), _split(m)[0])  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observe)  #307 (line in Coconut source)


def observeMany(n: int, m: T.Any) -> T.List[T.Any]:  #315 (line in Coconut source)
    """
    observeMany :: Int -> Logic a -> [a]
    -- the first n results (fewer if there aren't that many)
    """  #319 (line in Coconut source)
    return (list)(_coconut_iter_getitem(results(m), _coconut.slice(None, n)))  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observeMany)  #315 (line in Coconut source)


def observeAll(m: T.Any) -> T.List[T.Any]:  #323 (line in Coconut source)
    """
    observeAll :: Logic a -> [a]
    -- all of the results (so m must have finitely many)
    """  #327 (line in Coconut source)
    return (list)(results(m))  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observeAll)  #323 (line in Coconut source)


__all__ = ["Logic", "asLogic", "choose", "delay", "interleave", "fairBind", "_coconut_op_U3e_U3e_U2d", "msplit", "ifte", "once", "lnot", "reflect", "results", "observe", "observeMany", "observeAll", "guard"]  #331 (line in Coconut source)
