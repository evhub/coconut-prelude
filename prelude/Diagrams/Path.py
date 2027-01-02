#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6764f9ff

# Compiled with Coconut version 3.4.0-post_dev144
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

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
from prelude.Diagrams.Core.Types import DelayedLeaf  #27 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #27 (line in Coconut source)
from prelude.Diagrams.Core.Types import _down  #27 (line in Coconut source)
from prelude.Diagrams.Located import Located  #28 (line in Coconut source)
from prelude.Diagrams.Located import at  #28 (line in Coconut source)
from prelude.Diagrams.Points import centroid  #29 (line in Coconut source)
from prelude.Diagrams.Segment import Cubic  #30 (line in Coconut source)
from prelude.Diagrams.Segment import FCubic  #30 (line in Coconut source)
from prelude.Diagrams.Segment import FixedSegment  #30 (line in Coconut source)
from prelude.Diagrams.Segment import FLinear  #30 (line in Coconut source)
from prelude.Diagrams.Segment import Linear  #30 (line in Coconut source)
from prelude.Diagrams.Segment import Segment  #30 (line in Coconut source)
from prelude.Diagrams.Segment import fromFixedSeg  #30 (line in Coconut source)
from prelude.Diagrams.Trail import Line  #39 (line in Coconut source)
from prelude.Diagrams.Trail import Loop  #39 (line in Coconut source)
from prelude.Diagrams.Trail import Trail  #39 (line in Coconut source)
from prelude.Diagrams.Trail import emptyTrail  #39 (line in Coconut source)
from prelude.Diagrams.Trail import fixTrail  #39 (line in Coconut source)
from prelude.Diagrams.Trail import reverseLocTrail  #39 (line in Coconut source)
from prelude.Diagrams.Trail import toLocTrail  #39 (line in Coconut source)
from prelude.Diagrams.Trail import trailFromSegments  #39 (line in Coconut source)
from prelude.Diagrams.Trail import trailLocSegments  #39 (line in Coconut source)
from prelude.Diagrams.Trail import trailOffset  #39 (line in Coconut source)
from prelude.Diagrams.Trail import trailPoints  #39 (line in Coconut source)
from prelude.Diagrams.Trail import trailVertices  #39 (line in Coconut source)
from prelude.Diagrams.Trail import trailVertices_  #39 (line in Coconut source)
from prelude.Linear.Affine import Point  #54 (line in Coconut source)


class Path(_coconut.NamedTuple("Path", [("trails", 'T.Tuple[Located[Trail], ...]')])):  #57 (line in Coconut source)
    """
    newtype Path v n = Path [Located (Trail v n)]
    """  #60 (line in Coconut source)

    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('trails',)  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        trails: T.Tuple[Located[Trail], ...]  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (trails,) = _coconut.data_field_getters(1)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)

    def __mappend__(self, other: Path) -> Path:  #62 (line in Coconut source)
        return Path(self.trails + other.trails)  #62 (line in Coconut source)


    @staticmethod  #64 (line in Coconut source)
    def __mempty__() -> Path:  #65 (line in Coconut source)
        return Path(())  #65 (line in Coconut source)


    def __moveOriginTo__(self, o: Point) -> Path:  #67 (line in Coconut source)
        return Path(  #67 (line in Coconut source)
            tuple((moveOriginTo(o, t) for t in self.trails)))  #68 (line in Coconut source)


    def __transform__(self, t: Transformation) -> Path:  #71 (line in Coconut source)
        return Path(  #71 (line in Coconut source)
            tuple((x.__transform__(t) for x in self.trails)))  #72 (line in Coconut source)


    @_coconut_tco  #75 (line in Coconut source)
    def __getEnvelope__(self) -> Envelope:  #75 (line in Coconut source)
        return _coconut_tail_call_of(Envelope)(  #76 (line in Coconut source)
            tuple((reach for t in self.trails for reach in t.__getEnvelope__().reaches)))  #77 (line in Coconut source)


    @_coconut_tco  #80 (line in Coconut source)
    def __getTrace__(self) -> Trace:  #80 (line in Coconut source)
        return _coconut_tail_call_of(Trace)(  #81 (line in Coconut source)
            tuple(  #82 (line in Coconut source)
                (hits  #83 (line in Coconut source)
                for t in self.trails  #84 (line in Coconut source)
                for x in fixTrail(t)  #85 (line in Coconut source)
                for hits in x.__getTrace__().hits)))  #86 (line in Coconut source)


    def __toPath__(self) -> Path:  #90 (line in Coconut source)
        return self  #90 (line in Coconut source)


    @_coconut_tco  #92 (line in Coconut source)
    def __toLocTrail__(self) -> Located[Trail]:  #92 (line in Coconut source)
        """Its only trail."""  #93 (line in Coconut source)
        if len(self.trails) > 1:  #94 (line in Coconut source)
            raise ValueError(  #95 (line in Coconut source)
                f"there are {len(self.trails)} trails here, so pathTrails should be used for all of them")  #96 (line in Coconut source)
        if self.trails:  #98 (line in Coconut source)
            return self.trails[0]  #98 (line in Coconut source)
        return _coconut_tail_call_of(at)(emptyTrail, origin)  #98 (line in Coconut source)


    #: _Path :: Iso' (Path v n) [Located (Trail v n)]

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('trails',))  #98 (line in Coconut source)

_Path = iso(lambda p: list(p.trails), lambda ts: Path(tuple(ts)))  #102 (line in Coconut source)


if TYPE_CHECKING:  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    def toPath(x: T.Any) -> Path:  #105 (line in Coconut source)
        """
    toPath :: ToPath t => t -> Path (V t) (N t)
    -- from trails, segments (both located or not), lists of them, and
    --  diagrams, of which it's everything that's been stroked
    """  #105 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Located, 'Located', 2)  # type: _coconut_matched_fields  #113 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Located, 'Located', 2)  # type: _coconut_matched_fields  #117 (line in Coconut source)
        _coconut_case_item_0 = x  #112 (line in Coconut source)
        if _coconut.bool():  #112 (line in Coconut source)
            _coconut_case_x_0 = _coconut_sentinel  #112 (line in Coconut source)
            return method(_coconut_case_x_0, "__toPath__")()  #112 (line in Coconut source)
        _coconut_case_item_1 = x  #113 (line in Coconut source)
        if _coconut.bool():  #114 (line in Coconut source)
            _coconut_case_p_0 = _coconut_case_x_1 = _coconut_sentinel  #113 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Located)  #114 (line in Coconut source)
            if (isinstance)(_coconut_case_x_1, (Linear, Cubic)):  #115 (line in Coconut source)
                return Path((at(trailFromSegments([_coconut_case_x_1,]), _coconut_case_p_0),))  #116 (line in Coconut source)
        _coconut_case_item_2 = x  #117 (line in Coconut source)
        if _coconut.bool():  #117 (line in Coconut source)
            _coconut_case_p_1 = _coconut_case_xs_0 = _coconut_sentinel  #117 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Located)  #117 (line in Coconut source)
            if (_coconut.isinstance)(_coconut_case_xs_0, list):  #117 (line in Coconut source)
                return Path((at(trailFromSegments(_coconut_case_xs_0), _coconut_case_p_1),))  #117 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #118 (line in Coconut source)
        if (isinstance)(_coconut_case_x_2, (Located, Line, Loop)):  #118 (line in Coconut source)
            return Path((toLocTrail(_coconut_case_x_2),))  #118 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #119 (line in Coconut source)
        if (isinstance)(_coconut_case_x_3, (FLinear, FCubic)):  #119 (line in Coconut source)
            return toPath(fromFixedSeg(_coconut_case_x_3))  #119 (line in Coconut source)
        _coconut_case_xs_1 = _coconut_sentinel  #120 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_xs_1, list) or _is_plain_tuple(_coconut_case_xs_1):  #120 (line in Coconut source)
            return Path(tuple((trail for x in _coconut_case_xs_1 for trail in toPath(x).trails)))  #121 (line in Coconut source)
        _coconut_case_x_4 = _coconut_sentinel  #122 (line in Coconut source)
        return noInstance("ToPath", _coconut_case_x_4)  #122 (line in Coconut source)


else:  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Path'})  #105 (line in Coconut source)
    def toPath(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #105 (line in Coconut source)
        """
    toPath :: ToPath t => t -> Path (V t) (N t)
    -- from trails, segments (both located or not), lists of them, and
    --  diagrams, of which it's everything that's been stroked
    """  #105 (line in Coconut source)
        while True:  #105 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #105 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #105 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #105 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #105 (line in Coconut source)
            if not TYPE_CHECKING:  #105 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_sentinel  #105 (line in Coconut source)
            if not _coconut_match_check_0:  #112 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #112 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #112 (line in Coconut source)
                    if (defines)(_coconut_match_temp_1, "__toPath__"):  #112 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_0 = True  #112 (line in Coconut source)
                if _coconut_match_check_0:  #112 (line in Coconut source)
                    x = _coconut_match_set_name_x  #112 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__toPath__"))()  #112 (line in Coconut source)

            if not _coconut_match_check_0:  #113 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #113 (line in Coconut source)
                if _coconut_match_args_len == 1:  #113 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #113 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Located if TYPE_CHECKING or _coconut_type(  #113 (line in Coconut source)
                        Located) is _coconut_type else _coconut_checkable(Located)):  #114 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_2, Located, 'Located', 2)  # type: _coconut_matched_fields  #113 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #113 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_0[0]  #113 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_0[1]  #113 (line in Coconut source)
                            if not _coconut_match_kwargs:  #113 (line in Coconut source)
                                _coconut_match_check_0 = True  #113 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #113 (line in Coconut source)
                            _coconut_match_check_0 = None  #113 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_2, Located, 'Located', 2, ())  #113 (line in Coconut source)
                if _coconut_match_check_0:  #113 (line in Coconut source)
                    p = _coconut_match_set_name_p  #113 (line in Coconut source)
                    x = _coconut_match_set_name_x  #113 (line in Coconut source)
                    if (isinstance)(x, (Linear, Cubic)):  #115 (line in Coconut source)

                        return Path((at(trailFromSegments([x,]), p),))  #116 (line in Coconut source)
                    else:  #115 (line in Coconut source)
                        _coconut_match_check_0 = False  #113 (line in Coconut source)

            if not _coconut_match_check_0:  #117 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #117 (line in Coconut source)
                if _coconut_match_args_len == 1:  #117 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #117 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_match_temp_3 or _coconut.isinstance(_coconut_match_temp_3, Located if TYPE_CHECKING or _coconut_type(Located) is _coconut_type else _coconut_checkable(Located))):  #117 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Located, 'Located', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_3 else _coconut_match_temp_3  # type: _coconut_matched_fields  #117 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #117 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_4[0]  #117 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_4[1]  #117 (line in Coconut source)
                            if not _coconut_match_kwargs:  #117 (line in Coconut source)
                                _coconut_match_check_0 = True  #117 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #117 (line in Coconut source)
                            _coconut_match_check_0 = None  #117 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_3, Located, 'Located', 2, ())  #117 (line in Coconut source)
                if _coconut_match_check_0:  #117 (line in Coconut source)
                    p = _coconut_match_set_name_p  #117 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #117 (line in Coconut source)
                    if (_coconut.isinstance)(xs, list):  #117 (line in Coconut source)

                        return Path((at(trailFromSegments(xs), p),))  #117 (line in Coconut source)
                    else:  #117 (line in Coconut source)
                        _coconut_match_check_0 = False  #117 (line in Coconut source)

            if not _coconut_match_check_0:  #118 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #118 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #118 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #118 (line in Coconut source)
                    if not _coconut_match_kwargs:  #118 (line in Coconut source)
                        _coconut_match_check_0 = True  #118 (line in Coconut source)
                if _coconut_match_check_0:  #118 (line in Coconut source)
                    x = _coconut_match_set_name_x  #118 (line in Coconut source)
                    if (isinstance)(x, (Located, Line, Loop)):  #118 (line in Coconut source)

                        return Path((toLocTrail(x),))  #118 (line in Coconut source)
                    else:  #118 (line in Coconut source)
                        _coconut_match_check_0 = False  #118 (line in Coconut source)

            if not _coconut_match_check_0:  #119 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #119 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #119 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #119 (line in Coconut source)
                    if not _coconut_match_kwargs:  #119 (line in Coconut source)
                        _coconut_match_check_0 = True  #119 (line in Coconut source)
                if _coconut_match_check_0:  #119 (line in Coconut source)
                    x = _coconut_match_set_name_x  #119 (line in Coconut source)
                    if (isinstance)(x, (FLinear, FCubic)):  #119 (line in Coconut source)

                        try:  #119 (line in Coconut source)
                            _coconut_tre_check_0 = toPath is _coconut_recursive_func_0  #119 (line in Coconut source)
                        except _coconut.NameError:  #119 (line in Coconut source)
                            _coconut_tre_check_0 = False  #119 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #119 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (fromFixedSeg(x),), {}  #119 (line in Coconut source)
                            continue  #119 (line in Coconut source)
                        else:  #119 (line in Coconut source)
                            return _coconut_tail_call_of(toPath)(fromFixedSeg(x))  #119 (line in Coconut source)

                    else:  #119 (line in Coconut source)
                        _coconut_match_check_0 = False  #119 (line in Coconut source)

            if not _coconut_match_check_0:  #120 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #120 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #120 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_7  #120 (line in Coconut source)
                    if not _coconut_match_kwargs:  #120 (line in Coconut source)
                        _coconut_match_check_0 = True  #120 (line in Coconut source)
                if _coconut_match_check_0:  #120 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #120 (line in Coconut source)
                    if (_coconut.isinstance)(xs, list) or _is_plain_tuple(xs):  #120 (line in Coconut source)

                        return Path(tuple((trail for x in xs for trail in toPath(x).trails)))  #121 (line in Coconut source)
                    else:  #120 (line in Coconut source)
                        _coconut_match_check_0 = False  #120 (line in Coconut source)

            if not _coconut_match_check_0:  #122 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #122 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #122 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8  #122 (line in Coconut source)
                    if not _coconut_match_kwargs:  #122 (line in Coconut source)
                        _coconut_match_check_0 = True  #122 (line in Coconut source)
                if _coconut_match_check_0:  #122 (line in Coconut source)
                    x = _coconut_match_set_name_x  #122 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("ToPath", x)  #122 (line in Coconut source)



            if not _coconut_match_check_0:  #105 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toPath', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #105 (line in Coconut source)
            return None  #105 (line in Coconut source)

    _coconut_recursive_func_0 = toPath  #105 (line in Coconut source)



def _drawn_path(d: QDiagram) -> Path:  #125 (line in Coconut source)
    """All of the paths in a diagram, with the ones on top first."""  #126 (line in Coconut source)
    return Path(tuple(  #127 (line in Coconut source)
        (trail  #128 (line in Coconut source)
        for x, done in reversed(flatten(d.tree))  #129 (line in Coconut source)
        for trail in (  #130 (line in Coconut source)
            transform(_down(done).transformation, x).trails if (_coconut.isinstance)(x, Path)  #131 (line in Coconut source)
            else _drawn_path(  #132 (line in Coconut source)
                x.make(_down(done), 1, 1)  #133 (line in Coconut source)
            ).trails if (isinstance)(x, DelayedLeaf)  #134 (line in Coconut source)
            else ()))))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drawn_path)  #125 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def _drawn_trail(d: T.Any) -> Located[Trail]:  #140 (line in Coconut source)
    return _coconut_tail_call_of(_drawn_path(d).__toLocTrail__)()  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drawn_trail)  #140 (line in Coconut source)


@instance(QDiagram)  #143 (line in Coconut source)
class _DiagramPath():  #144 (line in Coconut source)
    """A diagram as a path, or the only trail of one."""  #145 (line in Coconut source)

    @_coconut_tco  #147 (line in Coconut source)
    def __toPath__(self) -> Path:  #147 (line in Coconut source)
        return _coconut_tail_call_of(_drawn_path)(T.cast(QDiagram, self))  #147 (line in Coconut source)


    @_coconut_tco  #149 (line in Coconut source)
    def __toLocTrail__(self) -> Located[Trail]:  #149 (line in Coconut source)
        return _coconut_tail_call_of(_drawn_trail)(self)  #149 (line in Coconut source)

    # what's along that trail, which Haskell's circle(1) would be if that's what was asked for:


    @_coconut_tco  #153 (line in Coconut source)
    def __atParam__(self, t: float) -> Point:  #153 (line in Coconut source)
        return _coconut_tail_call_of(_drawn_trail(self).__atParam__)(t)  #153 (line in Coconut source)


    @_coconut_tco  #155 (line in Coconut source)
    def __atStart__(self) -> Point:  #155 (line in Coconut source)
        return _coconut_tail_call_of(_drawn_trail(self).__atStart__)()  #155 (line in Coconut source)


    @_coconut_tco  #157 (line in Coconut source)
    def __atEnd__(self) -> Point:  #157 (line in Coconut source)
        return _coconut_tail_call_of(_drawn_trail(self).__atEnd__)()  #157 (line in Coconut source)


    @_coconut_tco  #159 (line in Coconut source)
    def __splitAtParam__(self, t: float) -> (_coconut.typing.Tuple[Located[Trail], Located[Trail]]):  #159 (line in Coconut source)
        return _coconut_tail_call_of(_drawn_trail(self).__splitAtParam__)(t)  #160 (line in Coconut source)


    @_coconut_tco  #163 (line in Coconut source)
    def __section__(self, t1: float, t2: float) -> Located[Trail]:  #163 (line in Coconut source)
        return _coconut_tail_call_of(_drawn_trail(  #163 (line in Coconut source)
            self  #164 (line in Coconut source)
            ).__section__)(t1, t2)  #165 (line in Coconut source)


    @_coconut_tco  #167 (line in Coconut source)
    def __reverseDomain__(self) -> Located[Trail]:  #167 (line in Coconut source)
        return _coconut_tail_call_of(_drawn_trail(  #167 (line in Coconut source)
            self  #168 (line in Coconut source)
            ).__reverseDomain__)()  #169 (line in Coconut source)


    @_coconut_tco  #171 (line in Coconut source)
    def __arcLengthBounded__(self, eps: float) -> (_coconut.typing.Tuple[float, float]):  #171 (line in Coconut source)
        return _coconut_tail_call_of(_drawn_trail(  #171 (line in Coconut source)
            self  #172 (line in Coconut source)
            ).__arcLengthBounded__)(eps)  #173 (line in Coconut source)


    @_coconut_tco  #175 (line in Coconut source)
    def __arcLengthToParam__(self, eps: float, length: float) -> float:  #175 (line in Coconut source)
        return _coconut_tail_call_of(_drawn_trail(self).__arcLengthToParam__)(eps, length)  #176 (line in Coconut source)


    @_coconut_tco  #178 (line in Coconut source)
    def __tangentAtParam__(self, t: float) -> Vector:  #178 (line in Coconut source)
        return _coconut_tail_call_of(_drawn_trail(  #178 (line in Coconut source)
            self  #179 (line in Coconut source)
            ).__tangentAtParam__)(t)  #180 (line in Coconut source)


    @_coconut_tco  #182 (line in Coconut source)
    def __tangentAtStart__(self) -> Vector:  #182 (line in Coconut source)
        return _coconut_tail_call_of(_drawn_trail(self).__tangentAtStart__)()  #182 (line in Coconut source)


    @_coconut_tco  #184 (line in Coconut source)
    def __tangentAtEnd__(self) -> Vector:  #184 (line in Coconut source)
        return _coconut_tail_call_of(_drawn_trail(self).__tangentAtEnd__)()  #184 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #184 (line in Coconut source)

def pathTrails(path: T.Any) -> T.List[Located[Trail]]:  #187 (line in Coconut source)
    """
    pathTrails :: Path v n -> [Located (Trail v n)]
    """  #190 (line in Coconut source)
    return list(toPath(path).trails)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathTrails)  #187 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def pathFromTrail(trail: T.Any) -> Path:  #194 (line in Coconut source)
    """
    pathFromTrail :: Trail v n -> Path v n
    -- from the origin
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(toPath)(trail)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathFromTrail)  #194 (line in Coconut source)


def pathFromTrailAt(trail: Trail, p: Point) -> Path:  #202 (line in Coconut source)
    """
    pathFromTrailAt :: Trail v n -> Point v n -> Path v n
    """  #205 (line in Coconut source)
    return Path((at(trail, p),))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathFromTrailAt)  #202 (line in Coconut source)


def pathFromLocTrail(trail: T.Any) -> Path:  #209 (line in Coconut source)
    """
    pathFromLocTrail :: Located (Trail v n) -> Path v n
    """  #212 (line in Coconut source)
    return Path((toLocTrail(trail),))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathFromLocTrail)  #209 (line in Coconut source)


def pathVertices_(tolerance: float, path: T.Any) -> T.List[T.List[Point]]:  #216 (line in Coconut source)
    """
    pathVertices' :: n -> Path v n -> [[Point v n]]
    """  #219 (line in Coconut source)
    return (list)(_coconut.map(_coconut_partial(trailVertices_, tolerance), pathTrails(path)))  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathVertices_)  #216 (line in Coconut source)


def pathVertices(path: T.Any) -> T.List[T.List[Point]]:  #223 (line in Coconut source)
    """
    pathVertices :: Path v n -> [[Point v n]]
    -- each trail's
    """  #227 (line in Coconut source)
    return (list)(map(trailVertices, pathTrails(path)))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathVertices)  #223 (line in Coconut source)


def pathPoints(path: T.Any) -> T.List[T.List[Point]]:  #231 (line in Coconut source)
    """
    pathPoints :: Path v n -> [[Point v n]]
    """  #234 (line in Coconut source)
    return (list)(map(trailPoints, pathTrails(path)))  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathPoints)  #231 (line in Coconut source)


def pathOffsets(path: T.Any) -> T.List[T.Any]:  #238 (line in Coconut source)
    """
    pathOffsets :: Path v n -> [v n]
    """  #241 (line in Coconut source)
    return (list)(map(trailOffset, pathTrails(path)))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathOffsets)  #238 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def pathCentroid(path: T.Any) -> Point:  #245 (line in Coconut source)
    """
    pathCentroid :: Path v n -> Point v n
    -- the average of all of its vertices
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(centroid)((p for ps in pathVertices(path) for p in ps))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathCentroid)  #245 (line in Coconut source)


def pathLocSegments(path: T.Any) -> T.List[T.List[Located[Segment]]]:  #253 (line in Coconut source)
    """
    pathLocSegments :: Path v n -> [[Located (Segment Closed v n)]]
    """  #256 (line in Coconut source)
    return (list)(map(trailLocSegments, pathTrails(path)))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathLocSegments)  #253 (line in Coconut source)


def fixPath(path: T.Any) -> T.List[T.List[FixedSegment]]:  #260 (line in Coconut source)
    """
    fixPath :: Path v n -> [[FixedSegment v n]]
    """  #263 (line in Coconut source)
    return (list)(map(fixTrail, pathTrails(path)))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fixPath)  #260 (line in Coconut source)


def partitionPath(func: _coconut.typing.Callable[[Located[Trail]], bool], path: T.Any) -> (_coconut.typing.Tuple[Path, Path]):  #267 (line in Coconut source)
    """
    partitionPath :: (Located (Trail v n) -> Bool) -> Path v n -> (Path v n, Path v n)
    -- the trails that func is true of, and the others
    """  #271 (line in Coconut source)
    trails = pathTrails(path)  #272 (line in Coconut source)
    return (  #273 (line in Coconut source)
        Path(tuple((t for t in trails if func(t)))),  #274 (line in Coconut source)
        Path(tuple((t for t in trails if not func(t)))))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionPath)  #267 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def scalePath(s: float, path: T.Any) -> Path:  #279 (line in Coconut source)
    """
    scalePath :: n -> Path v n -> Path v n
    -- without moving its centroid
    """  #283 (line in Coconut source)
    p = toPath(path)  #284 (line in Coconut source)
    middle = pathCentroid(p).unP  #285 (line in Coconut source)
    return _coconut_tail_call_of(p.__transform__)(  #286 (line in Coconut source)
        translation(middle).__mappend__(scaling(s)).__mappend__(translation(-middle)))  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scalePath)  #279 (line in Coconut source)


def reversePath(path: T.Any) -> Path:  #291 (line in Coconut source)
    """
    reversePath :: Path v n -> Path v n
    -- with each of its trails going the other way
    """  #295 (line in Coconut source)
    return Path(tuple(map(reverseLocTrail, pathTrails(path))))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reversePath)  #291 (line in Coconut source)


__all__ = [  #299 (line in Coconut source)
    "Path",  #300 (line in Coconut source)
    "_Path",  #301 (line in Coconut source)
    "toPath",  #302 (line in Coconut source)
    "pathTrails",  #303 (line in Coconut source)
    "pathFromTrail",  #304 (line in Coconut source)
    "pathFromTrailAt",  #305 (line in Coconut source)
    "pathFromLocTrail",  #306 (line in Coconut source)
    "pathVertices_",  #307 (line in Coconut source)
    "pathVertices",  #308 (line in Coconut source)
    "pathPoints",  #309 (line in Coconut source)
    "pathOffsets",  #310 (line in Coconut source)
    "pathCentroid",  #311 (line in Coconut source)
    "pathLocSegments",  #312 (line in Coconut source)
    "fixPath",  #313 (line in Coconut source)
    "partitionPath",  #314 (line in Coconut source)
    "scalePath",  #315 (line in Coconut source)
    "reversePath"]  #316 (line in Coconut source)
