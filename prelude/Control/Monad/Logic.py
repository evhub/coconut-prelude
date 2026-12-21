#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xba946d56

# Compiled with Coconut version 3.3.1-post_dev20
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
_coconut_header_info = ('3.3.1-post_dev20', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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


class _coconut_union_Logic(_coconut.union_base):  #40 (line in Coconut source)
    """
    newtype Logic a
    -- a Monad, MonadPlus, MonadFail (fail is mzero), and Monoid (mappend
    --  is mplus); build one from pure, empty, choose, delay, and the
    --  functions below, and get its results with observe* or results
    --  (or toList)
    """  #47 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    if TYPE_CHECKING:  #40 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Source], _coconut.typing.Type[_Iter], _coconut.typing.Type[_Pure], _coconut.typing.Type[_Empty], _coconut.typing.Type[_Delay], _coconut.typing.Type[_Alt], _coconut.typing.Type[_Interleave], _coconut.typing.Type[_Bind], _coconut.typing.Type[_FairBind]], ...]]'  #40 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Logic]]'  #40 (line in Coconut source)
    else:  #40 (line in Coconut source)
        _coconut_union_variants = ('_Source', '_Iter', '_Pure', '_Empty', '_Delay', '_Alt', '_Interleave', '_Bind', '_FairBind')  #40 (line in Coconut source)

    @staticmethod  #59 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    def __pure__(x: T.Any) -> Logic:  #60 (line in Coconut source)
        return _coconut_tail_call_of(_Pure)(x)  #60 (line in Coconut source)


    @staticmethod  #62 (line in Coconut source)
    @_coconut_tco  #63 (line in Coconut source)
    def __fail__(msg: str) -> Logic:  #63 (line in Coconut source)
        return _coconut_tail_call_of(_Empty)()  #63 (line in Coconut source)


    @staticmethod  #65 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    def __empty__() -> Logic:  #66 (line in Coconut source)
        return _coconut_tail_call_of(_Empty)()  #66 (line in Coconut source)


    @staticmethod  #68 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    def __mempty__() -> Logic:  #69 (line in Coconut source)
        return _coconut_tail_call_of(_Empty)()  #69 (line in Coconut source)


    @_coconut_tco  #71 (line in Coconut source)
    def __fmap__(self: Logic, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Logic:  # pyright: ignore[reportGeneralTypeIssues]  #71 (line in Coconut source)
        return _coconut_tail_call_of(_Bind)(self, _coconut_base_compose(func, (_Pure, 0, False)))  #72 (line in Coconut source)


    @_coconut_tco  #74 (line in Coconut source)
    def __bind__(self: Logic, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Logic:  # pyright: ignore[reportGeneralTypeIssues]  #74 (line in Coconut source)
        return _coconut_tail_call_of(_Bind)(self, func)  #75 (line in Coconut source)


    @_coconut_tco  #77 (line in Coconut source)
    def __alt__(self: Logic, other: T.Any) -> Logic:  # pyright: ignore[reportGeneralTypeIssues]  #77 (line in Coconut source)
        return _coconut_tail_call_of(_Alt)(self, asLogic(other))  #78 (line in Coconut source)


    @_coconut_tco  #80 (line in Coconut source)
    def __mappend__(self: Logic, other: T.Any) -> Logic:  # pyright: ignore[reportGeneralTypeIssues]  #80 (line in Coconut source)
        return _coconut_tail_call_of(self.__alt__)(other)  #80 (line in Coconut source)


    @_coconut_tco  #82 (line in Coconut source)
    def __toList__(self: Logic) -> T.Iterator[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #82 (line in Coconut source)
        return _coconut_tail_call_of(results)(self)  #82 (line in Coconut source)



_coconut_union_Logic.__name__ = _coconut_union_Logic.__qualname__ = _coconut_py_str('Logic')  #40 (line in Coconut source)
class _Source(_coconut_union_Logic, _coconut.typing.NamedTuple("_Source", [("make", '_coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]')]), _coconut.union_variant):  #48 (line in Coconut source)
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

class _Iter(_coconut_union_Logic, _coconut.typing.NamedTuple("_Iter", [("it", 'T.Iterator[T.Any]')]), _coconut.union_variant):  #49 (line in Coconut source)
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

class _Pure(_coconut_union_Logic, _coconut.typing.NamedTuple("_Pure", [("x", 'T.Any')]), _coconut.union_variant):  #50 (line in Coconut source)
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

class _Empty(_coconut_union_Logic, _coconut.collections.namedtuple("_Empty", ()), _coconut.union_variant):  #51 (line in Coconut source)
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

class _Delay(_coconut_union_Logic, _coconut.typing.NamedTuple("_Delay", [("thunk", '_coconut.typing.Callable[[], T.Any]')]), _coconut.union_variant):  #52 (line in Coconut source)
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

class _Alt(_coconut_union_Logic, _coconut.typing.NamedTuple("_Alt", [("left", 'Logic'), ("right", 'Logic')]), _coconut.union_variant):  #53 (line in Coconut source)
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

class _Interleave(_coconut_union_Logic, _coconut.typing.NamedTuple("_Interleave", [("left", 'Logic'), ("right", 'Logic')]), _coconut.union_variant):  #54 (line in Coconut source)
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

class _Bind(_coconut_union_Logic, _coconut.typing.NamedTuple("_Bind", [("m", 'Logic'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #55 (line in Coconut source)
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

class _FairBind(_coconut_union_Logic, _coconut.typing.NamedTuple("_FairBind", [("m", 'Logic'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #56 (line in Coconut source)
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
    _coconut_union_Logic.__union_variants__ = (_Source, _Iter, _Pure, _Empty, _Delay, _Alt, _Interleave, _Bind, _FairBind)  #40 (line in Coconut source)
    _coconut_union_Logic.__union__ = _coconut_union_Logic  #40 (line in Coconut source)
    Logic = _coconut_union_Logic  #40 (line in Coconut source)

_mzero: Logic = _Empty()  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def choose(xs: _coconut.typing.Iterable[T.Any]) -> Logic:  #88 (line in Coconut source)
    """
    choose :: [a] -> Logic a
    -- the elements of xs as results (each run iterates over xs afresh; a
    --  one-shot iterator like count() is cached with reiterable, so that
    --  every run and branch sees all of it)
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(_Source)(const(reiterable(xs) if iter(xs) is xs else xs))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choose)  #88 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def asLogic(m: T.Any) -> Logic:  #98 (line in Coconut source)
    """
    asLogic :: Logic a -> Logic a
    -- resolves placeholders like pure(x) and empty to Logic
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(m, _mzero)  #103 (line in Coconut source)


# The interpreter: _pull(node, stack) finds node's next result, returning
# (result, the computation of the remaining results), or (_end, _Empty())
# if there are none. It descends into the first subcomputation, pushing a
# frame that says what to do with the subcomputation's answer, then (in
# _answer) pops the frames off again. Both are tail recursive, so Coconut's
# TCO runs them as a loop, and the stack is a linked list of tuples.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asLogic)  #98 (line in Coconut source)


class _coconut_union__Frame(_coconut.union_base):  #114 (line in Coconut source)
    __slots__ = ()  #114 (line in Coconut source)
    if TYPE_CHECKING:  #114 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_AltK], _coconut.typing.Type[_InterleaveK], _coconut.typing.Type[_BindK], _coconut.typing.Type[_FairBindK]], ...]]'  #114 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Frame]]'  #114 (line in Coconut source)
    else:  #114 (line in Coconut source)
        _coconut_union_variants = ('_AltK', '_InterleaveK', '_BindK', '_FairBindK')  #114 (line in Coconut source)
_coconut_union__Frame.__name__ = _coconut_union__Frame.__qualname__ = _coconut_py_str('_Frame')  #114 (line in Coconut source)
class _AltK(_coconut_union__Frame, _coconut.typing.NamedTuple("_AltK", [("right", 'Logic')]), _coconut.union_variant):  #115 (line in Coconut source)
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

class _InterleaveK(_coconut_union__Frame, _coconut.typing.NamedTuple("_InterleaveK", [("right", 'Logic')]), _coconut.union_variant):  #116 (line in Coconut source)
    __slots__ = ()  #116 (line in Coconut source)
    _coconut_is_data = True  #116 (line in Coconut source)
    __match_args__ = ('right',)  #116 (line in Coconut source)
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
        if _coconut.namedtuple_fields_use_overrides: (right,) = _coconut.data_field_getters(1)  #116 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #116 (line in Coconut source)

class _BindK(_coconut_union__Frame, _coconut.typing.NamedTuple("_BindK", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #117 (line in Coconut source)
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

class _FairBindK(_coconut_union__Frame, _coconut.typing.NamedTuple("_FairBindK", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #118 (line in Coconut source)
    __slots__ = ()  #118 (line in Coconut source)
    _coconut_is_data = True  #118 (line in Coconut source)
    __match_args__ = ('func',)  #118 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #118 (line in Coconut source)
    def __eq__(self, other):  #118 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #118 (line in Coconut source)
    def __hash__(self):  #118 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #118 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #118 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #118 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #118 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #118 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #118 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #118 (line in Coconut source)



if TYPE_CHECKING:  #114 (line in Coconut source)
    _Frame = _AltK | _InterleaveK | _BindK | _FairBindK  #114 (line in Coconut source)
else:  #114 (line in Coconut source)
    _coconut_union__Frame.__union_variants__ = (_AltK, _InterleaveK, _BindK, _FairBindK)  #114 (line in Coconut source)
    _coconut_union__Frame.__union__ = _coconut_union__Frame  #114 (line in Coconut source)
    _Frame = _coconut_union__Frame  #114 (line in Coconut source)

if TYPE_CHECKING:  #121 (line in Coconut source)
    _Stack: _coconut.typing.TypeAlias = 'T.Tuple[T.Any, ...]'  #121 (line in Coconut source)
else:  #121 (line in Coconut source)
    _Stack = _coconut_type_alias('_Stack', 'T.Tuple[T.Any, ...]', _coconut.globals())  #121 (line in Coconut source)



@_coconut_tco  #124 (line in Coconut source)
def _pull(node: Logic, stack: _Stack) -> (_coconut.typing.Tuple[T.Any, Logic]):  #124 (line in Coconut source)
    while True:  #124 (line in Coconut source)
        _coconut_case_match_to_0 = node  #125 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #126 (line in Coconut source)
        if TYPE_CHECKING:  #126 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #126 (line in Coconut source)
            make = _coconut_sentinel  #126 (line in Coconut source)
        _coconut_match_temp_0 = _Source  #126 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_0)):  #126 (line in Coconut source)
            _coconut_match_temp_1 = _coconut.getattr(_coconut_match_temp_0, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_0)  #126 (line in Coconut source)
            _coconut_case_match_check_0 = True  #126 (line in Coconut source)
        if _coconut_case_match_check_0:  #126 (line in Coconut source)
            _coconut_case_match_check_0 = False  #126 (line in Coconut source)
            if not _coconut_case_match_check_0:  #126 (line in Coconut source)
                _coconut_match_set_name_make = _coconut_sentinel  #126 (line in Coconut source)
                if _coconut_match_temp_1:  #126 (line in Coconut source)
                    if TYPE_CHECKING:  #126 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_0, _Source)  #126 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_case_match_to_0  #126 (line in Coconut source)
                    else:  #126 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #126 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_2) >= 1:  #126 (line in Coconut source)
                        _coconut_match_set_name_make = _coconut_match_temp_2[0]  #126 (line in Coconut source)
                        _coconut_match_temp_3 = (_coconut.len(_coconut_match_temp_2) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_2) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_2[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_2) == 1  #126 (line in Coconut source)
                        if _coconut_match_temp_3:  #126 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #126 (line in Coconut source)
                if _coconut_case_match_check_0:  #126 (line in Coconut source)
                    if _coconut_match_set_name_make is not _coconut_sentinel:  #126 (line in Coconut source)
                        make = _coconut_match_set_name_make  #126 (line in Coconut source)

            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #126 (line in Coconut source)
                if not _coconut_match_temp_1:  #126 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_self_match(_Source, _coconut_case_match_to_0)  #126 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #126 (line in Coconut source)
                if _coconut_case_match_check_0:  #126 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #126 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #126 (line in Coconut source)
                        _coconut_match_set_name_make = _coconut_sentinel  #126 (line in Coconut source)
                        if _coconut_match_temp_4:  #126 (line in Coconut source)
                            _coconut_match_set_name_make = _coconut_case_match_to_0  #126 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #126 (line in Coconut source)
                        if _coconut_case_match_check_0:  #126 (line in Coconut source)
                            if _coconut_match_set_name_make is not _coconut_sentinel:  #126 (line in Coconut source)
                                make = _coconut_match_set_name_make  #126 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #126 (line in Coconut source)
                        _coconut_match_set_name_make = _coconut_sentinel  #126 (line in Coconut source)
                        if not _coconut_match_temp_4:  #126 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut.getattr(_Source, '__match_args__', ())  # type: _coconut.typing.Any  #126 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_5) is not _coconut.tuple:  #126 (line in Coconut source)
                                raise _coconut.TypeError("_Source.__match_args__ must be a tuple")  #126 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_5) < 1:  #126 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Source' only supports %s)" % (_coconut.len(_coconut_match_temp_5),))  #126 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_5[0], _coconut_sentinel)  #126 (line in Coconut source)
                            if _coconut_match_temp_6 is not _coconut_sentinel:  #126 (line in Coconut source)
                                _coconut_match_set_name_make = _coconut_match_temp_6  #126 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #126 (line in Coconut source)
                        if _coconut_case_match_check_0:  #126 (line in Coconut source)
                            if _coconut_match_set_name_make is not _coconut_sentinel:  #126 (line in Coconut source)
                                make = _coconut_match_set_name_make  #126 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #126 (line in Coconut source)
            try:  #127 (line in Coconut source)
                _coconut_tre_check_0 = _pull is _coconut_recursive_func_0  #127 (line in Coconut source)
            except _coconut.NameError:  #127 (line in Coconut source)
                _coconut_tre_check_0 = False  #127 (line in Coconut source)
            if _coconut_tre_check_0:  #127 (line in Coconut source)
                (node, stack,) = (_Iter(iter(make())), stack,)  #127 (line in Coconut source)
                continue  #127 (line in Coconut source)
            else:  #127 (line in Coconut source)
                return _coconut_tail_call_of(_pull)(_Iter(iter(make())), stack)  #127 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #128 (line in Coconut source)
            if TYPE_CHECKING:  #128 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #128 (line in Coconut source)
                it = _coconut_sentinel  #128 (line in Coconut source)
            _coconut_match_temp_7 = _Iter  #128 (line in Coconut source)
            if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_7)):  #128 (line in Coconut source)
                _coconut_match_temp_8 = _coconut.getattr(_coconut_match_temp_7, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_7)  #128 (line in Coconut source)
                _coconut_case_match_check_0 = True  #128 (line in Coconut source)
            if _coconut_case_match_check_0:  #128 (line in Coconut source)
                _coconut_case_match_check_0 = False  #128 (line in Coconut source)
                if not _coconut_case_match_check_0:  #128 (line in Coconut source)
                    _coconut_match_set_name_it = _coconut_sentinel  #128 (line in Coconut source)
                    if _coconut_match_temp_8:  #128 (line in Coconut source)
                        if TYPE_CHECKING:  #128 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_case_match_to_0, _Iter)  #128 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_case_match_to_0  #128 (line in Coconut source)
                        else:  #128 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #128 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_9) >= 1:  #128 (line in Coconut source)
                            _coconut_match_set_name_it = _coconut_match_temp_9[0]  #128 (line in Coconut source)
                            _coconut_match_temp_10 = (_coconut.len(_coconut_match_temp_9) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_9) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_9[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_9) == 1  #128 (line in Coconut source)
                            if _coconut_match_temp_10:  #128 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #128 (line in Coconut source)
                    if _coconut_case_match_check_0:  #128 (line in Coconut source)
                        if _coconut_match_set_name_it is not _coconut_sentinel:  #128 (line in Coconut source)
                            it = _coconut_match_set_name_it  #128 (line in Coconut source)

                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #128 (line in Coconut source)
                    if not _coconut_match_temp_8:  #128 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_self_match(_Iter, _coconut_case_match_to_0)  #128 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #128 (line in Coconut source)
                    if _coconut_case_match_check_0:  #128 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #128 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #128 (line in Coconut source)
                            _coconut_match_set_name_it = _coconut_sentinel  #128 (line in Coconut source)
                            if _coconut_match_temp_11:  #128 (line in Coconut source)
                                _coconut_match_set_name_it = _coconut_case_match_to_0  #128 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #128 (line in Coconut source)
                            if _coconut_case_match_check_0:  #128 (line in Coconut source)
                                if _coconut_match_set_name_it is not _coconut_sentinel:  #128 (line in Coconut source)
                                    it = _coconut_match_set_name_it  #128 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #128 (line in Coconut source)
                            _coconut_match_set_name_it = _coconut_sentinel  #128 (line in Coconut source)
                            if not _coconut_match_temp_11:  #128 (line in Coconut source)
                                _coconut_match_temp_12 = _coconut.getattr(_Iter, '__match_args__', ())  # type: _coconut.typing.Any  #128 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_12) is not _coconut.tuple:  #128 (line in Coconut source)
                                    raise _coconut.TypeError("_Iter.__match_args__ must be a tuple")  #128 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_12) < 1:  #128 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Iter' only supports %s)" % (_coconut.len(_coconut_match_temp_12),))  #128 (line in Coconut source)
                                _coconut_match_temp_13 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_12[0], _coconut_sentinel)  #128 (line in Coconut source)
                                if _coconut_match_temp_13 is not _coconut_sentinel:  #128 (line in Coconut source)
                                    _coconut_match_set_name_it = _coconut_match_temp_13  #128 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #128 (line in Coconut source)
                            if _coconut_case_match_check_0:  #128 (line in Coconut source)
                                if _coconut_match_set_name_it is not _coconut_sentinel:  #128 (line in Coconut source)
                                    it = _coconut_match_set_name_it  #128 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #128 (line in Coconut source)
                y = next(it, _end)  #129 (line in Coconut source)
                return _coconut_tail_call_of(_answer)(y, _Empty() if y is _end else node, stack)  #130 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #131 (line in Coconut source)
            if TYPE_CHECKING:  #131 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #131 (line in Coconut source)
                x = _coconut_sentinel  #131 (line in Coconut source)
            _coconut_match_temp_14 = _Pure  #131 (line in Coconut source)
            if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_14)):  #131 (line in Coconut source)
                _coconut_match_temp_15 = _coconut.getattr(_coconut_match_temp_14, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_14)  #131 (line in Coconut source)
                _coconut_case_match_check_0 = True  #131 (line in Coconut source)
            if _coconut_case_match_check_0:  #131 (line in Coconut source)
                _coconut_case_match_check_0 = False  #131 (line in Coconut source)
                if not _coconut_case_match_check_0:  #131 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #131 (line in Coconut source)
                    if _coconut_match_temp_15:  #131 (line in Coconut source)
                        if TYPE_CHECKING:  #131 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_case_match_to_0, _Pure)  #131 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_case_match_to_0  #131 (line in Coconut source)
                        else:  #131 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #131 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_16) >= 1:  #131 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_16[0]  #131 (line in Coconut source)
                            _coconut_match_temp_17 = (_coconut.len(_coconut_match_temp_16) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_16) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_16[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_16) == 1  #131 (line in Coconut source)
                            if _coconut_match_temp_17:  #131 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #131 (line in Coconut source)
                    if _coconut_case_match_check_0:  #131 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #131 (line in Coconut source)
                            x = _coconut_match_set_name_x  #131 (line in Coconut source)

                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #131 (line in Coconut source)
                    if not _coconut_match_temp_15:  #131 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_self_match(_Pure, _coconut_case_match_to_0)  #131 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #131 (line in Coconut source)
                    if _coconut_case_match_check_0:  #131 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #131 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #131 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #131 (line in Coconut source)
                            if _coconut_match_temp_18:  #131 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_case_match_to_0  #131 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #131 (line in Coconut source)
                            if _coconut_case_match_check_0:  #131 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #131 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #131 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #131 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #131 (line in Coconut source)
                            if not _coconut_match_temp_18:  #131 (line in Coconut source)
                                _coconut_match_temp_19 = _coconut.getattr(_Pure, '__match_args__', ())  # type: _coconut.typing.Any  #131 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_19) is not _coconut.tuple:  #131 (line in Coconut source)
                                    raise _coconut.TypeError("_Pure.__match_args__ must be a tuple")  #131 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_19) < 1:  #131 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Pure' only supports %s)" % (_coconut.len(_coconut_match_temp_19),))  #131 (line in Coconut source)
                                _coconut_match_temp_20 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_19[0], _coconut_sentinel)  #131 (line in Coconut source)
                                if _coconut_match_temp_20 is not _coconut_sentinel:  #131 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_20  #131 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #131 (line in Coconut source)
                            if _coconut_case_match_check_0:  #131 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #131 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #131 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #131 (line in Coconut source)
                return _coconut_tail_call_of(_answer)(x, _Empty(), stack)  #132 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #133 (line in Coconut source)
            if TYPE_CHECKING:  #133 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #133 (line in Coconut source)
            _coconut_match_temp_21 = _Empty  #133 (line in Coconut source)
            if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_21)):  #133 (line in Coconut source)
                _coconut_match_temp_22 = _coconut.getattr(_coconut_match_temp_21, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_21)  #133 (line in Coconut source)
                _coconut_case_match_check_0 = True  #133 (line in Coconut source)
            if _coconut_case_match_check_0:  #133 (line in Coconut source)
                _coconut_case_match_check_0 = False  #133 (line in Coconut source)
                if not _coconut_case_match_check_0:  #133 (line in Coconut source)
                    if _coconut_match_temp_22:  #133 (line in Coconut source)
                        if TYPE_CHECKING:  #133 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_case_match_to_0, _Empty)  #133 (line in Coconut source)
                        _coconut_match_temp_23 = (_coconut_tuple_len(_coconut_case_match_to_0) <= 0 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_case_match_to_0) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_case_match_to_0, i) == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut_tuple_len(_coconut_case_match_to_0) == 0  #133 (line in Coconut source)
                        if _coconut_match_temp_23:  #133 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #133 (line in Coconut source)

                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #133 (line in Coconut source)
                    if not _coconut_match_temp_22:  #133 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_self_match(_Empty, _coconut_case_match_to_0)  #133 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #133 (line in Coconut source)
                    if _coconut_case_match_check_0:  #133 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #133 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #133 (line in Coconut source)
                            if _coconut_match_temp_24:  #133 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #133 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #133 (line in Coconut source)
                            if not _coconut_match_temp_24:  #133 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #133 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #133 (line in Coconut source)
                return _coconut_tail_call_of(_answer)(_end, node, stack)  #134 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #135 (line in Coconut source)
            if TYPE_CHECKING:  #135 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #135 (line in Coconut source)
                thunk = _coconut_sentinel  #135 (line in Coconut source)
            _coconut_match_temp_25 = _Delay  #135 (line in Coconut source)
            if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_25)):  #135 (line in Coconut source)
                _coconut_match_temp_26 = _coconut.getattr(_coconut_match_temp_25, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_25)  #135 (line in Coconut source)
                _coconut_case_match_check_0 = True  #135 (line in Coconut source)
            if _coconut_case_match_check_0:  #135 (line in Coconut source)
                _coconut_case_match_check_0 = False  #135 (line in Coconut source)
                if not _coconut_case_match_check_0:  #135 (line in Coconut source)
                    _coconut_match_set_name_thunk = _coconut_sentinel  #135 (line in Coconut source)
                    if _coconut_match_temp_26:  #135 (line in Coconut source)
                        if TYPE_CHECKING:  #135 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_case_match_to_0, _Delay)  #135 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut_case_match_to_0  #135 (line in Coconut source)
                        else:  #135 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #135 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_27) >= 1:  #135 (line in Coconut source)
                            _coconut_match_set_name_thunk = _coconut_match_temp_27[0]  #135 (line in Coconut source)
                            _coconut_match_temp_28 = (_coconut.len(_coconut_match_temp_27) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_27) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_27[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_27) == 1  #135 (line in Coconut source)
                            if _coconut_match_temp_28:  #135 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #135 (line in Coconut source)
                    if _coconut_case_match_check_0:  #135 (line in Coconut source)
                        if _coconut_match_set_name_thunk is not _coconut_sentinel:  #135 (line in Coconut source)
                            thunk = _coconut_match_set_name_thunk  #135 (line in Coconut source)

                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #135 (line in Coconut source)
                    if not _coconut_match_temp_26:  #135 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_self_match(_Delay, _coconut_case_match_to_0)  #135 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #135 (line in Coconut source)
                    if _coconut_case_match_check_0:  #135 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #135 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #135 (line in Coconut source)
                            _coconut_match_set_name_thunk = _coconut_sentinel  #135 (line in Coconut source)
                            if _coconut_match_temp_29:  #135 (line in Coconut source)
                                _coconut_match_set_name_thunk = _coconut_case_match_to_0  #135 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #135 (line in Coconut source)
                            if _coconut_case_match_check_0:  #135 (line in Coconut source)
                                if _coconut_match_set_name_thunk is not _coconut_sentinel:  #135 (line in Coconut source)
                                    thunk = _coconut_match_set_name_thunk  #135 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #135 (line in Coconut source)
                            _coconut_match_set_name_thunk = _coconut_sentinel  #135 (line in Coconut source)
                            if not _coconut_match_temp_29:  #135 (line in Coconut source)
                                _coconut_match_temp_30 = _coconut.getattr(_Delay, '__match_args__', ())  # type: _coconut.typing.Any  #135 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_30) is not _coconut.tuple:  #135 (line in Coconut source)
                                    raise _coconut.TypeError("_Delay.__match_args__ must be a tuple")  #135 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_30) < 1:  #135 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Delay' only supports %s)" % (_coconut.len(_coconut_match_temp_30),))  #135 (line in Coconut source)
                                _coconut_match_temp_31 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_30[0], _coconut_sentinel)  #135 (line in Coconut source)
                                if _coconut_match_temp_31 is not _coconut_sentinel:  #135 (line in Coconut source)
                                    _coconut_match_set_name_thunk = _coconut_match_temp_31  #135 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #135 (line in Coconut source)
                            if _coconut_case_match_check_0:  #135 (line in Coconut source)
                                if _coconut_match_set_name_thunk is not _coconut_sentinel:  #135 (line in Coconut source)
                                    thunk = _coconut_match_set_name_thunk  #135 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #135 (line in Coconut source)
                try:  #136 (line in Coconut source)
                    _coconut_tre_check_0 = _pull is _coconut_recursive_func_0  #136 (line in Coconut source)
                except _coconut.NameError:  #136 (line in Coconut source)
                    _coconut_tre_check_0 = False  #136 (line in Coconut source)
                if _coconut_tre_check_0:  #136 (line in Coconut source)
                    (node, stack,) = (asLogic(thunk()), stack,)  #136 (line in Coconut source)
                    continue  #136 (line in Coconut source)
                else:  #136 (line in Coconut source)
                    return _coconut_tail_call_of(_pull)(asLogic(thunk()), stack)  #136 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #137 (line in Coconut source)
            if TYPE_CHECKING:  #137 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #137 (line in Coconut source)
                left = _coconut_sentinel  #137 (line in Coconut source)
                right = _coconut_sentinel  #137 (line in Coconut source)
            _coconut_match_temp_32 = _Alt  #137 (line in Coconut source)
            if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_32)):  #137 (line in Coconut source)
                _coconut_match_temp_33 = _coconut.getattr(_coconut_match_temp_32, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_32)  #137 (line in Coconut source)
                _coconut_case_match_check_0 = True  #137 (line in Coconut source)
            if _coconut_case_match_check_0:  #137 (line in Coconut source)
                _coconut_case_match_check_0 = False  #137 (line in Coconut source)
                if not _coconut_case_match_check_0:  #137 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_sentinel  #137 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_sentinel  #137 (line in Coconut source)
                    if _coconut_match_temp_33:  #137 (line in Coconut source)
                        if TYPE_CHECKING:  #137 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_case_match_to_0, _Alt)  #137 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut_case_match_to_0  #137 (line in Coconut source)
                        else:  #137 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #137 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_34) >= 2:  #137 (line in Coconut source)
                            _coconut_match_set_name_left = _coconut_match_temp_34[0]  #137 (line in Coconut source)
                            _coconut_match_set_name_right = _coconut_match_temp_34[1]  #137 (line in Coconut source)
                            _coconut_match_temp_35 = (_coconut.len(_coconut_match_temp_34) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_34) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_34[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_34) == 2  #137 (line in Coconut source)
                            if _coconut_match_temp_35:  #137 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #137 (line in Coconut source)
                    if _coconut_case_match_check_0:  #137 (line in Coconut source)
                        if _coconut_match_set_name_left is not _coconut_sentinel:  #137 (line in Coconut source)
                            left = _coconut_match_set_name_left  #137 (line in Coconut source)
                        if _coconut_match_set_name_right is not _coconut_sentinel:  #137 (line in Coconut source)
                            right = _coconut_match_set_name_right  #137 (line in Coconut source)

                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #137 (line in Coconut source)
                    if not _coconut_match_temp_33:  #137 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_self_match(_Alt, _coconut_case_match_to_0)  #137 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #137 (line in Coconut source)
                    if _coconut_case_match_check_0:  #137 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #137 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #137 (line in Coconut source)
                            if _coconut_match_temp_36:  #137 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Alt' only supports 1)")  #137 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #137 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #137 (line in Coconut source)
                            _coconut_match_set_name_left = _coconut_sentinel  #137 (line in Coconut source)
                            _coconut_match_set_name_right = _coconut_sentinel  #137 (line in Coconut source)
                            if not _coconut_match_temp_36:  #137 (line in Coconut source)
                                _coconut_match_temp_37 = _coconut.getattr(_Alt, '__match_args__', ())  # type: _coconut.typing.Any  #137 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_37) is not _coconut.tuple:  #137 (line in Coconut source)
                                    raise _coconut.TypeError("_Alt.__match_args__ must be a tuple")  #137 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_37) < 2:  #137 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Alt' only supports %s)" % (_coconut.len(_coconut_match_temp_37),))  #137 (line in Coconut source)
                                _coconut_match_temp_38 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_37[0], _coconut_sentinel)  #137 (line in Coconut source)
                                _coconut_match_temp_39 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_37[1], _coconut_sentinel)  #137 (line in Coconut source)
                                if (_coconut_match_temp_38 is not _coconut_sentinel) and (_coconut_match_temp_39 is not _coconut_sentinel):  #137 (line in Coconut source)
                                    _coconut_match_set_name_left = _coconut_match_temp_38  #137 (line in Coconut source)
                                    _coconut_match_set_name_right = _coconut_match_temp_39  #137 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #137 (line in Coconut source)
                            if _coconut_case_match_check_0:  #137 (line in Coconut source)
                                if _coconut_match_set_name_left is not _coconut_sentinel:  #137 (line in Coconut source)
                                    left = _coconut_match_set_name_left  #137 (line in Coconut source)
                                if _coconut_match_set_name_right is not _coconut_sentinel:  #137 (line in Coconut source)
                                    right = _coconut_match_set_name_right  #137 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #137 (line in Coconut source)
                try:  #138 (line in Coconut source)
                    _coconut_tre_check_0 = _pull is _coconut_recursive_func_0  #138 (line in Coconut source)
                except _coconut.NameError:  #138 (line in Coconut source)
                    _coconut_tre_check_0 = False  #138 (line in Coconut source)
                if _coconut_tre_check_0:  #138 (line in Coconut source)
                    (node, stack,) = (left, (_AltK(right), stack),)  #138 (line in Coconut source)
                    continue  #138 (line in Coconut source)
                else:  #138 (line in Coconut source)
                    return _coconut_tail_call_of(_pull)(left, (_AltK(right), stack))  #138 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #139 (line in Coconut source)
            if TYPE_CHECKING:  #139 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #139 (line in Coconut source)
                first = _coconut_sentinel  #139 (line in Coconut source)
                second = _coconut_sentinel  #139 (line in Coconut source)
            _coconut_match_temp_40 = _Interleave  #139 (line in Coconut source)
            if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_40)):  #139 (line in Coconut source)
                _coconut_match_temp_41 = _coconut.getattr(_coconut_match_temp_40, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_40)  #139 (line in Coconut source)
                _coconut_case_match_check_0 = True  #139 (line in Coconut source)
            if _coconut_case_match_check_0:  #139 (line in Coconut source)
                _coconut_case_match_check_0 = False  #139 (line in Coconut source)
                if not _coconut_case_match_check_0:  #139 (line in Coconut source)
                    _coconut_match_set_name_first = _coconut_sentinel  #139 (line in Coconut source)
                    _coconut_match_set_name_second = _coconut_sentinel  #139 (line in Coconut source)
                    if _coconut_match_temp_41:  #139 (line in Coconut source)
                        if TYPE_CHECKING:  #139 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_case_match_to_0, _Interleave)  #139 (line in Coconut source)
                            _coconut_match_temp_42 = _coconut_case_match_to_0  #139 (line in Coconut source)
                        else:  #139 (line in Coconut source)
                            _coconut_match_temp_42 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #139 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_42) >= 2:  #139 (line in Coconut source)
                            _coconut_match_set_name_first = _coconut_match_temp_42[0]  #139 (line in Coconut source)
                            _coconut_match_set_name_second = _coconut_match_temp_42[1]  #139 (line in Coconut source)
                            _coconut_match_temp_43 = (_coconut.len(_coconut_match_temp_42) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_42) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_42[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_42) == 2  #139 (line in Coconut source)
                            if _coconut_match_temp_43:  #139 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #139 (line in Coconut source)
                    if _coconut_case_match_check_0:  #139 (line in Coconut source)
                        if _coconut_match_set_name_first is not _coconut_sentinel:  #139 (line in Coconut source)
                            first = _coconut_match_set_name_first  #139 (line in Coconut source)
                        if _coconut_match_set_name_second is not _coconut_sentinel:  #139 (line in Coconut source)
                            second = _coconut_match_set_name_second  #139 (line in Coconut source)

                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #139 (line in Coconut source)
                    if not _coconut_match_temp_41:  #139 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_self_match(_Interleave, _coconut_case_match_to_0)  #139 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #139 (line in Coconut source)
                    if _coconut_case_match_check_0:  #139 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #139 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #139 (line in Coconut source)
                            if _coconut_match_temp_44:  #139 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Interleave' only supports 1)")  #139 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #139 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #139 (line in Coconut source)
                            _coconut_match_set_name_first = _coconut_sentinel  #139 (line in Coconut source)
                            _coconut_match_set_name_second = _coconut_sentinel  #139 (line in Coconut source)
                            if not _coconut_match_temp_44:  #139 (line in Coconut source)
                                _coconut_match_temp_45 = _coconut.getattr(_Interleave, '__match_args__', ())  # type: _coconut.typing.Any  #139 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_45) is not _coconut.tuple:  #139 (line in Coconut source)
                                    raise _coconut.TypeError("_Interleave.__match_args__ must be a tuple")  #139 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_45) < 2:  #139 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Interleave' only supports %s)" % (_coconut.len(_coconut_match_temp_45),))  #139 (line in Coconut source)
                                _coconut_match_temp_46 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_45[0], _coconut_sentinel)  #139 (line in Coconut source)
                                _coconut_match_temp_47 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_45[1], _coconut_sentinel)  #139 (line in Coconut source)
                                if (_coconut_match_temp_46 is not _coconut_sentinel) and (_coconut_match_temp_47 is not _coconut_sentinel):  #139 (line in Coconut source)
                                    _coconut_match_set_name_first = _coconut_match_temp_46  #139 (line in Coconut source)
                                    _coconut_match_set_name_second = _coconut_match_temp_47  #139 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #139 (line in Coconut source)
                            if _coconut_case_match_check_0:  #139 (line in Coconut source)
                                if _coconut_match_set_name_first is not _coconut_sentinel:  #139 (line in Coconut source)
                                    first = _coconut_match_set_name_first  #139 (line in Coconut source)
                                if _coconut_match_set_name_second is not _coconut_sentinel:  #139 (line in Coconut source)
                                    second = _coconut_match_set_name_second  #139 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #139 (line in Coconut source)
                try:  #140 (line in Coconut source)
                    _coconut_tre_check_0 = _pull is _coconut_recursive_func_0  #140 (line in Coconut source)
                except _coconut.NameError:  #140 (line in Coconut source)
                    _coconut_tre_check_0 = False  #140 (line in Coconut source)
                if _coconut_tre_check_0:  #140 (line in Coconut source)
                    (node, stack,) = (first, (_InterleaveK(second), stack),)  #140 (line in Coconut source)
                    continue  #140 (line in Coconut source)
                else:  #140 (line in Coconut source)
                    return _coconut_tail_call_of(_pull)(first, (_InterleaveK(second), stack))  #140 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #141 (line in Coconut source)
            if TYPE_CHECKING:  #141 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #141 (line in Coconut source)
                m = _coconut_sentinel  #141 (line in Coconut source)
                func = _coconut_sentinel  #141 (line in Coconut source)
            _coconut_match_temp_48 = _Bind  #141 (line in Coconut source)
            if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_48)):  #141 (line in Coconut source)
                _coconut_match_temp_49 = _coconut.getattr(_coconut_match_temp_48, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_48)  #141 (line in Coconut source)
                _coconut_case_match_check_0 = True  #141 (line in Coconut source)
            if _coconut_case_match_check_0:  #141 (line in Coconut source)
                _coconut_case_match_check_0 = False  #141 (line in Coconut source)
                if not _coconut_case_match_check_0:  #141 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #141 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #141 (line in Coconut source)
                    if _coconut_match_temp_49:  #141 (line in Coconut source)
                        if TYPE_CHECKING:  #141 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_case_match_to_0, _Bind)  #141 (line in Coconut source)
                            _coconut_match_temp_50 = _coconut_case_match_to_0  #141 (line in Coconut source)
                        else:  #141 (line in Coconut source)
                            _coconut_match_temp_50 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #141 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_50) >= 2:  #141 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_50[0]  #141 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_50[1]  #141 (line in Coconut source)
                            _coconut_match_temp_51 = (_coconut.len(_coconut_match_temp_50) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_50) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_50[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_50) == 2  #141 (line in Coconut source)
                            if _coconut_match_temp_51:  #141 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #141 (line in Coconut source)
                    if _coconut_case_match_check_0:  #141 (line in Coconut source)
                        if _coconut_match_set_name_m is not _coconut_sentinel:  #141 (line in Coconut source)
                            m = _coconut_match_set_name_m  #141 (line in Coconut source)
                        if _coconut_match_set_name_func is not _coconut_sentinel:  #141 (line in Coconut source)
                            func = _coconut_match_set_name_func  #141 (line in Coconut source)

                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #141 (line in Coconut source)
                    if not _coconut_match_temp_49:  #141 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_self_match(_Bind, _coconut_case_match_to_0)  #141 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #141 (line in Coconut source)
                    if _coconut_case_match_check_0:  #141 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #141 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #141 (line in Coconut source)
                            if _coconut_match_temp_52:  #141 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Bind' only supports 1)")  #141 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #141 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #141 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_sentinel  #141 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_sentinel  #141 (line in Coconut source)
                            if not _coconut_match_temp_52:  #141 (line in Coconut source)
                                _coconut_match_temp_53 = _coconut.getattr(_Bind, '__match_args__', ())  # type: _coconut.typing.Any  #141 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_53) is not _coconut.tuple:  #141 (line in Coconut source)
                                    raise _coconut.TypeError("_Bind.__match_args__ must be a tuple")  #141 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_53) < 2:  #141 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Bind' only supports %s)" % (_coconut.len(_coconut_match_temp_53),))  #141 (line in Coconut source)
                                _coconut_match_temp_54 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_53[0], _coconut_sentinel)  #141 (line in Coconut source)
                                _coconut_match_temp_55 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_53[1], _coconut_sentinel)  #141 (line in Coconut source)
                                if (_coconut_match_temp_54 is not _coconut_sentinel) and (_coconut_match_temp_55 is not _coconut_sentinel):  #141 (line in Coconut source)
                                    _coconut_match_set_name_m = _coconut_match_temp_54  #141 (line in Coconut source)
                                    _coconut_match_set_name_func = _coconut_match_temp_55  #141 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #141 (line in Coconut source)
                            if _coconut_case_match_check_0:  #141 (line in Coconut source)
                                if _coconut_match_set_name_m is not _coconut_sentinel:  #141 (line in Coconut source)
                                    m = _coconut_match_set_name_m  #141 (line in Coconut source)
                                if _coconut_match_set_name_func is not _coconut_sentinel:  #141 (line in Coconut source)
                                    func = _coconut_match_set_name_func  #141 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #141 (line in Coconut source)
                try:  #142 (line in Coconut source)
                    _coconut_tre_check_0 = _pull is _coconut_recursive_func_0  #142 (line in Coconut source)
                except _coconut.NameError:  #142 (line in Coconut source)
                    _coconut_tre_check_0 = False  #142 (line in Coconut source)
                if _coconut_tre_check_0:  #142 (line in Coconut source)
                    (node, stack,) = (m, (_BindK(func), stack),)  #142 (line in Coconut source)
                    continue  #142 (line in Coconut source)
                else:  #142 (line in Coconut source)
                    return _coconut_tail_call_of(_pull)(m, (_BindK(func), stack))  #142 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #143 (line in Coconut source)
            if TYPE_CHECKING:  #143 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #143 (line in Coconut source)
                fair_m = _coconut_sentinel  #143 (line in Coconut source)
                fair_func = _coconut_sentinel  #143 (line in Coconut source)
            _coconut_match_temp_56 = _FairBind  #143 (line in Coconut source)
            if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_56)):  #143 (line in Coconut source)
                _coconut_match_temp_57 = _coconut.getattr(_coconut_match_temp_56, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_56, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_56)  #143 (line in Coconut source)
                _coconut_case_match_check_0 = True  #143 (line in Coconut source)
            if _coconut_case_match_check_0:  #143 (line in Coconut source)
                _coconut_case_match_check_0 = False  #143 (line in Coconut source)
                if not _coconut_case_match_check_0:  #143 (line in Coconut source)
                    _coconut_match_set_name_fair_m = _coconut_sentinel  #143 (line in Coconut source)
                    _coconut_match_set_name_fair_func = _coconut_sentinel  #143 (line in Coconut source)
                    if _coconut_match_temp_57:  #143 (line in Coconut source)
                        if TYPE_CHECKING:  #143 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_case_match_to_0, _FairBind)  #143 (line in Coconut source)
                            _coconut_match_temp_58 = _coconut_case_match_to_0  #143 (line in Coconut source)
                        else:  #143 (line in Coconut source)
                            _coconut_match_temp_58 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #143 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_58) >= 2:  #143 (line in Coconut source)
                            _coconut_match_set_name_fair_m = _coconut_match_temp_58[0]  #143 (line in Coconut source)
                            _coconut_match_set_name_fair_func = _coconut_match_temp_58[1]  #143 (line in Coconut source)
                            _coconut_match_temp_59 = (_coconut.len(_coconut_match_temp_58) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_58) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_58[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_58) == 2  #143 (line in Coconut source)
                            if _coconut_match_temp_59:  #143 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #143 (line in Coconut source)
                    if _coconut_case_match_check_0:  #143 (line in Coconut source)
                        if _coconut_match_set_name_fair_m is not _coconut_sentinel:  #143 (line in Coconut source)
                            fair_m = _coconut_match_set_name_fair_m  #143 (line in Coconut source)
                        if _coconut_match_set_name_fair_func is not _coconut_sentinel:  #143 (line in Coconut source)
                            fair_func = _coconut_match_set_name_fair_func  #143 (line in Coconut source)

                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #143 (line in Coconut source)
                    if not _coconut_match_temp_57:  #143 (line in Coconut source)
                        _coconut_match_temp_60 = _coconut_self_match(_FairBind, _coconut_case_match_to_0)  #143 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #143 (line in Coconut source)
                    if _coconut_case_match_check_0:  #143 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #143 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #143 (line in Coconut source)
                            if _coconut_match_temp_60:  #143 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_FairBind' only supports 1)")  #143 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #143 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #143 (line in Coconut source)
                            _coconut_match_set_name_fair_m = _coconut_sentinel  #143 (line in Coconut source)
                            _coconut_match_set_name_fair_func = _coconut_sentinel  #143 (line in Coconut source)
                            if not _coconut_match_temp_60:  #143 (line in Coconut source)
                                _coconut_match_temp_61 = _coconut.getattr(_FairBind, '__match_args__', ())  # type: _coconut.typing.Any  #143 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_61) is not _coconut.tuple:  #143 (line in Coconut source)
                                    raise _coconut.TypeError("_FairBind.__match_args__ must be a tuple")  #143 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_61) < 2:  #143 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_FairBind' only supports %s)" % (_coconut.len(_coconut_match_temp_61),))  #143 (line in Coconut source)
                                _coconut_match_temp_62 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_61[0], _coconut_sentinel)  #143 (line in Coconut source)
                                _coconut_match_temp_63 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_61[1], _coconut_sentinel)  #143 (line in Coconut source)
                                if (_coconut_match_temp_62 is not _coconut_sentinel) and (_coconut_match_temp_63 is not _coconut_sentinel):  #143 (line in Coconut source)
                                    _coconut_match_set_name_fair_m = _coconut_match_temp_62  #143 (line in Coconut source)
                                    _coconut_match_set_name_fair_func = _coconut_match_temp_63  #143 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #143 (line in Coconut source)
                            if _coconut_case_match_check_0:  #143 (line in Coconut source)
                                if _coconut_match_set_name_fair_m is not _coconut_sentinel:  #143 (line in Coconut source)
                                    fair_m = _coconut_match_set_name_fair_m  #143 (line in Coconut source)
                                if _coconut_match_set_name_fair_func is not _coconut_sentinel:  #143 (line in Coconut source)
                                    fair_func = _coconut_match_set_name_fair_func  #143 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #143 (line in Coconut source)
                try:  #144 (line in Coconut source)
                    _coconut_tre_check_0 = _pull is _coconut_recursive_func_0  #144 (line in Coconut source)
                except _coconut.NameError:  #144 (line in Coconut source)
                    _coconut_tre_check_0 = False  #144 (line in Coconut source)
                if _coconut_tre_check_0:  #144 (line in Coconut source)
                    (node, stack,) = (fair_m, (_FairBindK(fair_func), stack),)  #144 (line in Coconut source)
                    continue  #144 (line in Coconut source)
                else:  #144 (line in Coconut source)
                    return _coconut_tail_call_of(_pull)(fair_m, (_FairBindK(fair_func), stack))  #144 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #125 (line in Coconut source)
            if TYPE_CHECKING:  #125 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _Source):  #125 (line in Coconut source)
                    _coconut.match_already_handled()  #125 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _Iter):  #125 (line in Coconut source)
                    _coconut.match_already_handled()  #125 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _Pure):  #125 (line in Coconut source)
                    _coconut.match_already_handled()  #125 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _Empty):  #125 (line in Coconut source)
                    _coconut.match_already_handled()  #125 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _Delay):  #125 (line in Coconut source)
                    _coconut.match_already_handled()  #125 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _Alt):  #125 (line in Coconut source)
                    _coconut.match_already_handled()  #125 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _Interleave):  #125 (line in Coconut source)
                    _coconut.match_already_handled()  #125 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _Bind):  #125 (line in Coconut source)
                    _coconut.match_already_handled()  #125 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _FairBind):  #125 (line in Coconut source)
                    _coconut.match_already_handled()  #125 (line in Coconut source)
                else:  #125 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #125 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #125 (line in Coconut source)

        raise TypeError("not a Logic computation: {_coconut_format_0!r}".format(_coconut_format_0=(node)))  #145 (line in Coconut source)
        return None  #124 (line in Coconut source)


_coconut_recursive_func_0 = _pull  #124 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pull)  #124 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def _answer(x: T.Any, rest: Logic, stack: _Stack) -> (_coconut.typing.Tuple[T.Any, Logic]):  #148 (line in Coconut source)
    while True:  #148 (line in Coconut source)
        if not stack:  #149 (line in Coconut source)
            return (x, rest)  #150 (line in Coconut source)
        frame, above = stack  #151 (line in Coconut source)
        if x is _end:  #152 (line in Coconut source)
# an exhausted left side of <|> or interleave leaves the right side;
#  an exhausted m leaves m >>= f with nothing
            _coconut_case_match_to_1 = frame  #155 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #156 (line in Coconut source)
            if TYPE_CHECKING:  #156 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #156 (line in Coconut source)
                right = _coconut_sentinel  #156 (line in Coconut source)
            _coconut_match_temp_64 = _AltK  #156 (line in Coconut source)
            if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, _coconut_match_temp_64)):  #156 (line in Coconut source)
                _coconut_match_temp_65 = _coconut.getattr(_coconut_match_temp_64, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_64)  #156 (line in Coconut source)
                _coconut_case_match_check_1 = True  #156 (line in Coconut source)
            if _coconut_case_match_check_1:  #156 (line in Coconut source)
                _coconut_case_match_check_1 = False  #156 (line in Coconut source)
                if not _coconut_case_match_check_1:  #156 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_sentinel  #156 (line in Coconut source)
                    if _coconut_match_temp_65:  #156 (line in Coconut source)
                        if TYPE_CHECKING:  #156 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_case_match_to_1, _AltK)  #156 (line in Coconut source)
                            _coconut_match_temp_66 = _coconut_case_match_to_1  #156 (line in Coconut source)
                        else:  #156 (line in Coconut source)
                            _coconut_match_temp_66 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #156 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_66) >= 1:  #156 (line in Coconut source)
                            _coconut_match_set_name_right = _coconut_match_temp_66[0]  #156 (line in Coconut source)
                            _coconut_match_temp_67 = (_coconut.len(_coconut_match_temp_66) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_66) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_66[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_66) == 1  #156 (line in Coconut source)
                            if _coconut_match_temp_67:  #156 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #156 (line in Coconut source)
                    if _coconut_case_match_check_1:  #156 (line in Coconut source)
                        if _coconut_match_set_name_right is not _coconut_sentinel:  #156 (line in Coconut source)
                            right = _coconut_match_set_name_right  #156 (line in Coconut source)

                if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #156 (line in Coconut source)
                    if not _coconut_match_temp_65:  #156 (line in Coconut source)
                        _coconut_match_temp_68 = _coconut_self_match(_AltK, _coconut_case_match_to_1)  #156 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #156 (line in Coconut source)
                    if _coconut_case_match_check_1:  #156 (line in Coconut source)
                        _coconut_case_match_check_1 = False  #156 (line in Coconut source)
                        if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #156 (line in Coconut source)
                            _coconut_match_set_name_right = _coconut_sentinel  #156 (line in Coconut source)
                            if _coconut_match_temp_68:  #156 (line in Coconut source)
                                _coconut_match_set_name_right = _coconut_case_match_to_1  #156 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #156 (line in Coconut source)
                            if _coconut_case_match_check_1:  #156 (line in Coconut source)
                                if _coconut_match_set_name_right is not _coconut_sentinel:  #156 (line in Coconut source)
                                    right = _coconut_match_set_name_right  #156 (line in Coconut source)

                        if not _coconut_case_match_check_1:  #156 (line in Coconut source)
                            _coconut_match_set_name_right = _coconut_sentinel  #156 (line in Coconut source)
                            if not _coconut_match_temp_68:  #156 (line in Coconut source)
                                _coconut_match_temp_69 = _coconut.getattr(_AltK, '__match_args__', ())  # type: _coconut.typing.Any  #156 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_69) is not _coconut.tuple:  #156 (line in Coconut source)
                                    raise _coconut.TypeError("_AltK.__match_args__ must be a tuple")  #156 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_69) < 1:  #156 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_AltK' only supports %s)" % (_coconut.len(_coconut_match_temp_69),))  #156 (line in Coconut source)
                                _coconut_match_temp_70 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_69[0], _coconut_sentinel)  #156 (line in Coconut source)
                                if _coconut_match_temp_70 is not _coconut_sentinel:  #156 (line in Coconut source)
                                    _coconut_match_set_name_right = _coconut_match_temp_70  #156 (line in Coconut source)
                                    _coconut_case_match_check_1 = True  #156 (line in Coconut source)
                            if _coconut_case_match_check_1:  #156 (line in Coconut source)
                                if _coconut_match_set_name_right is not _coconut_sentinel:  #156 (line in Coconut source)
                                    right = _coconut_match_set_name_right  #156 (line in Coconut source)




            if _coconut_case_match_check_1 is True:  #156 (line in Coconut source)
                return _coconut_tail_call_of(_pull)(right, above)  #157 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #158 (line in Coconut source)
                if TYPE_CHECKING:  #158 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #158 (line in Coconut source)
                    second = _coconut_sentinel  #158 (line in Coconut source)
                _coconut_match_temp_71 = _InterleaveK  #158 (line in Coconut source)
                if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, _coconut_match_temp_71)):  #158 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut.getattr(_coconut_match_temp_71, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_71, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_71)  #158 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #158 (line in Coconut source)
                if _coconut_case_match_check_1:  #158 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #158 (line in Coconut source)
                    if not _coconut_case_match_check_1:  #158 (line in Coconut source)
                        _coconut_match_set_name_second = _coconut_sentinel  #158 (line in Coconut source)
                        if _coconut_match_temp_72:  #158 (line in Coconut source)
                            if TYPE_CHECKING:  #158 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_case_match_to_1, _InterleaveK)  #158 (line in Coconut source)
                                _coconut_match_temp_73 = _coconut_case_match_to_1  #158 (line in Coconut source)
                            else:  #158 (line in Coconut source)
                                _coconut_match_temp_73 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #158 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_73) >= 1:  #158 (line in Coconut source)
                                _coconut_match_set_name_second = _coconut_match_temp_73[0]  #158 (line in Coconut source)
                                _coconut_match_temp_74 = (_coconut.len(_coconut_match_temp_73) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_73) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_73[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_73) == 1  #158 (line in Coconut source)
                                if _coconut_match_temp_74:  #158 (line in Coconut source)
                                    _coconut_case_match_check_1 = True  #158 (line in Coconut source)
                        if _coconut_case_match_check_1:  #158 (line in Coconut source)
                            if _coconut_match_set_name_second is not _coconut_sentinel:  #158 (line in Coconut source)
                                second = _coconut_match_set_name_second  #158 (line in Coconut source)

                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #158 (line in Coconut source)
                        if not _coconut_match_temp_72:  #158 (line in Coconut source)
                            _coconut_match_temp_75 = _coconut_self_match(_InterleaveK, _coconut_case_match_to_1)  #158 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #158 (line in Coconut source)
                        if _coconut_case_match_check_1:  #158 (line in Coconut source)
                            _coconut_case_match_check_1 = False  #158 (line in Coconut source)
                            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #158 (line in Coconut source)
                                _coconut_match_set_name_second = _coconut_sentinel  #158 (line in Coconut source)
                                if _coconut_match_temp_75:  #158 (line in Coconut source)
                                    _coconut_match_set_name_second = _coconut_case_match_to_1  #158 (line in Coconut source)
                                    _coconut_case_match_check_1 = True  #158 (line in Coconut source)
                                if _coconut_case_match_check_1:  #158 (line in Coconut source)
                                    if _coconut_match_set_name_second is not _coconut_sentinel:  #158 (line in Coconut source)
                                        second = _coconut_match_set_name_second  #158 (line in Coconut source)

                            if not _coconut_case_match_check_1:  #158 (line in Coconut source)
                                _coconut_match_set_name_second = _coconut_sentinel  #158 (line in Coconut source)
                                if not _coconut_match_temp_75:  #158 (line in Coconut source)
                                    _coconut_match_temp_76 = _coconut.getattr(_InterleaveK, '__match_args__', ())  # type: _coconut.typing.Any  #158 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_76) is not _coconut.tuple:  #158 (line in Coconut source)
                                        raise _coconut.TypeError("_InterleaveK.__match_args__ must be a tuple")  #158 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_76) < 1:  #158 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_InterleaveK' only supports %s)" % (_coconut.len(_coconut_match_temp_76),))  #158 (line in Coconut source)
                                    _coconut_match_temp_77 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_76[0], _coconut_sentinel)  #158 (line in Coconut source)
                                    if _coconut_match_temp_77 is not _coconut_sentinel:  #158 (line in Coconut source)
                                        _coconut_match_set_name_second = _coconut_match_temp_77  #158 (line in Coconut source)
                                        _coconut_case_match_check_1 = True  #158 (line in Coconut source)
                                if _coconut_case_match_check_1:  #158 (line in Coconut source)
                                    if _coconut_match_set_name_second is not _coconut_sentinel:  #158 (line in Coconut source)
                                        second = _coconut_match_set_name_second  #158 (line in Coconut source)




                if _coconut_case_match_check_1 is True:  #158 (line in Coconut source)
                    return _coconut_tail_call_of(_pull)(second, above)  #159 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #155 (line in Coconut source)
                if TYPE_CHECKING:  #155 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #155 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, _AltK):  #155 (line in Coconut source)
                        _coconut.match_already_handled()  #155 (line in Coconut source)
                    elif _coconut.isinstance(_coconut_case_match_to_1, _InterleaveK):  #155 (line in Coconut source)
                        _coconut.match_already_handled()  #155 (line in Coconut source)
                    else:  #155 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_1)  #155 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_1)  #155 (line in Coconut source)

            try:  #160 (line in Coconut source)
                _coconut_tre_check_0 = _answer is _coconut_recursive_func_1  #160 (line in Coconut source)
            except _coconut.NameError:  #160 (line in Coconut source)
                _coconut_tre_check_0 = False  #160 (line in Coconut source)
            if _coconut_tre_check_0:  #160 (line in Coconut source)
                (x, rest, stack,) = (x, rest, above,)  #160 (line in Coconut source)
                continue  #160 (line in Coconut source)
            else:  #160 (line in Coconut source)
                return _coconut_tail_call_of(_answer)(x, rest, above)  #160 (line in Coconut source)

        _coconut_case_match_to_2 = frame  #161 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #162 (line in Coconut source)
        if TYPE_CHECKING:  #162 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #162 (line in Coconut source)
            alt_right = _coconut_sentinel  #162 (line in Coconut source)
        _coconut_match_temp_78 = _AltK  #162 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_78)):  #162 (line in Coconut source)
            _coconut_match_temp_79 = _coconut.getattr(_coconut_match_temp_78, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_78, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_78)  #162 (line in Coconut source)
            _coconut_case_match_check_2 = True  #162 (line in Coconut source)
        if _coconut_case_match_check_2:  #162 (line in Coconut source)
            _coconut_case_match_check_2 = False  #162 (line in Coconut source)
            if not _coconut_case_match_check_2:  #162 (line in Coconut source)
                _coconut_match_set_name_alt_right = _coconut_sentinel  #162 (line in Coconut source)
                if _coconut_match_temp_79:  #162 (line in Coconut source)
                    if TYPE_CHECKING:  #162 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_2, _AltK)  #162 (line in Coconut source)
                        _coconut_match_temp_80 = _coconut_case_match_to_2  #162 (line in Coconut source)
                    else:  #162 (line in Coconut source)
                        _coconut_match_temp_80 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #162 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_80) >= 1:  #162 (line in Coconut source)
                        _coconut_match_set_name_alt_right = _coconut_match_temp_80[0]  #162 (line in Coconut source)
                        _coconut_match_temp_81 = (_coconut.len(_coconut_match_temp_80) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_80) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_80[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_80) == 1  #162 (line in Coconut source)
                        if _coconut_match_temp_81:  #162 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #162 (line in Coconut source)
                if _coconut_case_match_check_2:  #162 (line in Coconut source)
                    if _coconut_match_set_name_alt_right is not _coconut_sentinel:  #162 (line in Coconut source)
                        alt_right = _coconut_match_set_name_alt_right  #162 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #162 (line in Coconut source)
                if not _coconut_match_temp_79:  #162 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_self_match(_AltK, _coconut_case_match_to_2)  #162 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #162 (line in Coconut source)
                if _coconut_case_match_check_2:  #162 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #162 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #162 (line in Coconut source)
                        _coconut_match_set_name_alt_right = _coconut_sentinel  #162 (line in Coconut source)
                        if _coconut_match_temp_82:  #162 (line in Coconut source)
                            _coconut_match_set_name_alt_right = _coconut_case_match_to_2  #162 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #162 (line in Coconut source)
                        if _coconut_case_match_check_2:  #162 (line in Coconut source)
                            if _coconut_match_set_name_alt_right is not _coconut_sentinel:  #162 (line in Coconut source)
                                alt_right = _coconut_match_set_name_alt_right  #162 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #162 (line in Coconut source)
                        _coconut_match_set_name_alt_right = _coconut_sentinel  #162 (line in Coconut source)
                        if not _coconut_match_temp_82:  #162 (line in Coconut source)
                            _coconut_match_temp_83 = _coconut.getattr(_AltK, '__match_args__', ())  # type: _coconut.typing.Any  #162 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_83) is not _coconut.tuple:  #162 (line in Coconut source)
                                raise _coconut.TypeError("_AltK.__match_args__ must be a tuple")  #162 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_83) < 1:  #162 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_AltK' only supports %s)" % (_coconut.len(_coconut_match_temp_83),))  #162 (line in Coconut source)
                            _coconut_match_temp_84 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_83[0], _coconut_sentinel)  #162 (line in Coconut source)
                            if _coconut_match_temp_84 is not _coconut_sentinel:  #162 (line in Coconut source)
                                _coconut_match_set_name_alt_right = _coconut_match_temp_84  #162 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #162 (line in Coconut source)
                        if _coconut_case_match_check_2:  #162 (line in Coconut source)
                            if _coconut_match_set_name_alt_right is not _coconut_sentinel:  #162 (line in Coconut source)
                                alt_right = _coconut_match_set_name_alt_right  #162 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #162 (line in Coconut source)
            try:  #163 (line in Coconut source)
                _coconut_tre_check_0 = _answer is _coconut_recursive_func_1  #163 (line in Coconut source)
            except _coconut.NameError:  #163 (line in Coconut source)
                _coconut_tre_check_0 = False  #163 (line in Coconut source)
            if _coconut_tre_check_0:  #163 (line in Coconut source)
                (x, rest, stack,) = (x, _alt(rest, alt_right), above,)  #163 (line in Coconut source)
                continue  #163 (line in Coconut source)
            else:  #163 (line in Coconut source)
                return _coconut_tail_call_of(_answer)(x, _alt(rest, alt_right), above)  #163 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #164 (line in Coconut source)
            if TYPE_CHECKING:  #164 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #164 (line in Coconut source)
                other = _coconut_sentinel  #164 (line in Coconut source)
            _coconut_match_temp_85 = _InterleaveK  #164 (line in Coconut source)
            if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_85)):  #164 (line in Coconut source)
                _coconut_match_temp_86 = _coconut.getattr(_coconut_match_temp_85, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_85, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_85)  #164 (line in Coconut source)
                _coconut_case_match_check_2 = True  #164 (line in Coconut source)
            if _coconut_case_match_check_2:  #164 (line in Coconut source)
                _coconut_case_match_check_2 = False  #164 (line in Coconut source)
                if not _coconut_case_match_check_2:  #164 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_sentinel  #164 (line in Coconut source)
                    if _coconut_match_temp_86:  #164 (line in Coconut source)
                        if TYPE_CHECKING:  #164 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_case_match_to_2, _InterleaveK)  #164 (line in Coconut source)
                            _coconut_match_temp_87 = _coconut_case_match_to_2  #164 (line in Coconut source)
                        else:  #164 (line in Coconut source)
                            _coconut_match_temp_87 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #164 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_87) >= 1:  #164 (line in Coconut source)
                            _coconut_match_set_name_other = _coconut_match_temp_87[0]  #164 (line in Coconut source)
                            _coconut_match_temp_88 = (_coconut.len(_coconut_match_temp_87) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_87) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_87[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_87) == 1  #164 (line in Coconut source)
                            if _coconut_match_temp_88:  #164 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #164 (line in Coconut source)
                    if _coconut_case_match_check_2:  #164 (line in Coconut source)
                        if _coconut_match_set_name_other is not _coconut_sentinel:  #164 (line in Coconut source)
                            other = _coconut_match_set_name_other  #164 (line in Coconut source)
# interleave m1 m2 = a <|> interleave m2 m1' where Just (a, m1') = msplit m1
                if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #164 (line in Coconut source)
                    if not _coconut_match_temp_86:  #164 (line in Coconut source)
                        _coconut_match_temp_89 = _coconut_self_match(_InterleaveK, _coconut_case_match_to_2)  #164 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #164 (line in Coconut source)
                    if _coconut_case_match_check_2:  #164 (line in Coconut source)
                        _coconut_case_match_check_2 = False  #164 (line in Coconut source)
                        if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #164 (line in Coconut source)
                            _coconut_match_set_name_other = _coconut_sentinel  #164 (line in Coconut source)
                            if _coconut_match_temp_89:  #164 (line in Coconut source)
                                _coconut_match_set_name_other = _coconut_case_match_to_2  #164 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #164 (line in Coconut source)
                            if _coconut_case_match_check_2:  #164 (line in Coconut source)
                                if _coconut_match_set_name_other is not _coconut_sentinel:  #164 (line in Coconut source)
                                    other = _coconut_match_set_name_other  #164 (line in Coconut source)

                        if not _coconut_case_match_check_2:  #164 (line in Coconut source)
                            _coconut_match_set_name_other = _coconut_sentinel  #164 (line in Coconut source)
                            if not _coconut_match_temp_89:  #164 (line in Coconut source)
                                _coconut_match_temp_90 = _coconut.getattr(_InterleaveK, '__match_args__', ())  # type: _coconut.typing.Any  #164 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_90) is not _coconut.tuple:  #164 (line in Coconut source)
                                    raise _coconut.TypeError("_InterleaveK.__match_args__ must be a tuple")  #164 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_90) < 1:  #164 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_InterleaveK' only supports %s)" % (_coconut.len(_coconut_match_temp_90),))  #164 (line in Coconut source)
                                _coconut_match_temp_91 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_90[0], _coconut_sentinel)  #164 (line in Coconut source)
                                if _coconut_match_temp_91 is not _coconut_sentinel:  #164 (line in Coconut source)
                                    _coconut_match_set_name_other = _coconut_match_temp_91  #164 (line in Coconut source)
                                    _coconut_case_match_check_2 = True  #164 (line in Coconut source)
                            if _coconut_case_match_check_2:  #164 (line in Coconut source)
                                if _coconut_match_set_name_other is not _coconut_sentinel:  #164 (line in Coconut source)
                                    other = _coconut_match_set_name_other  #164 (line in Coconut source)




            if _coconut_case_match_check_2 is True:  #164 (line in Coconut source)
                try:  #166 (line in Coconut source)
                    _coconut_tre_check_0 = _answer is _coconut_recursive_func_1  #166 (line in Coconut source)
                except _coconut.NameError:  #166 (line in Coconut source)
                    _coconut_tre_check_0 = False  #166 (line in Coconut source)
                if _coconut_tre_check_0:  #166 (line in Coconut source)
                    (x, rest, stack,) = (x, _interleave(other, rest), above,)  #166 (line in Coconut source)
                    continue  #166 (line in Coconut source)
                else:  #166 (line in Coconut source)
                    return _coconut_tail_call_of(_answer)(x, _interleave(other, rest), above)  #166 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #167 (line in Coconut source)
            if TYPE_CHECKING:  #167 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #167 (line in Coconut source)
                func = _coconut_sentinel  #167 (line in Coconut source)
            _coconut_match_temp_92 = _BindK  #167 (line in Coconut source)
            if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_92)):  #167 (line in Coconut source)
                _coconut_match_temp_93 = _coconut.getattr(_coconut_match_temp_92, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_92, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_92)  #167 (line in Coconut source)
                _coconut_case_match_check_2 = True  #167 (line in Coconut source)
            if _coconut_case_match_check_2:  #167 (line in Coconut source)
                _coconut_case_match_check_2 = False  #167 (line in Coconut source)
                if not _coconut_case_match_check_2:  #167 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #167 (line in Coconut source)
                    if _coconut_match_temp_93:  #167 (line in Coconut source)
                        if TYPE_CHECKING:  #167 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_case_match_to_2, _BindK)  #167 (line in Coconut source)
                            _coconut_match_temp_94 = _coconut_case_match_to_2  #167 (line in Coconut source)
                        else:  #167 (line in Coconut source)
                            _coconut_match_temp_94 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #167 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_94) >= 1:  #167 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_94[0]  #167 (line in Coconut source)
                            _coconut_match_temp_95 = (_coconut.len(_coconut_match_temp_94) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_94) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_94[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_94) == 1  #167 (line in Coconut source)
                            if _coconut_match_temp_95:  #167 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #167 (line in Coconut source)
                    if _coconut_case_match_check_2:  #167 (line in Coconut source)
                        if _coconut_match_set_name_func is not _coconut_sentinel:  #167 (line in Coconut source)
                            func = _coconut_match_set_name_func  #167 (line in Coconut source)
# (a <|> m') >>= f = f a <|> (m' >>= f)
                if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #167 (line in Coconut source)
                    if not _coconut_match_temp_93:  #167 (line in Coconut source)
                        _coconut_match_temp_96 = _coconut_self_match(_BindK, _coconut_case_match_to_2)  #167 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #167 (line in Coconut source)
                    if _coconut_case_match_check_2:  #167 (line in Coconut source)
                        _coconut_case_match_check_2 = False  #167 (line in Coconut source)
                        if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #167 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_sentinel  #167 (line in Coconut source)
                            if _coconut_match_temp_96:  #167 (line in Coconut source)
                                _coconut_match_set_name_func = _coconut_case_match_to_2  #167 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #167 (line in Coconut source)
                            if _coconut_case_match_check_2:  #167 (line in Coconut source)
                                if _coconut_match_set_name_func is not _coconut_sentinel:  #167 (line in Coconut source)
                                    func = _coconut_match_set_name_func  #167 (line in Coconut source)

                        if not _coconut_case_match_check_2:  #167 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_sentinel  #167 (line in Coconut source)
                            if not _coconut_match_temp_96:  #167 (line in Coconut source)
                                _coconut_match_temp_97 = _coconut.getattr(_BindK, '__match_args__', ())  # type: _coconut.typing.Any  #167 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_97) is not _coconut.tuple:  #167 (line in Coconut source)
                                    raise _coconut.TypeError("_BindK.__match_args__ must be a tuple")  #167 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_97) < 1:  #167 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_BindK' only supports %s)" % (_coconut.len(_coconut_match_temp_97),))  #167 (line in Coconut source)
                                _coconut_match_temp_98 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_97[0], _coconut_sentinel)  #167 (line in Coconut source)
                                if _coconut_match_temp_98 is not _coconut_sentinel:  #167 (line in Coconut source)
                                    _coconut_match_set_name_func = _coconut_match_temp_98  #167 (line in Coconut source)
                                    _coconut_case_match_check_2 = True  #167 (line in Coconut source)
                            if _coconut_case_match_check_2:  #167 (line in Coconut source)
                                if _coconut_match_set_name_func is not _coconut_sentinel:  #167 (line in Coconut source)
                                    func = _coconut_match_set_name_func  #167 (line in Coconut source)




            if _coconut_case_match_check_2 is True:  #167 (line in Coconut source)
                return _coconut_tail_call_of(_pull)(_alt(asLogic(func(x)), _Bind(rest, func)), above)  #169 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #170 (line in Coconut source)
            if TYPE_CHECKING:  #170 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #170 (line in Coconut source)
                fair_func = _coconut_sentinel  #170 (line in Coconut source)
            _coconut_match_temp_99 = _FairBindK  #170 (line in Coconut source)
            if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_99)):  #170 (line in Coconut source)
                _coconut_match_temp_100 = _coconut.getattr(_coconut_match_temp_99, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_99, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_99)  #170 (line in Coconut source)
                _coconut_case_match_check_2 = True  #170 (line in Coconut source)
            if _coconut_case_match_check_2:  #170 (line in Coconut source)
                _coconut_case_match_check_2 = False  #170 (line in Coconut source)
                if not _coconut_case_match_check_2:  #170 (line in Coconut source)
                    _coconut_match_set_name_fair_func = _coconut_sentinel  #170 (line in Coconut source)
                    if _coconut_match_temp_100:  #170 (line in Coconut source)
                        if TYPE_CHECKING:  #170 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_case_match_to_2, _FairBindK)  #170 (line in Coconut source)
                            _coconut_match_temp_101 = _coconut_case_match_to_2  #170 (line in Coconut source)
                        else:  #170 (line in Coconut source)
                            _coconut_match_temp_101 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #170 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_101) >= 1:  #170 (line in Coconut source)
                            _coconut_match_set_name_fair_func = _coconut_match_temp_101[0]  #170 (line in Coconut source)
                            _coconut_match_temp_102 = (_coconut.len(_coconut_match_temp_101) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_101) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_101[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_101) == 1  #170 (line in Coconut source)
                            if _coconut_match_temp_102:  #170 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #170 (line in Coconut source)
                    if _coconut_case_match_check_2:  #170 (line in Coconut source)
                        if _coconut_match_set_name_fair_func is not _coconut_sentinel:  #170 (line in Coconut source)
                            fair_func = _coconut_match_set_name_fair_func  #170 (line in Coconut source)
# (a <|> m') >>- f = interleave (f a) (m' >>- f)
                if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #170 (line in Coconut source)
                    if not _coconut_match_temp_100:  #170 (line in Coconut source)
                        _coconut_match_temp_103 = _coconut_self_match(_FairBindK, _coconut_case_match_to_2)  #170 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #170 (line in Coconut source)
                    if _coconut_case_match_check_2:  #170 (line in Coconut source)
                        _coconut_case_match_check_2 = False  #170 (line in Coconut source)
                        if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #170 (line in Coconut source)
                            _coconut_match_set_name_fair_func = _coconut_sentinel  #170 (line in Coconut source)
                            if _coconut_match_temp_103:  #170 (line in Coconut source)
                                _coconut_match_set_name_fair_func = _coconut_case_match_to_2  #170 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #170 (line in Coconut source)
                            if _coconut_case_match_check_2:  #170 (line in Coconut source)
                                if _coconut_match_set_name_fair_func is not _coconut_sentinel:  #170 (line in Coconut source)
                                    fair_func = _coconut_match_set_name_fair_func  #170 (line in Coconut source)

                        if not _coconut_case_match_check_2:  #170 (line in Coconut source)
                            _coconut_match_set_name_fair_func = _coconut_sentinel  #170 (line in Coconut source)
                            if not _coconut_match_temp_103:  #170 (line in Coconut source)
                                _coconut_match_temp_104 = _coconut.getattr(_FairBindK, '__match_args__', ())  # type: _coconut.typing.Any  #170 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_104) is not _coconut.tuple:  #170 (line in Coconut source)
                                    raise _coconut.TypeError("_FairBindK.__match_args__ must be a tuple")  #170 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_104) < 1:  #170 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_FairBindK' only supports %s)" % (_coconut.len(_coconut_match_temp_104),))  #170 (line in Coconut source)
                                _coconut_match_temp_105 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_104[0], _coconut_sentinel)  #170 (line in Coconut source)
                                if _coconut_match_temp_105 is not _coconut_sentinel:  #170 (line in Coconut source)
                                    _coconut_match_set_name_fair_func = _coconut_match_temp_105  #170 (line in Coconut source)
                                    _coconut_case_match_check_2 = True  #170 (line in Coconut source)
                            if _coconut_case_match_check_2:  #170 (line in Coconut source)
                                if _coconut_match_set_name_fair_func is not _coconut_sentinel:  #170 (line in Coconut source)
                                    fair_func = _coconut_match_set_name_fair_func  #170 (line in Coconut source)




            if _coconut_case_match_check_2 is True:  #170 (line in Coconut source)
                return _coconut_tail_call_of(_pull)(_interleave(asLogic(fair_func(x)), _FairBind(rest, fair_func)), above)  #172 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #161 (line in Coconut source)
            if TYPE_CHECKING:  #161 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #161 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _AltK):  #161 (line in Coconut source)
                    _coconut.match_already_handled()  #161 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_2, _InterleaveK):  #161 (line in Coconut source)
                    _coconut.match_already_handled()  #161 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_2, _BindK):  #161 (line in Coconut source)
                    _coconut.match_already_handled()  #161 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_2, _FairBindK):  #161 (line in Coconut source)
                    _coconut.match_already_handled()  #161 (line in Coconut source)
                else:  #161 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #161 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #161 (line in Coconut source)

        raise TypeError("not a Logic frame: {_coconut_format_0!r}".format(_coconut_format_0=(frame)))  #173 (line in Coconut source)
        return None  #148 (line in Coconut source)


_coconut_recursive_func_1 = _answer  #148 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer)  #148 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def _alt(left: Logic, right: Logic) -> Logic:  #176 (line in Coconut source)
    if (isinstance)(left, _Empty):  #176 (line in Coconut source)
        return right  #176 (line in Coconut source)
    if (isinstance)(right, _Empty):  #176 (line in Coconut source)
        return left  #176 (line in Coconut source)
    return _coconut_tail_call_of(_Alt)(left, right)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alt)  #176 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def _interleave(left: Logic, right: Logic) -> Logic:  #183 (line in Coconut source)
    if (isinstance)(left, _Empty):  #183 (line in Coconut source)
        return right  #183 (line in Coconut source)
    if (isinstance)(right, _Empty):  #183 (line in Coconut source)
        return left  #183 (line in Coconut source)
    return _coconut_tail_call_of(_Interleave)(left, right)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interleave)  #183 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def _pull_from(state: (_coconut.typing.Tuple[T.Any, Logic])) -> (_coconut.typing.Tuple[T.Any, Logic]):  #190 (line in Coconut source)
    return _coconut_tail_call_of(_pull)(state[1], ())  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pull_from)  #190 (line in Coconut source)


def results(m: T.Any) -> T.Iterator[T.Any]:  #194 (line in Coconut source)
    """
    results :: Logic a -> [a]
    -- a lazy iterator over the results (also what toList and the other
    --  Foldable functions use)
    """  #199 (line in Coconut source)
    return ((map)(_coconut.operator.itemgetter((0)), (takewhile)(((lambda _: _[0] is not _end) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _[0] is not _end)), _coconut_iter_getitem(iterate(_pull_from, (None, asLogic(m))), _coconut.slice(1, None)))))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(results)  #194 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def _split(m: T.Any) -> (_coconut.typing.Tuple[T.Any, Logic]):  #207 (line in Coconut source)
    return _coconut_tail_call_of(_pull)(asLogic(m), ())  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split)  #207 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def delay(thunk: _coconut.typing.Callable[[], T.Any]) -> Logic:  #211 (line in Coconut source)
    """
    delay :: (() -> Logic a) -> Logic a
    -- the computation thunk() returns, computed only once its results are
    --  needed (Python is strict, so a recursive search like
    --  nats(n) = pure(n) <|> delay(() => nats(n + 1)) needs it to not
    --  unfold forever)
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(_Delay)(thunk)  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delay)  #211 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def interleave(m1: T.Any, m2: T.Any) -> Logic:  #222 (line in Coconut source)
    """
    interleave :: MonadLogic m => m a -> m a -> m a
    -- fair disjunction: alternates between the results of m1 and m2
    """  #226 (line in Coconut source)
    return _coconut_tail_call_of(_interleave)(asLogic(m1), asLogic(m2))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interleave)  #222 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def fairBind(m: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Logic:  #230 (line in Coconut source)
    """
    (>>-) :: MonadLogic m => m a -> (a -> m b) -> m b
    -- fair conjunction: like bind, but interleaves the results of func
    --  over m's results instead of exhausting func's first results first,
    --  so an infinite func(x) can't hide the others
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of(_FairBind)(asLogic(m), func)  #237 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(fairBind)  #230 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def _coconut_op_U3e_U3e_U2d(m, func) -> Logic:  #243 (line in Coconut source)
    """
    (>>-) :: MonadLogic m => m a -> (a -> m b) -> m b
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of(fairBind)(m, func)  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U3e_U2d)  #243 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def msplit(m: T.Any) -> Logic:  #250 (line in Coconut source)
    """
    msplit :: MonadLogic m => m a -> m (Maybe (a, m a))
    -- one result: Just((m's first result, a computation of the rest)),
    --  or Nothing if m has no results
    """  #255 (line in Coconut source)
    return _coconut_tail_call_of(_Delay)(lambda: (_msplit_result)(_split(m)))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(msplit)  #250 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def _msplit_result(split: (_coconut.typing.Tuple[T.Any, Logic])) -> Logic:  #259 (line in Coconut source)
    return _coconut_tail_call_of(_Pure)(nothing if split[0] is _end else Just(split))  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_msplit_result)  #259 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def ifte(cond: T.Any, then: _coconut.typing.Callable[[T.Any], T.Any], else_: T.Any) -> Logic:  #263 (line in Coconut source)
    """
    ifte :: MonadLogic m => m a -> (a -> m b) -> m b -> m b
    -- logical conditional (soft cut): cond >>= then if cond has any
    --  results, otherwise else_
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(_Delay)(lambda: (_ifte_result)(then, else_, _split(cond)))  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifte)  #263 (line in Coconut source)


def _ifte_result(then: _coconut.typing.Callable[[T.Any], T.Any], else_: T.Any, split: (_coconut.typing.Tuple[T.Any, Logic]),) -> Logic:  #272 (line in Coconut source)
    _coconut_where_x_0, _coconut_where_rest_0 = split  #278 (line in Coconut source)


    return asLogic(else_) if _coconut_where_x_0 is _end else _Bind(_alt(_Pure(_coconut_where_x_0), _coconut_where_rest_0), then)  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ifte_result)  #272 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def once(m: T.Any) -> Logic:  #281 (line in Coconut source)
    """
    once :: MonadLogic m => m a -> m a
    -- only m's first result (pruning the rest of the search)
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(_Delay)(lambda: ((lambda x: _Empty() if x is _end else _Pure(x)))(_split(m)[0]))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(once)  #281 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def lnot(m: T.Any) -> Logic:  #289 (line in Coconut source)
    """
    lnot :: MonadLogic m => m a -> m ()
    -- logical negation: () if m has no results, otherwise no results
    """  #293 (line in Coconut source)
    return _coconut_tail_call_of(_Delay)(lambda: _Pure(()) if _split(m)[0] is _end else _Empty())  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lnot)  #289 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def reflect(result: T.Any) -> Logic:  #297 (line in Coconut source)
    """
    reflect :: MonadLogic m => Maybe (a, m a) -> m a
    -- undoes msplit: msplit(m) >>= reflect has the same results as m
    """  #301 (line in Coconut source)
    _coconut_case_match_to_3 = result  #302 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #303 (line in Coconut source)
    if TYPE_CHECKING:  #303 (line in Coconut source)
        _coconut_match_temp_106 = False  # type: _coconut.bool  #303 (line in Coconut source)
        x = _coconut_sentinel  #303 (line in Coconut source)
        rest = _coconut_sentinel  #303 (line in Coconut source)
    _coconut_match_temp_107 = Just  #303 (line in Coconut source)
    if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, _coconut_match_temp_107)):  #303 (line in Coconut source)
        _coconut_match_temp_108 = _coconut.getattr(_coconut_match_temp_107, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_107, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_107)  #303 (line in Coconut source)
        _coconut_case_match_check_3 = True  #303 (line in Coconut source)
    _coconut_match_temp_109 = False  #303 (line in Coconut source)
    _coconut_match_temp_110 = False  #303 (line in Coconut source)
    if _coconut_case_match_check_3:  #303 (line in Coconut source)
        _coconut_case_match_check_3 = False  #303 (line in Coconut source)
        if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #303 (line in Coconut source)
            _coconut_match_temp_111 = False  #303 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #303 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #303 (line in Coconut source)
            if _coconut_match_temp_108:  #303 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_case_match_to_3  #303 (line in Coconut source)
                if TYPE_CHECKING:  #303 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_match_temp_112  #303 (line in Coconut source)
                else:  #303 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_tuple_getitem(_coconut_match_temp_112, _coconut_all_fields)  #303 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_113) >= 1:  #303 (line in Coconut source)
                    _coconut_match_temp_114 = _coconut_match_temp_113[0]  #303 (line in Coconut source)
                    _coconut_match_temp_115 = (_coconut.len(_coconut_match_temp_113) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_112, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_113) <= _coconut.len(_coconut.getattr(_coconut_match_temp_112, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_112, "_coconut_data_defaults", {}) and _coconut_match_temp_113[i] == _coconut.getattr(_coconut_match_temp_112, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_112, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_112, "__match_args__") else _coconut.len(_coconut_match_temp_113) == 1  #303 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_114, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_114, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_114) == 2) and (_coconut_match_temp_115):  #303 (line in Coconut source)
                        _coconut_match_temp_111 = _coconut.isinstance(_coconut_match_temp_114, _coconut.str_like_types)  #303 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_114[0]  #303 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_114[1]  #303 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #303 (line in Coconut source)
            if _coconut_case_match_check_3:  #303 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #303 (line in Coconut source)
                    x = _coconut_match_set_name_x  #303 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #303 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #303 (line in Coconut source)
            if _coconut_case_match_check_3 and (_coconut_match_temp_111):  #303 (line in Coconut source)
                _coconut_match_temp_109 = True  #303 (line in Coconut source)

        if not _coconut_case_match_check_3:  #303 (line in Coconut source)
            if not _coconut_match_temp_108:  #303 (line in Coconut source)
                if TYPE_CHECKING:  #303 (line in Coconut source)
                    assert _coconut.isinstance(_coconut_case_match_to_3, Just)  #303 (line in Coconut source)
                    _coconut_match_temp_106 = _coconut_self_match(Just, _coconut_case_match_to_3)  #303 (line in Coconut source)
                else:  #303 (line in Coconut source)
                    _coconut_match_temp_106 = _coconut_self_match(Just, _coconut_case_match_to_3)  #303 (line in Coconut source)
                _coconut_case_match_check_3 = True  #303 (line in Coconut source)
            _coconut_match_temp_116 = False  #303 (line in Coconut source)
            _coconut_match_temp_117 = False  #303 (line in Coconut source)
            if _coconut_case_match_check_3:  #303 (line in Coconut source)
                _coconut_case_match_check_3 = False  #303 (line in Coconut source)
                if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #303 (line in Coconut source)
                    _coconut_match_temp_118 = False  #303 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #303 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #303 (line in Coconut source)
                    if (_coconut_match_temp_106) and ((_coconut.isinstance(_coconut_case_match_to_3, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_3) == 2):  #303 (line in Coconut source)
                        _coconut_match_temp_118 = _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)  #303 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_case_match_to_3[0]  #303 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_case_match_to_3[1]  #303 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #303 (line in Coconut source)
                    if _coconut_case_match_check_3:  #303 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #303 (line in Coconut source)
                            x = _coconut_match_set_name_x  #303 (line in Coconut source)
                        if _coconut_match_set_name_rest is not _coconut_sentinel:  #303 (line in Coconut source)
                            rest = _coconut_match_set_name_rest  #303 (line in Coconut source)
                    if _coconut_case_match_check_3 and (_coconut_match_temp_118):  #303 (line in Coconut source)
                        _coconut_match_temp_116 = True  #303 (line in Coconut source)

                if not _coconut_case_match_check_3:  #303 (line in Coconut source)
                    _coconut_match_temp_119 = False  #303 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #303 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #303 (line in Coconut source)
                    if not _coconut_match_temp_106:  #303 (line in Coconut source)
                        _coconut_match_temp_120 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #303 (line in Coconut source)
                        if _coconut_type(_coconut_match_temp_120) is not _coconut.tuple:  #303 (line in Coconut source)
                            raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #303 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_120) < 1:  #303 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_120),))  #303 (line in Coconut source)
                        _coconut_match_temp_121 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_120[0], _coconut_sentinel)  #303 (line in Coconut source)
                        if (_coconut_match_temp_121 is not _coconut_sentinel) and ((_coconut.isinstance(_coconut_match_temp_121, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_121, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_121) == 2):  #303 (line in Coconut source)
                            _coconut_match_temp_119 = _coconut.isinstance(_coconut_match_temp_121, _coconut.str_like_types)  #303 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_121[0]  #303 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_121[1]  #303 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #303 (line in Coconut source)
                    if _coconut_case_match_check_3:  #303 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #303 (line in Coconut source)
                            x = _coconut_match_set_name_x  #303 (line in Coconut source)
                        if _coconut_match_set_name_rest is not _coconut_sentinel:  #303 (line in Coconut source)
                            rest = _coconut_match_set_name_rest  #303 (line in Coconut source)
                    if _coconut_case_match_check_3 and (_coconut_match_temp_119):  #303 (line in Coconut source)
                        _coconut_match_temp_117 = True  #303 (line in Coconut source)


            if _coconut_case_match_check_3 and (_coconut_match_temp_116 or _coconut_match_temp_117):  #303 (line in Coconut source)
                _coconut_match_temp_110 = True  #303 (line in Coconut source)


    if _coconut_case_match_check_3 and (_coconut_match_temp_109 or _coconut_match_temp_110):  #303 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((x, rest)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #303 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #303 (line in Coconut source)
        return _coconut_tail_call_of(_alt)(_Pure(x), asLogic(rest))  #304 (line in Coconut source)
    return _coconut_tail_call_of(_Empty)()  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reflect)  #297 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def observe(m: T.Any) -> T.Any:  #308 (line in Coconut source)
    """
    observe :: Logic a -> a
    -- the first result (an error if there are none)
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of(((lambda x: error("No answer.") if x is _end else x)))(_split(m)[0])  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observe)  #308 (line in Coconut source)


def observeMany(n: int, m: T.Any) -> T.List[T.Any]:  #316 (line in Coconut source)
    """
    observeMany :: Int -> Logic a -> [a]
    -- the first n results (fewer if there aren't that many)
    """  #320 (line in Coconut source)
    return (list)(_coconut_iter_getitem(results(m), _coconut.slice(None, n)))  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observeMany)  #316 (line in Coconut source)


def observeAll(m: T.Any) -> T.List[T.Any]:  #324 (line in Coconut source)
    """
    observeAll :: Logic a -> [a]
    -- all of the results (so m must have finitely many)
    """  #328 (line in Coconut source)
    return (list)(results(m))  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observeAll)  #324 (line in Coconut source)


__all__ = ["Logic", "asLogic", "choose", "delay", "interleave", "fairBind", "_coconut_op_U3e_U3e_U2d", "msplit", "ifte", "once", "lnot", "reflect", "results", "observe", "observeMany", "observeAll", "guard"]  #332 (line in Coconut source)
