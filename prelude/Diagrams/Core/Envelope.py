#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7c133a59

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Diagrams/Core/Envelope.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.Core.Envelope (the diagrams-core package): how far things reach in
each direction, which is what puts them next to each other.

An envelope takes a vector, and gives how many times that vector it takes to
get from the origin to the line, at a right angle to the vector, that just
touches the far side:

    diameter(unitX, circle(2)) == 4
    envelopeV(unitX, square(2)) == V2(1, 0)

For a type of your own, define __getEnvelope__.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

import math as _math  #17 (line in Coconut source)

from prelude.base.classes import fmap  #19 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #19 (line in Coconut source)
from prelude.base.instances import defines  #20 (line in Coconut source)
from prelude.base.instances import method  #20 (line in Coconut source)
from prelude.base.instances import noInstance  #20 (line in Coconut source)
from prelude.base.types import Just  #21 (line in Coconut source)
from prelude.base.types import Maybe  #21 (line in Coconut source)
from prelude.base.types import nothing  #21 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #22 (line in Coconut source)
from prelude.Diagrams.Core.Transform import TransInv  #23 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Transformation  #23 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Vector  #23 (line in Coconut source)
from prelude.Linear.Affine import P  #24 (line in Coconut source)
from prelude.Linear.Affine import Point  #24 (line in Coconut source)
from prelude.Linear.V2 import V2  #25 (line in Coconut source)


#: the greatest dot product of V2(x, y) with a vector to something that's inside, for each of x and y
if TYPE_CHECKING:  #29 (line in Coconut source)
    _Reach = _coconut.TypeAliasType("_Reach", '_coconut.typing.Callable[[float, float], float]')  # type: _coconut.typing.TypeAlias  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    _Reach = _coconut_type_alias('_Reach', '_coconut.typing.Callable[[float, float], float]', _coconut.globals())  #29 (line in Coconut source)



class Envelope(_coconut.NamedTuple("Envelope", [("reaches", 'T.Tuple[_Reach, ...]')])):  #32 (line in Coconut source)
    """
    newtype Envelope v n = Envelope (Maybe (v n -> Max n))
    -- of everything that's in any of its parts, which there are none of in the
    --  empty envelope
    """  #37 (line in Coconut source)

    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('reaches',)  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        reaches: T.Tuple[_Reach, ...]  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reaches,) = _coconut.data_field_getters(1)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)

    def __mappend__(self, other: Envelope) -> Envelope:  #39 (line in Coconut source)
        return Envelope(  #39 (line in Coconut source)
            self.reaches + other.reaches)  #40 (line in Coconut source)


    @staticmethod  #43 (line in Coconut source)
    def __mempty__() -> Envelope:  #44 (line in Coconut source)
        return emptyEnvelope  #44 (line in Coconut source)


    def _changed(self, func: _coconut.typing.Callable[[_Reach], _Reach]) -> Envelope:  #46 (line in Coconut source)
        return (Envelope((func(self._reach),)) if self.reaches else self)  #47 (line in Coconut source)


    def _reach(self, x: float, y: float) -> float:  #50 (line in Coconut source)
        return max(  #50 (line in Coconut source)
            (reach(x, y) for reach in self.reaches))  #51 (line in Coconut source)


    @_coconut_tco  #54 (line in Coconut source)
    def __moveOriginTo__(self, p: Point) -> Envelope:  #54 (line in Coconut source)
        dx, dy = p.unP  #55 (line in Coconut source)
        return _coconut_tail_call_of(self._changed)(lambda reach: lambda x, y: reach(x, y) - (x * dx + y * dy))  #56 (line in Coconut source)


    @_coconut_tco  #58 (line in Coconut source)
    def __transform__(self, t: Transformation) -> Envelope:  #58 (line in Coconut source)
        return _coconut_tail_call_of(self._changed)(  #59 (line in Coconut source)
            lambda reach: lambda x, y: reach(  #60 (line in Coconut source)
                t.xx * x + t.yx * y, t.xy * x + t.yy * y  #61 (line in Coconut source)
            ) + x * t.dx + y * t.dy)  #62 (line in Coconut source)


    def __getEnvelope__(self) -> Envelope:  #65 (line in Coconut source)
        return self  #65 (line in Coconut source)


    def __repr__(self) -> str:  #67 (line in Coconut source)
        return "<envelope>"  #67 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reaches',))  #67 (line in Coconut source)

emptyEnvelope = Envelope(())  #70 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def appEnvelope(e: Envelope) -> Maybe[_coconut.typing.Callable[[Vector], float]]:  #73 (line in Coconut source)
    """
    appEnvelope :: Envelope v n -> Maybe (v n -> n)
    """  #76 (line in Coconut source)
    if e.reaches:  #77 (line in Coconut source)
        return _coconut_tail_call_of(Just)(lambda v: e._reach(v.x, v.y) / (v.x * v.x + v.y * v.y))  #77 (line in Coconut source)
    return nothing  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appEnvelope)  #73 (line in Coconut source)


def mkEnvelope(func: _coconut.typing.Callable[[Vector], float]) -> Envelope:  #80 (line in Coconut source)
    """
    mkEnvelope :: (v n -> n) -> Envelope v n
    -- from a function that's only given vectors with a length of 1
    """  #84 (line in Coconut source)

    def reach(x: float, y: float) -> float:  #86 (line in Coconut source)
        length = _math.hypot(x, y)  #87 (line in Coconut source)
        return length * func(V2(x / length, y / length))  #88 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(reach, None, lambda: {"float": lambda: float})  #86 (line in Coconut source)


    return Envelope((reach,))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkEnvelope)  #80 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def onEnvelope(func: _coconut.typing.Callable[[_coconut.typing.Callable[[Vector], float]], _coconut.typing.Callable[[Vector], float]], e: Envelope) -> Envelope:  #93 (line in Coconut source)
    """
    onEnvelope :: ((v n -> n) -> v n -> n) -> Envelope v n -> Envelope v n
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(e._changed)(lambda reach: mkEnvelope(func(lambda v: reach(v.x, v.y))).reaches[0])  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onEnvelope)  #93 (line in Coconut source)


def pointEnvelope(p: Point) -> Envelope:  #100 (line in Coconut source)
    """
    pointEnvelope :: Point v n -> Envelope v n
    """  #103 (line in Coconut source)
    px, py = p.unP  #104 (line in Coconut source)
    return Envelope((lambda x, y: x * px + y * py,))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pointEnvelope)  #100 (line in Coconut source)


def pointsEnvelope(ps: _coconut.typing.Iterable[Point]) -> Envelope:  #108 (line in Coconut source)
    """
    -- of everything between some points (an addition of the prelude)
    """  #111 (line in Coconut source)
    at = [(p.unP.x, p.unP.y) for p in ps]  #112 (line in Coconut source)
    return (  #113 (line in Coconut source)
        Envelope((lambda x, y: max((x * px + y * py for px, py in at)),))  #114 (line in Coconut source)
        if at  #115 (line in Coconut source)
        else emptyEnvelope)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pointsEnvelope)  #108 (line in Coconut source)


if TYPE_CHECKING:  #120 (line in Coconut source)
    @_coconut_tco  #120 (line in Coconut source)
    def getEnvelope(x: T.Any) -> Envelope:  #120 (line in Coconut source)
        """
    getEnvelope :: Enveloped a => a -> Envelope (V a) (N a)
    """  #120 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, TransInv, 'TransInv', 1)  # type: _coconut_matched_fields  #127 (line in Coconut source)
        _coconut_case_item_0 = x  #125 (line in Coconut source)
        if _coconut.bool():  #125 (line in Coconut source)
            _coconut_case_x_0 = _coconut_sentinel  #125 (line in Coconut source)
            return method(_coconut_case_x_0, "__getEnvelope__")()  #125 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Point, _coconut.typing.cast(Point, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #126 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #126 (line in Coconut source)
            p = _coconut_sentinel  #126 (line in Coconut source)
            return pointEnvelope(p)  #126 (line in Coconut source)
        if _coconut.isinstance(x, TransInv):  #127 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #127 (line in Coconut source)
            return getEnvelope(_coconut_case_x_1)  #127 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(T.Mapping, _coconut.typing.cast(T.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #128 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #128 (line in Coconut source)
            _coconut_case_xs_0 = _coconut_sentinel  #128 (line in Coconut source)
            return getEnvelope([*_coconut_case_xs_0.values(),])  #128 (line in Coconut source)
        _coconut_case_xs_1 = _coconut_sentinel  #129 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_xs_1, (list, set, frozenset)) or _is_plain_tuple(_coconut_case_xs_1):  #129 (line in Coconut source)
            return reduce(lambda x, y: x.__mappend__(y), map(getEnvelope, _coconut_case_xs_1), emptyEnvelope)  #130 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #131 (line in Coconut source)
        return noInstance("Enveloped", _coconut_case_x_2)  #131 (line in Coconut source)


else:  #120 (line in Coconut source)
    @_coconut_tco  #120 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Envelope'})  #120 (line in Coconut source)
    def getEnvelope(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #120 (line in Coconut source)
        """
    getEnvelope :: Enveloped a => a -> Envelope (V a) (N a)
    """  #120 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #120 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #120 (line in Coconut source)
        while True:  #120 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #120 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #120 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #120 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #120 (line in Coconut source)
            if not _coconut_match_check_0:  #125 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #125 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #125 (line in Coconut source)
                    if (defines)(_coconut_match_temp_0, "__getEnvelope__"):  #125 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_0  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_0 = True  #125 (line in Coconut source)
                if _coconut_match_check_0:  #125 (line in Coconut source)
                    x = _coconut_match_set_name_x  #125 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__getEnvelope__"))()  #125 (line in Coconut source)

            if not _coconut_match_check_0:  #126 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #126 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #126 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, Point if TYPE_CHECKING or _coconut_type(Point) is _coconut_type else _coconut_checkable(Point)):  #126 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_1  #126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #126 (line in Coconut source)
                            _coconut_match_check_0 = True  #126 (line in Coconut source)
                if _coconut_match_check_0:  #126 (line in Coconut source)
                    p = _coconut_match_set_name_p  #126 (line in Coconut source)

                    return _coconut_tail_call_of(pointEnvelope)(p)  #126 (line in Coconut source)

            if not _coconut_match_check_0:  #127 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #127 (line in Coconut source)
                if _coconut_match_args_len == 1:  #127 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #127 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, TransInv if TYPE_CHECKING or _coconut_type(TransInv) is _coconut_type else _coconut_checkable(TransInv)):  #127 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, TransInv, 'TransInv', 1)  # type: _coconut_matched_fields  #127 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #127 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_3[0]  #127 (line in Coconut source)
                            if not _coconut_match_kwargs:  #127 (line in Coconut source)
                                _coconut_match_check_0 = True  #127 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #127 (line in Coconut source)
                            _coconut_match_check_0 = None  #127 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_2, TransInv, 'TransInv', 1, ())  #127 (line in Coconut source)
                if _coconut_match_check_0:  #127 (line in Coconut source)
                    x = _coconut_match_set_name_x  #127 (line in Coconut source)

                    try:  #127 (line in Coconut source)
                        _coconut_tre_check_0 = getEnvelope is _coconut_recursive_func_0  #127 (line in Coconut source)
                    except _coconut.NameError:  #127 (line in Coconut source)
                        _coconut_tre_check_0 = False  #127 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #127 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x)  #127 (line in Coconut source)
                        continue  #127 (line in Coconut source)
                    else:  #127 (line in Coconut source)
                        return _coconut_tail_call_of(getEnvelope)(x)  #127 (line in Coconut source)


            if not _coconut_match_check_0:  #128 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #128 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #128 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_4, T.Mapping):  #128 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_4  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_0 = True  #128 (line in Coconut source)
                if _coconut_match_check_0:  #128 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #128 (line in Coconut source)

                    try:  #128 (line in Coconut source)
                        _coconut_tre_check_0 = getEnvelope is _coconut_recursive_func_0  #128 (line in Coconut source)
                    except _coconut.NameError:  #128 (line in Coconut source)
                        _coconut_tre_check_0 = False  #128 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #128 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0([*xs.values(),])  #128 (line in Coconut source)
                        continue  #128 (line in Coconut source)
                    else:  #128 (line in Coconut source)
                        return _coconut_tail_call_of(getEnvelope)([*xs.values(),])  #128 (line in Coconut source)


            if not _coconut_match_check_0:  #129 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #129 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #129 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_5  #129 (line in Coconut source)
                    if not _coconut_match_kwargs:  #129 (line in Coconut source)
                        _coconut_match_check_0 = True  #129 (line in Coconut source)
                if _coconut_match_check_0:  #129 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #129 (line in Coconut source)
                    if (_coconut.isinstance)(xs, (list, set, frozenset)) or _is_plain_tuple(xs):  #129 (line in Coconut source)

                        return reduce(lambda x, y: x.__mappend__(y), map(getEnvelope, xs), emptyEnvelope)  #130 (line in Coconut source)
                    else:  #129 (line in Coconut source)
                        _coconut_match_check_0 = False  #129 (line in Coconut source)

            if not _coconut_match_check_0:  #131 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #131 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #131 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #131 (line in Coconut source)
                    if not _coconut_match_kwargs:  #131 (line in Coconut source)
                        _coconut_match_check_0 = True  #131 (line in Coconut source)
                if _coconut_match_check_0:  #131 (line in Coconut source)
                    x = _coconut_match_set_name_x  #131 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("Enveloped", x)  #131 (line in Coconut source)



            if not _coconut_match_check_0:  #120 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def getEnvelope', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #120 (line in Coconut source)
            return None  #120 (line in Coconut source)

    _coconut_recursive_func_0 = getEnvelope  #120 (line in Coconut source)



@_coconut_tco  #134 (line in Coconut source)
def envelopeVMay(v: Vector, x: T.Any) -> Maybe[Vector]:  #134 (line in Coconut source)
    """
    envelopeVMay :: Enveloped a => v n -> a -> Maybe (v n)
    -- the vector in the direction of v to the edge of the envelope
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda func: v * func(v),  #139 (line in Coconut source)
        (appEnvelope)(  #141 (line in Coconut source)
        getEnvelope(x)))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(envelopeVMay)  #134 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def envelopeV(v: Vector, x: T.Any) -> Vector:  #146 (line in Coconut source)
    """
    envelopeV :: Enveloped a => v n -> a -> v n
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(fromMaybe)(V2(0, 0), envelopeVMay(v, x))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(envelopeV)  #146 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def envelopePMay(v: Vector, x: T.Any) -> Maybe[Point]:  #153 (line in Coconut source)
    """
    envelopePMay :: Enveloped a => v n -> a -> Maybe (Point v n)
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(P, envelopeVMay(v, x))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(envelopePMay)  #153 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def envelopeP(v: Vector, x: T.Any) -> Point:  #160 (line in Coconut source)
    """
    envelopeP :: Enveloped a => v n -> a -> Point v n
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(P)(envelopeV(v, x))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(envelopeP)  #160 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def envelopeSMay(v: Vector, x: T.Any) -> Maybe[float]:  #167 (line in Coconut source)
    """
    envelopeSMay :: Enveloped a => v n -> a -> Maybe n
    -- how far it is to the edge of the envelope
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda func: func(v) * _math.hypot(v.x, v.y),  #172 (line in Coconut source)
        (appEnvelope)(  #174 (line in Coconut source)
        getEnvelope(x)))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(envelopeSMay)  #167 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def envelopeS(v: Vector, x: T.Any) -> float:  #179 (line in Coconut source)
    """
    envelopeS :: Enveloped a => v n -> a -> n
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(fromMaybe)(0, envelopeSMay(v, x))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(envelopeS)  #179 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def extent(v: Vector, x: T.Any) -> Maybe[(_coconut.typing.Tuple[float, float])]:  #186 (line in Coconut source)
    """
    extent :: Enveloped a => v n -> a -> Maybe (n, n)
    -- how many times v it is to the near side, and to the far side
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda func: (-func(-v), func(v)),  #191 (line in Coconut source)
        (appEnvelope)(  #193 (line in Coconut source)
        getEnvelope(x)))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extent)  #186 (line in Coconut source)


def diameter(v: Vector, x: T.Any) -> float:  #198 (line in Coconut source)
    """
    diameter :: Enveloped a => v n -> a -> n
    -- how large something is in the direction of v
    """  #202 (line in Coconut source)
    lo, hi = fromMaybe((0, 0), extent(v, x))  #203 (line in Coconut source)
    return (hi - lo) * _math.hypot(v.x, v.y)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diameter)  #198 (line in Coconut source)


def radius(v: Vector, x: T.Any) -> float:  #207 (line in Coconut source)
    """
    radius :: Enveloped a => v n -> a -> n
    """  #210 (line in Coconut source)
    return diameter(v, x) / 2  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(radius)  #207 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def size(x: T.Any) -> Vector:  #214 (line in Coconut source)
    """
    size :: Enveloped a => a -> v n
    -- how wide and how high something is
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(V2)(diameter(V2(1, 0), x), diameter(V2(0, 1), x))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #214 (line in Coconut source)


__all__ = [  #222 (line in Coconut source)
    "Envelope",  #223 (line in Coconut source)
    "emptyEnvelope",  #224 (line in Coconut source)
    "appEnvelope",  #225 (line in Coconut source)
    "mkEnvelope",  #226 (line in Coconut source)
    "onEnvelope",  #227 (line in Coconut source)
    "pointEnvelope",  #228 (line in Coconut source)
    "pointsEnvelope",  #229 (line in Coconut source)
    "getEnvelope",  #230 (line in Coconut source)
    "envelopeVMay",  #231 (line in Coconut source)
    "envelopeV",  #232 (line in Coconut source)
    "envelopePMay",  #233 (line in Coconut source)
    "envelopeP",  #234 (line in Coconut source)
    "envelopeSMay",  #235 (line in Coconut source)
    "envelopeS",  #236 (line in Coconut source)
    "extent",  #237 (line in Coconut source)
    "diameter",  #238 (line in Coconut source)
    "radius",  #239 (line in Coconut source)
    "size"]  #240 (line in Coconut source)
