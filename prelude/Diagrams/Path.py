#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbf72f5eb

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/Diagrams/Path.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.Path (the diagrams-lib package): any number of trails, each with a
place.

A <> of paths has the trails of both. Anything that's made of trails can be
turned into one with toPath, even a diagram; and the functions here that take
a path do that by themselves.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #10 (line in Coconut source)

from prelude.base.classes import _is_plain_tuple  #12 (line in Coconut source)
from prelude.base.instances import defines  #13 (line in Coconut source)
from prelude.base.instances import instance  #13 (line in Coconut source)
from prelude.base.instances import method  #13 (line in Coconut source)
from prelude.base.instances import noInstance  #13 (line in Coconut source)
from prelude.Control.Lens.Iso import iso  #14 (line in Coconut source)
from prelude.Data.Tree.DUAL import flatten  #15 (line in Coconut source)
from prelude.Diagrams.Core.Envelope import Envelope  #16 (line in Coconut source)
from prelude.Diagrams.Core.HasOrigin import moveOriginTo  #17 (line in Coconut source)
from prelude.Diagrams.Core.Points import origin  #18 (line in Coconut source)
from prelude.Diagrams.Core.Trace import Trace  #19 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Transformation  #20 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Vector  #20 (line in Coconut source)
from prelude.Diagrams.Core.Transform import scaling  #20 (line in Coconut source)
from prelude.Diagrams.Core.Transform import transform  #20 (line in Coconut source)
from prelude.Diagrams.Core.Transform import translation  #20 (line in Coconut source)
from prelude.Diagrams.Core.Types import DelayedLeaf  #21 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #21 (line in Coconut source)
from prelude.Diagrams.Core.Types import _down  #21 (line in Coconut source)
from prelude.Diagrams.Located import Located  #22 (line in Coconut source)
from prelude.Diagrams.Located import at  #22 (line in Coconut source)
from prelude.Diagrams.Points import centroid  #23 (line in Coconut source)
from prelude.Diagrams.Segment import Cubic  #24 (line in Coconut source)
from prelude.Diagrams.Segment import FCubic  #24 (line in Coconut source)
from prelude.Diagrams.Segment import FixedSegment  #24 (line in Coconut source)
from prelude.Diagrams.Segment import FLinear  #24 (line in Coconut source)
from prelude.Diagrams.Segment import Linear  #24 (line in Coconut source)
from prelude.Diagrams.Segment import Segment  #24 (line in Coconut source)
from prelude.Diagrams.Segment import fromFixedSeg  #24 (line in Coconut source)
from prelude.Diagrams.Trail import Line  #25 (line in Coconut source)
from prelude.Diagrams.Trail import Loop  #25 (line in Coconut source)
from prelude.Diagrams.Trail import Trail  #25 (line in Coconut source)
from prelude.Diagrams.Trail import emptyTrail  #25 (line in Coconut source)
from prelude.Diagrams.Trail import fixTrail  #25 (line in Coconut source)
from prelude.Diagrams.Trail import reverseLocTrail  #25 (line in Coconut source)
from prelude.Diagrams.Trail import toLocTrail  #25 (line in Coconut source)
from prelude.Diagrams.Trail import trailFromSegments  #25 (line in Coconut source)
from prelude.Diagrams.Trail import trailLocSegments  #25 (line in Coconut source)
from prelude.Diagrams.Trail import trailOffset  #25 (line in Coconut source)
from prelude.Diagrams.Trail import trailPoints  #25 (line in Coconut source)
from prelude.Diagrams.Trail import trailVertices  #25 (line in Coconut source)
from prelude.Diagrams.Trail import trailVertices_  #25 (line in Coconut source)
from prelude.Linear.Affine import Point  #40 (line in Coconut source)


class Path(_coconut.typing.NamedTuple("Path", [("trails", 'T.Tuple[Located[Trail], ...]')])):  #43 (line in Coconut source)
    """
    newtype Path v n = Path [Located (Trail v n)]
    """  #46 (line in Coconut source)

    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('trails',)  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        trails: T.Tuple[Located[Trail], ...]  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (trails,) = _coconut.data_field_getters(1)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)

    def __mappend__(self, other: Path) -> Path:  #48 (line in Coconut source)
        return Path(self.trails + other.trails)  #48 (line in Coconut source)


    @staticmethod  #50 (line in Coconut source)
    def __mempty__() -> Path:  #51 (line in Coconut source)
        return Path(())  #51 (line in Coconut source)


    def __moveOriginTo__(self, o: Point) -> Path:  #53 (line in Coconut source)
        return Path(tuple((moveOriginTo(o, t) for t in self.trails)))  #53 (line in Coconut source)


    def __transform__(self, t: Transformation) -> Path:  #55 (line in Coconut source)
        return Path(tuple((x.__transform__(t) for x in self.trails)))  #55 (line in Coconut source)


    @_coconut_tco  #57 (line in Coconut source)
    def __getEnvelope__(self) -> Envelope:  #57 (line in Coconut source)
        return _coconut_tail_call_of(Envelope)(tuple((reach for t in self.trails for reach in t.__getEnvelope__().reaches)))  #58 (line in Coconut source)


    @_coconut_tco  #60 (line in Coconut source)
    def __getTrace__(self) -> Trace:  #60 (line in Coconut source)
        return _coconut_tail_call_of(Trace)(tuple((hits for t in self.trails for x in fixTrail(t) for hits in x.__getTrace__().hits)))  #61 (line in Coconut source)


    def __toPath__(self) -> Path:  #63 (line in Coconut source)
        return self  #63 (line in Coconut source)


    @_coconut_tco  #65 (line in Coconut source)
    def __toLocTrail__(self) -> Located[Trail]:  #65 (line in Coconut source)
        """Its only trail."""  #66 (line in Coconut source)
        if len(self.trails) > 1:  #67 (line in Coconut source)
            raise ValueError(f"there are {len(self.trails)} trails here, so pathTrails should be used for all of them")  #68 (line in Coconut source)
        if self.trails:  #69 (line in Coconut source)
            return self.trails[0]  #69 (line in Coconut source)
        return _coconut_tail_call_of(at)(emptyTrail, origin)  #69 (line in Coconut source)


#: _Path :: Iso' (Path v n) [Located (Trail v n)]

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('trails',))  #69 (line in Coconut source)

_Path = iso(lambda p: list(p.trails), lambda ts: Path(tuple(ts)))  #73 (line in Coconut source)


if TYPE_CHECKING:  #76 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    def toPath(x: T.Any) -> Path:  #76 (line in Coconut source)
        """
    toPath :: ToPath t => t -> Path (V t) (N t)
    -- from trails, segments (both located or not), lists of them, and
    --  diagrams, of which it's everything that's been stroked
    """  #76 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Located, 'Located', 2)  # type: _coconut_matched_fields  #84 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Located, 'Located', 2)  # type: _coconut_matched_fields  #85 (line in Coconut source)
        _coconut_case_item_0 = x  #83 (line in Coconut source)
        if _coconut.bool():  #83 (line in Coconut source)
            _coconut_case_x_0 = _coconut_sentinel  #83 (line in Coconut source)
            return method(_coconut_case_x_0, "__toPath__")()  #83 (line in Coconut source)
        _coconut_case_item_1 = x  #84 (line in Coconut source)
        if _coconut.bool():  #84 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Located)  #84 (line in Coconut source)
            _coconut_case_p_0 = _coconut.fields_of(Located)(_coconut_case_item_1)[0]  #84 (line in Coconut source)
            _coconut_case_x_1 = _coconut.fields_of(Located)(_coconut_case_item_1)[1]  #84 (line in Coconut source)
            if (isinstance)(_coconut_case_x_1, (Linear, Cubic)):  #84 (line in Coconut source)
                return Path((at(trailFromSegments([_coconut_case_x_1,]), _coconut_case_p_0),))  #84 (line in Coconut source)
        _coconut_case_item_2 = x  #85 (line in Coconut source)
        if _coconut.bool():  #85 (line in Coconut source)
            _coconut_case_xs_0 = _coconut_sentinel  #85 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Located)  #85 (line in Coconut source)
            _coconut_case_p_1 = _coconut.fields_of(Located)(_coconut_case_item_2)[0]  #85 (line in Coconut source)
            if (isinstance)(_coconut_case_xs_0, list):  #85 (line in Coconut source)
                return Path((at(trailFromSegments(_coconut_case_xs_0), _coconut_case_p_1),))  #85 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #86 (line in Coconut source)
        if (isinstance)(_coconut_case_x_2, (Located, Line, Loop)):  #86 (line in Coconut source)
            return Path((toLocTrail(_coconut_case_x_2),))  #86 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #87 (line in Coconut source)
        if (isinstance)(_coconut_case_x_3, (FLinear, FCubic)):  #87 (line in Coconut source)
            return toPath(fromFixedSeg(_coconut_case_x_3))  #87 (line in Coconut source)
        _coconut_case_xs_1 = _coconut_sentinel  #88 (line in Coconut source)
        if (isinstance)(_coconut_case_xs_1, list) or _is_plain_tuple(_coconut_case_xs_1):  #88 (line in Coconut source)
            return Path(tuple((trail for x in _coconut_case_xs_1 for trail in toPath(x).trails)))  #89 (line in Coconut source)
        _coconut_case_x_4 = _coconut_sentinel  #90 (line in Coconut source)
        return noInstance("ToPath", _coconut_case_x_4)  #90 (line in Coconut source)


else:  #76 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Path'})  #81 (line in Coconut source)
    def toPath(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #76 (line in Coconut source)
        """
    toPath :: ToPath t => t -> Path (V t) (N t)
    -- from trails, segments (both located or not), lists of them, and
    --  diagrams, of which it's everything that's been stroked
    """  #76 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #76 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #76 (line in Coconut source)
        while True:  #76 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #76 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #76 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #76 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #76 (line in Coconut source)
            if not _coconut_match_check_0:  #83 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #83 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #83 (line in Coconut source)
                    if (defines)(_coconut_match_temp_0, "__toPath__"):  #83 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_0  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_0 = True  #83 (line in Coconut source)
                if _coconut_match_check_0:  #83 (line in Coconut source)
                    x = _coconut_match_set_name_x  #83 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__toPath__"))()  #83 (line in Coconut source)

            if not _coconut_match_check_0:  #84 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #84 (line in Coconut source)
                if _coconut_match_args_len == 1:  #84 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #84 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, Located):  #84 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Located, 'Located', 2)  # type: _coconut_matched_fields  #84 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #84 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_2[0]  #84 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[1]  #84 (line in Coconut source)
                            if not _coconut_match_kwargs:  #84 (line in Coconut source)
                                _coconut_match_check_0 = True  #84 (line in Coconut source)
                if _coconut_match_check_0:  #84 (line in Coconut source)
                    p = _coconut_match_set_name_p  #84 (line in Coconut source)
                    x = _coconut_match_set_name_x  #84 (line in Coconut source)
                    if (isinstance)(x, (Linear, Cubic)):  #84 (line in Coconut source)

                        return Path((at(trailFromSegments([x,]), p),))  #84 (line in Coconut source)
                    else:  #84 (line in Coconut source)
                        _coconut_match_check_0 = False  #84 (line in Coconut source)

            if not _coconut_match_check_0:  #85 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #85 (line in Coconut source)
                if _coconut_match_args_len == 1:  #85 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #85 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Located):  #85 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Located, 'Located', 2)  # type: _coconut_matched_fields  #85 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #85 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_4[0]  #85 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_4[1]  #85 (line in Coconut source)
                            if not _coconut_match_kwargs:  #85 (line in Coconut source)
                                _coconut_match_check_0 = True  #85 (line in Coconut source)
                if _coconut_match_check_0:  #85 (line in Coconut source)
                    p = _coconut_match_set_name_p  #85 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #85 (line in Coconut source)
                    if (isinstance)(xs, list):  #85 (line in Coconut source)

                        return Path((at(trailFromSegments(xs), p),))  #85 (line in Coconut source)
                    else:  #85 (line in Coconut source)
                        _coconut_match_check_0 = False  #85 (line in Coconut source)

            if not _coconut_match_check_0:  #86 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #86 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #86 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #86 (line in Coconut source)
                    if not _coconut_match_kwargs:  #86 (line in Coconut source)
                        _coconut_match_check_0 = True  #86 (line in Coconut source)
                if _coconut_match_check_0:  #86 (line in Coconut source)
                    x = _coconut_match_set_name_x  #86 (line in Coconut source)
                    if (isinstance)(x, (Located, Line, Loop)):  #86 (line in Coconut source)

                        return Path((toLocTrail(x),))  #86 (line in Coconut source)
                    else:  #86 (line in Coconut source)
                        _coconut_match_check_0 = False  #86 (line in Coconut source)

            if not _coconut_match_check_0:  #87 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #87 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #87 (line in Coconut source)
                    if not _coconut_match_kwargs:  #87 (line in Coconut source)
                        _coconut_match_check_0 = True  #87 (line in Coconut source)
                if _coconut_match_check_0:  #87 (line in Coconut source)
                    x = _coconut_match_set_name_x  #87 (line in Coconut source)
                    if (isinstance)(x, (FLinear, FCubic)):  #87 (line in Coconut source)

                        try:  #87 (line in Coconut source)
                            _coconut_tre_check_0 = toPath is _coconut_recursive_func_0  #87 (line in Coconut source)
                        except _coconut.NameError:  #87 (line in Coconut source)
                            _coconut_tre_check_0 = False  #87 (line in Coconut source)
                        if _coconut_tre_check_0:  #87 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(fromFixedSeg(x))  #87 (line in Coconut source)
                            continue  #87 (line in Coconut source)
                        else:  #87 (line in Coconut source)
                            return _coconut_tail_call_of(toPath)(fromFixedSeg(x))  #87 (line in Coconut source)

                    else:  #87 (line in Coconut source)
                        _coconut_match_check_0 = False  #87 (line in Coconut source)

            if not _coconut_match_check_0:  #88 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #88 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #88 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_7  #88 (line in Coconut source)
                    if not _coconut_match_kwargs:  #88 (line in Coconut source)
                        _coconut_match_check_0 = True  #88 (line in Coconut source)
                if _coconut_match_check_0:  #88 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #88 (line in Coconut source)
                    if (isinstance)(xs, list) or _is_plain_tuple(xs):  #88 (line in Coconut source)

                        return Path(tuple((trail for x in xs for trail in toPath(x).trails)))  #89 (line in Coconut source)
                    else:  #88 (line in Coconut source)
                        _coconut_match_check_0 = False  #88 (line in Coconut source)

            if not _coconut_match_check_0:  #90 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #90 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #90 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8  #90 (line in Coconut source)
                    if not _coconut_match_kwargs:  #90 (line in Coconut source)
                        _coconut_match_check_0 = True  #90 (line in Coconut source)
                if _coconut_match_check_0:  #90 (line in Coconut source)
                    x = _coconut_match_set_name_x  #90 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("ToPath", x)  #90 (line in Coconut source)



            if _coconut_match_check_0 is False:  #76 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toPath:', _coconut_match_args, _coconut_match_kwargs)  #76 (line in Coconut source)
            return None  #76 (line in Coconut source)

    _coconut_recursive_func_0 = toPath  #76 (line in Coconut source)



def _drawn_path(d: QDiagram) -> Path:  #93 (line in Coconut source)
    """All of the paths in a diagram, with the ones on top first."""  #94 (line in Coconut source)
    return Path(tuple(  #95 (line in Coconut source)
        (trail  #96 (line in Coconut source)
        for x, done in reversed(flatten(d.tree))  #97 (line in Coconut source)
        for trail in (  #98 (line in Coconut source)
            transform(_down(done).transformation, x).trails if (isinstance)(x, Path)  #99 (line in Coconut source)
            else _drawn_path(x.make(_down(done), 1, 1)).trails if (isinstance)(x, DelayedLeaf)  #100 (line in Coconut source)
            else ()))))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drawn_path)  #93 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def _drawn_trail(d: T.Any) -> Located[Trail]:  #106 (line in Coconut source)
    return _coconut_tail_call_of(_drawn_path(d).__toLocTrail__)()  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drawn_trail)  #106 (line in Coconut source)


@instance(QDiagram)  #109 (line in Coconut source)
class _DiagramPath():  #110 (line in Coconut source)
    """A diagram as a path, or the only trail of one."""  #111 (line in Coconut source)

    @_coconut_tco  #113 (line in Coconut source)
    def __toPath__(self) -> Path:  #113 (line in Coconut source)
        return _coconut_tail_call_of(_drawn_path)(T.cast(QDiagram, self))  #113 (line in Coconut source)


    @_coconut_tco  #115 (line in Coconut source)
    def __toLocTrail__(self) -> Located[Trail]:  #115 (line in Coconut source)
        return _coconut_tail_call_of(_drawn_trail)(self)  #115 (line in Coconut source)

# what's along that trail, which Haskell's circle(1) would be if that's what was asked for:


    @_coconut_tco  #119 (line in Coconut source)
    def __atParam__(self, t: float) -> Point:  #119 (line in Coconut source)
        return _coconut_tail_call_of(_drawn_trail(self).__atParam__)(t)  #119 (line in Coconut source)


    @_coconut_tco  #121 (line in Coconut source)
    def __atStart__(self) -> Point:  #121 (line in Coconut source)
        return _coconut_tail_call_of(_drawn_trail(self).__atStart__)()  #121 (line in Coconut source)


    @_coconut_tco  #123 (line in Coconut source)
    def __atEnd__(self) -> Point:  #123 (line in Coconut source)
        return _coconut_tail_call_of(_drawn_trail(self).__atEnd__)()  #123 (line in Coconut source)


    @_coconut_tco  #125 (line in Coconut source)
    def __splitAtParam__(self, t: float) -> (_coconut.typing.Tuple[Located[Trail], Located[Trail]]):  #125 (line in Coconut source)
        return _coconut_tail_call_of(_drawn_trail(self).__splitAtParam__)(t)  #125 (line in Coconut source)


    @_coconut_tco  #127 (line in Coconut source)
    def __section__(self, t1: float, t2: float) -> Located[Trail]:  #127 (line in Coconut source)
        return _coconut_tail_call_of(_drawn_trail(self).__section__)(t1, t2)  #127 (line in Coconut source)


    @_coconut_tco  #129 (line in Coconut source)
    def __reverseDomain__(self) -> Located[Trail]:  #129 (line in Coconut source)
        return _coconut_tail_call_of(_drawn_trail(self).__reverseDomain__)()  #129 (line in Coconut source)


    @_coconut_tco  #131 (line in Coconut source)
    def __arcLengthBounded__(self, eps: float) -> (_coconut.typing.Tuple[float, float]):  #131 (line in Coconut source)
        return _coconut_tail_call_of(_drawn_trail(self).__arcLengthBounded__)(eps)  #131 (line in Coconut source)


    @_coconut_tco  #133 (line in Coconut source)
    def __arcLengthToParam__(self, eps: float, length: float) -> float:  #133 (line in Coconut source)
        return _coconut_tail_call_of(_drawn_trail(self).__arcLengthToParam__)(eps, length)  #134 (line in Coconut source)


    @_coconut_tco  #136 (line in Coconut source)
    def __tangentAtParam__(self, t: float) -> Vector:  #136 (line in Coconut source)
        return _coconut_tail_call_of(_drawn_trail(self).__tangentAtParam__)(t)  #136 (line in Coconut source)


    @_coconut_tco  #138 (line in Coconut source)
    def __tangentAtStart__(self) -> Vector:  #138 (line in Coconut source)
        return _coconut_tail_call_of(_drawn_trail(self).__tangentAtStart__)()  #138 (line in Coconut source)


    @_coconut_tco  #140 (line in Coconut source)
    def __tangentAtEnd__(self) -> Vector:  #140 (line in Coconut source)
        return _coconut_tail_call_of(_drawn_trail(self).__tangentAtEnd__)()  #140 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #140 (line in Coconut source)

def pathTrails(path: T.Any) -> T.List[Located[Trail]]:  #143 (line in Coconut source)
    """
    pathTrails :: Path v n -> [Located (Trail v n)]
    """  #146 (line in Coconut source)
    return list(toPath(path).trails)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathTrails)  #143 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def pathFromTrail(trail: T.Any) -> Path:  #150 (line in Coconut source)
    """
    pathFromTrail :: Trail v n -> Path v n
    -- from the origin
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(toPath)(trail)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathFromTrail)  #150 (line in Coconut source)


def pathFromTrailAt(trail: Trail, p: Point) -> Path:  #158 (line in Coconut source)
    """
    pathFromTrailAt :: Trail v n -> Point v n -> Path v n
    """  #161 (line in Coconut source)
    return Path((at(trail, p),))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathFromTrailAt)  #158 (line in Coconut source)


def pathFromLocTrail(trail: T.Any) -> Path:  #165 (line in Coconut source)
    """
    pathFromLocTrail :: Located (Trail v n) -> Path v n
    """  #168 (line in Coconut source)
    return Path((toLocTrail(trail),))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathFromLocTrail)  #165 (line in Coconut source)


def pathVertices_(tolerance: float, path: T.Any) -> T.List[T.List[Point]]:  #172 (line in Coconut source)
    """
    pathVertices' :: n -> Path v n -> [[Point v n]]
    """  #175 (line in Coconut source)
    return (list)(map(_coconut_partial(trailVertices_, tolerance), pathTrails(path)))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathVertices_)  #172 (line in Coconut source)


def pathVertices(path: T.Any) -> T.List[T.List[Point]]:  #179 (line in Coconut source)
    """
    pathVertices :: Path v n -> [[Point v n]]
    -- each trail's
    """  #183 (line in Coconut source)
    return (list)(map(trailVertices, pathTrails(path)))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathVertices)  #179 (line in Coconut source)


def pathPoints(path: T.Any) -> T.List[T.List[Point]]:  #187 (line in Coconut source)
    """
    pathPoints :: Path v n -> [[Point v n]]
    """  #190 (line in Coconut source)
    return (list)(map(trailPoints, pathTrails(path)))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathPoints)  #187 (line in Coconut source)


def pathOffsets(path: T.Any) -> T.List[T.Any]:  #194 (line in Coconut source)
    """
    pathOffsets :: Path v n -> [v n]
    """  #197 (line in Coconut source)
    return (list)(map(trailOffset, pathTrails(path)))  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathOffsets)  #194 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def pathCentroid(path: T.Any) -> Point:  #201 (line in Coconut source)
    """
    pathCentroid :: Path v n -> Point v n
    -- the average of all of its vertices
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(centroid)((p for ps in pathVertices(path) for p in ps))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathCentroid)  #201 (line in Coconut source)


def pathLocSegments(path: T.Any) -> T.List[T.List[Located[Segment]]]:  #209 (line in Coconut source)
    """
    pathLocSegments :: Path v n -> [[Located (Segment Closed v n)]]
    """  #212 (line in Coconut source)
    return (list)(map(trailLocSegments, pathTrails(path)))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathLocSegments)  #209 (line in Coconut source)


def fixPath(path: T.Any) -> T.List[T.List[FixedSegment]]:  #216 (line in Coconut source)
    """
    fixPath :: Path v n -> [[FixedSegment v n]]
    """  #219 (line in Coconut source)
    return (list)(map(fixTrail, pathTrails(path)))  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fixPath)  #216 (line in Coconut source)


def partitionPath(func: _coconut.typing.Callable[[Located[Trail]], bool], path: T.Any) -> (_coconut.typing.Tuple[Path, Path]):  #223 (line in Coconut source)
    """
    partitionPath :: (Located (Trail v n) -> Bool) -> Path v n -> (Path v n, Path v n)
    -- the trails that func is true of, and the others
    """  #227 (line in Coconut source)
    trails = pathTrails(path)  #228 (line in Coconut source)
    return (Path(tuple((t for t in trails if func(t)))), Path(tuple((t for t in trails if not func(t)))))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionPath)  #223 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def scalePath(s: float, path: T.Any) -> Path:  #232 (line in Coconut source)
    """
    scalePath :: n -> Path v n -> Path v n
    -- without moving its centroid
    """  #236 (line in Coconut source)
    p = toPath(path)  #237 (line in Coconut source)
    middle = pathCentroid(p).unP  #238 (line in Coconut source)
    return _coconut_tail_call_of(p.__transform__)(translation(middle).__mappend__(scaling(s)).__mappend__(translation(-middle)))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scalePath)  #232 (line in Coconut source)


def reversePath(path: T.Any) -> Path:  #242 (line in Coconut source)
    """
    reversePath :: Path v n -> Path v n
    -- with each of its trails going the other way
    """  #246 (line in Coconut source)
    return Path(tuple(map(reverseLocTrail, pathTrails(path))))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reversePath)  #242 (line in Coconut source)


__all__ = [  #250 (line in Coconut source)
    "Path",  #251 (line in Coconut source)
    "_Path",  #252 (line in Coconut source)
    "toPath",  #253 (line in Coconut source)
    "pathTrails",  #254 (line in Coconut source)
    "pathFromTrail",  #255 (line in Coconut source)
    "pathFromTrailAt",  #256 (line in Coconut source)
    "pathFromLocTrail",  #257 (line in Coconut source)
    "pathVertices_",  #258 (line in Coconut source)
    "pathVertices",  #259 (line in Coconut source)
    "pathPoints",  #260 (line in Coconut source)
    "pathOffsets",  #261 (line in Coconut source)
    "pathCentroid",  #262 (line in Coconut source)
    "pathLocSegments",  #263 (line in Coconut source)
    "fixPath",  #264 (line in Coconut source)
    "partitionPath",  #265 (line in Coconut source)
    "scalePath",  #266 (line in Coconut source)
    "reversePath"]  #267 (line in Coconut source)
