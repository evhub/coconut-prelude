#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe026c67e

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../prelude-source/Diagrams/Trail.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.Trail (the diagrams-lib package): segments joined end to end, which
are either a Line, or a Loop that ends where it starts.

    trailFromOffsets([unitX, unitY]) <> trailFromOffsets([unitX])
    closeTrail(trailFromVertices([p2(0, 0), p2(1, 0), p2(1, 1)]))

A trail doesn't have a place: that's a Located trail. (Haskell's lines and
loops have types of their own, from which wrapTrail makes trails. Here,
they're both Trails already.)

The functions on trails also take anything that toTrail or toLocTrail does,
such as a diagram of only one.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #16 (line in Coconut source)

import math as _math  #18 (line in Coconut source)

from prelude.base.instances import defines  #20 (line in Coconut source)
from prelude.base.instances import method  #20 (line in Coconut source)
from prelude.base.instances import noInstance  #20 (line in Coconut source)
from prelude.Diagrams.Core.Envelope import Envelope  #21 (line in Coconut source)
from prelude.Diagrams.Core.Envelope import emptyEnvelope  #21 (line in Coconut source)
from prelude.Diagrams.Core.Points import origin  #22 (line in Coconut source)
from prelude.Diagrams.Core.Trace import Trace  #23 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Transformation  #24 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Vector  #24 (line in Coconut source)
from prelude.Diagrams.Located import Located  #25 (line in Coconut source)
from prelude.Diagrams.Located import at  #25 (line in Coconut source)
from prelude.Diagrams.Located import mapLoc  #25 (line in Coconut source)
from prelude.Diagrams.Segment import Cubic  #26 (line in Coconut source)
from prelude.Diagrams.Segment import FCubic  #26 (line in Coconut source)
from prelude.Diagrams.Segment import FixedSegment  #26 (line in Coconut source)
from prelude.Diagrams.Segment import Linear  #26 (line in Coconut source)
from prelude.Diagrams.Segment import OpenCubic  #26 (line in Coconut source)
from prelude.Diagrams.Segment import OpenLinear  #26 (line in Coconut source)
from prelude.Diagrams.Segment import OpenSegment  #26 (line in Coconut source)
from prelude.Diagrams.Segment import Segment  #26 (line in Coconut source)
from prelude.Diagrams.Segment import _mid  #26 (line in Coconut source)
from prelude.Diagrams.Segment import _reach  #26 (line in Coconut source)
from prelude.Diagrams.Segment import fromFixedSeg  #26 (line in Coconut source)
from prelude.Diagrams.Segment import mkFixedSeg  #26 (line in Coconut source)
from prelude.Diagrams.Segment import openLinear  #26 (line in Coconut source)
from prelude.Linear.Affine import P  #41 (line in Coconut source)
from prelude.Linear.Affine import Point  #41 (line in Coconut source)
from prelude.Linear.V2 import V2  #42 (line in Coconut source)


if TYPE_CHECKING:  #45 (line in Coconut source)
    _Segments = _coconut.TypeAliasType("_Segments", 'T.Tuple[Segment, ...]')  # type: _coconut.typing.TypeAlias  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    _Segments = _coconut_type_alias('_Segments', 'T.Tuple[Segment, ...]', _coconut.globals())  #45 (line in Coconut source)



@_coconut_tco  #48 (line in Coconut source)
def _plus(u: Vector, v: Vector) -> Vector:  #48 (line in Coconut source)
    return _coconut_tail_call_of(V2)(u.x + v.x, u.y + v.y)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plus)  #48 (line in Coconut source)


def _starts(segments: _Segments) -> T.List[Vector]:  #51 (line in Coconut source)
    """Where each segment starts, and then where the last one ends."""  #52 (line in Coconut source)
    return (list)(scan(lambda u, segment: _plus(u, segment.offset), segments, V2(0, 0)))  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_starts)  #51 (line in Coconut source)


class _coconut_union_Trail(_coconut.union_base):  #56 (line in Coconut source)
    """
    data Trail v n
    -- a <> of trails goes along one and then the other, as a line, unless
    --  one of them is empty
    """  #61 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    if TYPE_CHECKING:  #56 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Line], _coconut.typing.Type[Loop]], ...]]'  #56 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Trail]]'  #56 (line in Coconut source)
    else:  #56 (line in Coconut source)
        _coconut_union_variants = ('Line', 'Loop')  #56 (line in Coconut source)

    if TYPE_CHECKING:  #65 (line in Coconut source)
        def __mappend__(self: Trail, other: Trail) -> Trail:  # pyright: ignore[reportGeneralTypeIssues]  #65 (line in Coconut source)

            if _coconut.isinstance(self, Line):  #67 (line in Coconut source)
                xs = self.segments  #67 (line in Coconut source)
                if not xs:  #67 (line in Coconut source)
                    return other  #67 (line in Coconut source)
            if _coconut.isinstance(other, Line):  #68 (line in Coconut source)
                ys = other.segments  #68 (line in Coconut source)
                if not ys:  #68 (line in Coconut source)
                    return self  #68 (line in Coconut source)
            return Line(_segments(self) + _segments(other))  #69 (line in Coconut source)

    else:  #65 (line in Coconut source)
        @_coconut_match_params('0 self, other', {"other": 'Trail', "return": 'Trail'}, classdict=_coconut.locals())  #65 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #65 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #65 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #65 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #65 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #65 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #65 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #65 (line in Coconut source)
            if not _coconut_match_check_0:  #67 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #67 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #67 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #67 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Line):  #67 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Line and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Line, 'Line', 1)  #67 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_1  #67 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #67 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_2[0]  #67 (line in Coconut source)
                            if not _coconut_match_kwargs:  #67 (line in Coconut source)
                                _coconut_match_check_0 = True  #67 (line in Coconut source)
                if _coconut_match_check_0:  #67 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #67 (line in Coconut source)
                    other = _coconut_match_set_name_other  #67 (line in Coconut source)
                    if not xs:  #67 (line in Coconut source)

                        return other  #67 (line in Coconut source)
                    else:  #67 (line in Coconut source)
                        _coconut_match_check_0 = False  #67 (line in Coconut source)

            if not _coconut_match_check_0:  #68 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #68 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #68 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #68 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #68 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Line):  #68 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Line and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, Line, 'Line', 1)  #68 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #68 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut_match_temp_4[0]  #68 (line in Coconut source)
                            if not _coconut_match_kwargs:  #68 (line in Coconut source)
                                _coconut_match_check_0 = True  #68 (line in Coconut source)
                if _coconut_match_check_0:  #68 (line in Coconut source)
                    self = _coconut_match_set_name_self  #68 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #68 (line in Coconut source)
                    if not ys:  #68 (line in Coconut source)

                        return self  #68 (line in Coconut source)
                    else:  #68 (line in Coconut source)
                        _coconut_match_check_0 = False  #68 (line in Coconut source)

            if not _coconut_match_check_0:  #69 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #69 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #69 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #69 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #69 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_5  #69 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_match_temp_6  #69 (line in Coconut source)
                    if not _coconut_match_kwargs:  #69 (line in Coconut source)
                        _coconut_match_check_0 = True  #69 (line in Coconut source)
                if _coconut_match_check_0:  #69 (line in Coconut source)
                    self = _coconut_match_set_name_self  #69 (line in Coconut source)
                    other = _coconut_match_set_name_other  #69 (line in Coconut source)

                    return Line(_segments(self) + _segments(other))  #69 (line in Coconut source)


            if _coconut_match_check_0 is False:  #65 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__:', _coconut_match_args, _coconut_match_kwargs)  #65 (line in Coconut source)




    @staticmethod  #71 (line in Coconut source)
    def __mempty__() -> Trail:  #72 (line in Coconut source)
        return emptyTrail  #72 (line in Coconut source)


    if TYPE_CHECKING:  #74 (line in Coconut source)
        def __transform__(self: Trail, t: Transformation) -> Trail:  # pyright: ignore[reportGeneralTypeIssues]  #74 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #74 (line in Coconut source)
                if _coconut.isinstance(self, Line) or _coconut.isinstance(self, Loop):  #74 (line in Coconut source)
                    pass  #74 (line in Coconut source)
                else:  #74 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #74 (line in Coconut source)
            if _coconut.isinstance(self, Line):  #76 (line in Coconut source)
                _coconut_case_xs_0 = self.segments  #76 (line in Coconut source)
                return Line(tuple((x.__transform__(t) for x in _coconut_case_xs_0)))  #76 (line in Coconut source)
            if _coconut.isinstance(self, Loop):  #77 (line in Coconut source)
                _coconut_case_xs_1 = self.segments  #77 (line in Coconut source)
                closing = self.closing  #77 (line in Coconut source)
                return Loop(  #77 (line in Coconut source)
                    tuple((x.__transform__(t) for x in _coconut_case_xs_1)), closing.__transform__(t))  #78 (line in Coconut source)

            raise _coconut.NotImplementedError  #74 (line in Coconut source)
    else:  #74 (line in Coconut source)
        @_coconut_match_params('1 self, t', {"t": 'Transformation', "return": 'Trail'}, classdict=_coconut.locals())  #74 (line in Coconut source)
        def __transform__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #74 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #74 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #74 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #74 (line in Coconut source)
            if not _coconut_match_check_1:  #76 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #76 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #76 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #76 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, Line):  #76 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is Line and _coconut.len(_coconut_match_temp_7) == 1 else _coconut_match_data_fields(_coconut_match_temp_7, Line, 'Line', 1)  #76 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_8  #76 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #76 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_9[0]  #76 (line in Coconut source)
                            if not _coconut_match_kwargs:  #76 (line in Coconut source)
                                _coconut_match_check_1 = True  #76 (line in Coconut source)
                if _coconut_match_check_1:  #76 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #76 (line in Coconut source)
                    t = _coconut_match_set_name_t  #76 (line in Coconut source)

                    return Line(tuple((x.__transform__(t) for x in xs)))  #76 (line in Coconut source)

            if not _coconut_match_check_1:  #77 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #77 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #77 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #77 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, Loop):  #77 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Loop and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, Loop, 'Loop', 2)  #77 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_11  #77 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #77 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_12[0]  #77 (line in Coconut source)
                            _coconut_match_set_name_closing = _coconut_match_temp_12[1]  #77 (line in Coconut source)
                            if not _coconut_match_kwargs:  #77 (line in Coconut source)
                                _coconut_match_check_1 = True  #77 (line in Coconut source)
                if _coconut_match_check_1:  #77 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #77 (line in Coconut source)
                    closing = _coconut_match_set_name_closing  #77 (line in Coconut source)
                    t = _coconut_match_set_name_t  #77 (line in Coconut source)

                    return Loop(  #77 (line in Coconut source)
                        tuple((x.__transform__(t) for x in xs)), closing.__transform__(t))  #78 (line in Coconut source)


            if _coconut_match_check_1 is False:  #74 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __transform__:', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)




    @_coconut_tco  #81 (line in Coconut source)
    def __getEnvelope__(self: Trail) -> Envelope:  # pyright: ignore[reportGeneralTypeIssues]  #81 (line in Coconut source)
        return _coconut_tail_call_of(_envelope)(fixTrail(at(self, origin)))  #81 (line in Coconut source)


    @_coconut_tco  #83 (line in Coconut source)
    def __getTrace__(self: Trail) -> Trace:  # pyright: ignore[reportGeneralTypeIssues]  #83 (line in Coconut source)
        return _coconut_tail_call_of(Trace)(  #84 (line in Coconut source)
            tuple(  #85 (line in Coconut source)
                (hits  #86 (line in Coconut source)
                for x in fixTrail(at(self, origin))  #87 (line in Coconut source)
                for hits in x.__getTrace__().hits)))  #88 (line in Coconut source)


    @_coconut_tco  #92 (line in Coconut source)
    def __atParam__(self: Trail, t: float) -> Vector:  # pyright: ignore[reportGeneralTypeIssues]  #92 (line in Coconut source)
        _coconut_case_match_to_0 = _along(self, t)  #93 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #94 (line in Coconut source)
        if TYPE_CHECKING:  #94 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #94 (line in Coconut source)
        if _coconut_case_match_to_0 is None:  #94 (line in Coconut source)
            _coconut_case_match_check_0 = True  #94 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #94 (line in Coconut source)
            return _coconut_tail_call_of(V2)(0, 0)  #95 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #96 (line in Coconut source)
            if TYPE_CHECKING:  #96 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #96 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #96 (line in Coconut source)
                _coconut_match_set_name_segment = _coconut_sentinel  #96 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_sentinel  #96 (line in Coconut source)
                start = _coconut_sentinel  #96 (line in Coconut source)
                segment = _coconut_sentinel  #96 (line in Coconut source)
                u = _coconut_sentinel  #96 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 4):  #96 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_case_match_to_0[1]  #96 (line in Coconut source)
                _coconut_match_set_name_segment = _coconut_case_match_to_0[2]  #96 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_case_match_to_0[3]  #96 (line in Coconut source)
                _coconut_case_match_check_0 = True  #96 (line in Coconut source)
            if _coconut_case_match_check_0:  #96 (line in Coconut source)
                start = _coconut_match_set_name_start  #96 (line in Coconut source)
                segment = _coconut_match_set_name_segment  #96 (line in Coconut source)
                u = _coconut_match_set_name_u  #96 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #96 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, start, segment, u):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #96 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #96 (line in Coconut source)
                return _coconut_tail_call_of(_plus)(start, segment.__atParam__(u))  #97 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #93 (line in Coconut source)
            if TYPE_CHECKING:  #93 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #93 (line in Coconut source)
                if _coconut_case_match_to_0 is None or _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) and _coconut.len(_coconut_case_match_to_0) == 4:  #93 (line in Coconut source)
                    _coconut.match_already_handled()  #93 (line in Coconut source)
                else:  #93 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_0, _coconut_case_match_to_0 if not _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #93 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #93 (line in Coconut source)


    @_coconut_tco  #99 (line in Coconut source)
    def __atStart__(self: Trail) -> Vector:  # pyright: ignore[reportGeneralTypeIssues]  #99 (line in Coconut source)
        return _coconut_tail_call_of(V2)(0, 0)  #99 (line in Coconut source)


    @_coconut_tco  #101 (line in Coconut source)
    def __atEnd__(self: Trail) -> Vector:  # pyright: ignore[reportGeneralTypeIssues]  #101 (line in Coconut source)
        return _coconut_tail_call_of(trailOffset)(self)  #101 (line in Coconut source)


    @_coconut_tco  #103 (line in Coconut source)
    def __tangentAtParam__(self: Trail, t: float) -> Vector:  # pyright: ignore[reportGeneralTypeIssues]  #103 (line in Coconut source)
        _coconut_case_match_to_1 = _along(self, t)  #104 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #105 (line in Coconut source)
        if TYPE_CHECKING:  #105 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #105 (line in Coconut source)
        if _coconut_case_match_to_1 is None:  #105 (line in Coconut source)
            _coconut_case_match_check_1 = True  #105 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #105 (line in Coconut source)
            return _coconut_tail_call_of(V2)(0, 0)  #106 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #107 (line in Coconut source)
            if TYPE_CHECKING:  #107 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #107 (line in Coconut source)
                _coconut_match_set_name_segment = _coconut_sentinel  #107 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_sentinel  #107 (line in Coconut source)
                segment = _coconut_sentinel  #107 (line in Coconut source)
                u = _coconut_sentinel  #107 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 4):  #107 (line in Coconut source)
                _coconut_match_set_name_segment = _coconut_case_match_to_1[2]  #107 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_case_match_to_1[3]  #107 (line in Coconut source)
                _coconut_case_match_check_1 = True  #107 (line in Coconut source)
            if _coconut_case_match_check_1:  #107 (line in Coconut source)
                segment = _coconut_match_set_name_segment  #107 (line in Coconut source)
                u = _coconut_match_set_name_u  #107 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #107 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, _, segment, u):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #107 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #107 (line in Coconut source)
                return _coconut_tail_call_of(segment.__tangentAtParam__)(u)  #108 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #104 (line in Coconut source)
            if TYPE_CHECKING:  #104 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #104 (line in Coconut source)
                if _coconut_case_match_to_1 is None or _coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) and _coconut.len(_coconut_case_match_to_1) == 4:  #104 (line in Coconut source)
                    _coconut.match_already_handled()  #104 (line in Coconut source)
                else:  #104 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_1, _coconut_case_match_to_1 if not _coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #104 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #104 (line in Coconut source)


    @_coconut_tco  #110 (line in Coconut source)
    def __tangentAtStart__(self: Trail) -> Vector:  # pyright: ignore[reportGeneralTypeIssues]  #110 (line in Coconut source)
        segments = _segments(self)  #111 (line in Coconut source)
        if segments:  #112 (line in Coconut source)
            return _coconut_tail_call_of(segments[0].__tangentAtStart__)()  #112 (line in Coconut source)
        return _coconut_tail_call_of(V2)(0, 0)  #112 (line in Coconut source)


    @_coconut_tco  #114 (line in Coconut source)
    def __tangentAtEnd__(self: Trail) -> Vector:  # pyright: ignore[reportGeneralTypeIssues]  #114 (line in Coconut source)
        segments = _segments(self)  #115 (line in Coconut source)
        if segments:  #116 (line in Coconut source)
            return _coconut_tail_call_of(segments[-1].__tangentAtEnd__)()  #116 (line in Coconut source)
        return _coconut_tail_call_of(V2)(0, 0)  #116 (line in Coconut source)


    def __splitAtParam__(self: Trail, t: float) -> (_coconut.typing.Tuple[Trail, Trail]):  # pyright: ignore[reportGeneralTypeIssues]  #118 (line in Coconut source)
        before, after, _ = _split(_segments(self), t)  #119 (line in Coconut source)
        return (Line(before), Line(after))  #120 (line in Coconut source)


    def __section__(self: Trail, t1: float, t2: float) -> Trail:  # pyright: ignore[reportGeneralTypeIssues]  #122 (line in Coconut source)
        return Line(  #122 (line in Coconut source)
            _section(_segments(self), t1, t2))  #123 (line in Coconut source)


    @_coconut_tco  #126 (line in Coconut source)
    def __reverseDomain__(self: Trail) -> Trail:  # pyright: ignore[reportGeneralTypeIssues]  #126 (line in Coconut source)
        return _coconut_tail_call_of(reverseTrail)(self)  #126 (line in Coconut source)


    @_coconut_tco  #128 (line in Coconut source)
    def __arcLengthBounded__(self: Trail, eps: float) -> (_coconut.typing.Tuple[float, float]):  # pyright: ignore[reportGeneralTypeIssues]  #128 (line in Coconut source)
        return _coconut_tail_call_of(_length)(_segments(self), eps)  #128 (line in Coconut source)


    @_coconut_tco  #130 (line in Coconut source)
    def __arcLengthToParam__(self: Trail, eps: float, length: float) -> float:  # pyright: ignore[reportGeneralTypeIssues]  #130 (line in Coconut source)
        return _coconut_tail_call_of(_param_at)(  #130 (line in Coconut source)
            eps, _segments(self), length)  #131 (line in Coconut source)


    def __toTrail__(self: Trail) -> Trail:  # pyright: ignore[reportGeneralTypeIssues]  #134 (line in Coconut source)
        return self  #134 (line in Coconut source)


# places along some segments, each of which gets the same share of the numbers from 0 to 1:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #56 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Trail'))(_coconut_union_Trail)  #56 (line in Coconut source)
class Line(_coconut_union_Trail, _coconut.typing.NamedTuple("Line", [("segments", '_Segments')]), _coconut.union_variant):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('segments',)  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        segments: _Segments  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (segments,) = _coconut.data_field_getters(1)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('segments',))  #62 (line in Coconut source)
class Loop(_coconut_union_Trail, _coconut.typing.NamedTuple("Loop", [("segments", '_Segments'), ("closing", 'OpenSegment')]), _coconut.union_variant):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('segments', 'closing')  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        segments: _Segments  #63 (line in Coconut source)
        closing: OpenSegment  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (segments, closing,) = _coconut.data_field_getters(2)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('segments', 'closing'))  #63 (line in Coconut source)
if TYPE_CHECKING:  #56 (line in Coconut source)
    Trail = Line | Loop  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    _coconut_union_Trail.__union_variants__ = (Line, Loop)  #56 (line in Coconut source)
    _coconut_union_Trail.__union__ = _coconut_union_Trail  #56 (line in Coconut source)
    Trail = _coconut_union_Trail  #56 (line in Coconut source)

def _place(total: int, t: float) -> (_coconut.typing.Tuple[int, float]):  #140 (line in Coconut source)
    """Which segment that is, and how far along it."""  #141 (line in Coconut source)
    if t < 0:  #142 (line in Coconut source)
        return (0, t * total)  #143 (line in Coconut source)
    if t >= 1:  #144 (line in Coconut source)
        return (total - 1, 1 + (t - 1) * total)  #145 (line in Coconut source)
    whole = _math.floor(t * total)  #146 (line in Coconut source)
    return (whole, t * total - whole)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_place)  #140 (line in Coconut source)


def _along(trail: Trail, t: float) -> _coconut.typing.Optional[((_coconut.typing.Tuple[int, Vector, Segment, float]))]:  #150 (line in Coconut source)
    """The segment at some place, with its index, where it starts, and how far along it the place is."""  #151 (line in Coconut source)
    segments = _segments(trail)  #152 (line in Coconut source)
    if not segments:  #153 (line in Coconut source)
        return None  #154 (line in Coconut source)
    index, u = _place(len(segments), t % 1 if (isinstance)(trail, Loop) else t)  #155 (line in Coconut source)
    return (index, _starts(segments[:index])[-1], segments[index], u)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_along)  #150 (line in Coconut source)


def _split(segments: _Segments, t: float) -> (_coconut.typing.Tuple[_Segments, _Segments, _coconut.typing.Callable[[float], float]]):  #159 (line in Coconut source)
    """What's before a place and after it, and how to turn a place in all of it into one in what's before."""  #160 (line in Coconut source)
    if not segments:  #161 (line in Coconut source)
        return ((), (), ident)  #162 (line in Coconut source)
    total = len(segments)  #163 (line in Coconut source)
    index, u = _place(total, t)  #164 (line in Coconut source)
    first, second = ((), segments[index:index + 1]) if u == 0 else (segments[index:index + 1], ()) if u == 1 else (  #165 (line in Coconut source)
        (x,) for x in segments[index].__splitAtParam__(u))  #166 (line in Coconut source)
    before, after = (*segments[:index], *first), (*second, *segments[index + 1:])  #168 (line in Coconut source)

    last, share = (index - 1, 1) if u == 0 else (index, u)  #170 (line in Coconut source)

    def rescaled(t1: float) -> float:  #172 (line in Coconut source)
        at_index, at_share = _place(total, t1)  #173 (line in Coconut source)
        return (  #174 (line in Coconut source)
            (at_index + at_share / share) / (last + 1)  #175 (line in Coconut source)
            if at_index == last  #176 (line in Coconut source)
            else t1 * total / (last + 1))  #177 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(rescaled, None, lambda: {"float": lambda: float})  #172 (line in Coconut source)


    return (before, after, rescaled)  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split)  #159 (line in Coconut source)


def _reversed(segments: _Segments) -> _Segments:  #183 (line in Coconut source)
    return tuple(  #183 (line in Coconut source)
        (x.__reverseDomain__() for x in reversed(segments)))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reversed)  #183 (line in Coconut source)


if TYPE_CHECKING:  #188 (line in Coconut source)
    @_coconut_tco  #188 (line in Coconut source)
    def _section(segments: _Segments, t1: float, t2: float) -> _Segments:  #188 (line in Coconut source)

        if t2 == 0:  #190 (line in Coconut source)
            return _reversed(_split(segments, t1)[0])  #190 (line in Coconut source)
        if t1 <= t2:  #191 (line in Coconut source)
            before, _, rescaled = _split(segments, t2)  #192 (line in Coconut source)
            return _split(before, rescaled(t1))[1]  #193 (line in Coconut source)
        return _reversed(_section(segments, t2, t1))  #194 (line in Coconut source)


else:  #188 (line in Coconut source)
    @_coconut_tco  #188 (line in Coconut source)
    @_coconut_match_params('0 segments, t1, t2', {"segments": '_Segments', "t1": 'float', "t2": 'float', "return": '_Segments'})  #189 (line in Coconut source)
    def _section(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #188 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #188 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #188 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #188 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #188 (line in Coconut source)
        if not _coconut_match_check_2:  #190 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #190 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("segments" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t2" in _coconut_match_kwargs)):  #190 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("segments")  #190 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t1")  #190 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t2")  #190 (line in Coconut source)
                _coconut_match_set_name_segments = _coconut_match_temp_13  #190 (line in Coconut source)
                _coconut_match_set_name_t1 = _coconut_match_temp_14  #190 (line in Coconut source)
                _coconut_match_set_name_t2 = _coconut_match_temp_15  #190 (line in Coconut source)
                if not _coconut_match_kwargs:  #190 (line in Coconut source)
                    _coconut_match_check_2 = True  #190 (line in Coconut source)
            if _coconut_match_check_2:  #190 (line in Coconut source)
                segments = _coconut_match_set_name_segments  #190 (line in Coconut source)
                t1 = _coconut_match_set_name_t1  #190 (line in Coconut source)
                t2 = _coconut_match_set_name_t2  #190 (line in Coconut source)
                if t2 == 0:  #190 (line in Coconut source)

                    return _coconut_tail_call_of(_reversed)(_split(segments, t1)[0])  #190 (line in Coconut source)
                else:  #190 (line in Coconut source)
                    _coconut_match_check_2 = False  #190 (line in Coconut source)

        if not _coconut_match_check_2:  #191 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #191 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("segments" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t2" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("segments")  #191 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t1")  #191 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t2")  #191 (line in Coconut source)
                _coconut_match_set_name_segments = _coconut_match_temp_16  #191 (line in Coconut source)
                _coconut_match_set_name_t1 = _coconut_match_temp_17  #191 (line in Coconut source)
                _coconut_match_set_name_t2 = _coconut_match_temp_18  #191 (line in Coconut source)
                if not _coconut_match_kwargs:  #191 (line in Coconut source)
                    _coconut_match_check_2 = True  #191 (line in Coconut source)
            if _coconut_match_check_2:  #191 (line in Coconut source)
                segments = _coconut_match_set_name_segments  #191 (line in Coconut source)
                t1 = _coconut_match_set_name_t1  #191 (line in Coconut source)
                t2 = _coconut_match_set_name_t2  #191 (line in Coconut source)
                if t1 <= t2:  #191 (line in Coconut source)

                    before, _, rescaled = _split(segments, t2)  #192 (line in Coconut source)
                    return _split(before, rescaled(t1))[1]  #193 (line in Coconut source)
                else:  #191 (line in Coconut source)
                    _coconut_match_check_2 = False  #191 (line in Coconut source)

        if not _coconut_match_check_2:  #194 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #194 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("segments" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t2" in _coconut_match_kwargs)):  #194 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("segments")  #194 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t1")  #194 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t2")  #194 (line in Coconut source)
                _coconut_match_set_name_segments = _coconut_match_temp_19  #194 (line in Coconut source)
                _coconut_match_set_name_t1 = _coconut_match_temp_20  #194 (line in Coconut source)
                _coconut_match_set_name_t2 = _coconut_match_temp_21  #194 (line in Coconut source)
                if not _coconut_match_kwargs:  #194 (line in Coconut source)
                    _coconut_match_check_2 = True  #194 (line in Coconut source)
            if _coconut_match_check_2:  #194 (line in Coconut source)
                segments = _coconut_match_set_name_segments  #194 (line in Coconut source)
                t1 = _coconut_match_set_name_t1  #194 (line in Coconut source)
                t2 = _coconut_match_set_name_t2  #194 (line in Coconut source)

                return _coconut_tail_call_of(_reversed)(_section(segments, t2, t1))  #194 (line in Coconut source)



        if _coconut_match_check_2 is False:  #188 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _section:', _coconut_match_args, _coconut_match_kwargs)  #188 (line in Coconut source)




def _length(segments: _Segments, eps: float) -> (_coconut.typing.Tuple[float, float]):  #197 (line in Coconut source)
    bounds = [x.__arcLengthBounded__(eps / len(segments)) for x in segments]  #198 (line in Coconut source)
    return (sum((lo for lo, _ in bounds)), sum((hi for _, hi in bounds)))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_length)  #197 (line in Coconut source)


def _param_at(eps: float, segments: _Segments, length: float) -> float:  #202 (line in Coconut source)
    if not segments:  #203 (line in Coconut source)
        return 0  #204 (line in Coconut source)
    total = len(segments)  #205 (line in Coconut source)
    sums = (  #206 (line in Coconut source)
        (list)(  #210 (line in Coconut source)
        scan(  #207 (line in Coconut source)
            (_coconut.operator.add), (_mid(x.__arcLengthBounded__(eps / (2 * total))) for x in segments), 0.0)))  #208 (line in Coconut source)
    index = min(total - 1, len([x for x in sums[1:] if x <= length]))  #212 (line in Coconut source)
    return (  #213 (line in Coconut source)
        (index + segments[index].__arcLengthToParam__(eps / 2, length - sums[index]))  #214 (line in Coconut source)
        / total)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_param_at)  #202 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def _envelope(segments: _coconut.typing.Sequence[FixedSegment]) -> Envelope:  #219 (line in Coconut source)
    """Of many segments, which is faster than joining theirs."""  #220 (line in Coconut source)
    if not segments:  #221 (line in Coconut source)
        return emptyEnvelope  #222 (line in Coconut source)
    ends = [segments[0].p0.unP, *(x.p1.unP for x in segments)]  #223 (line in Coconut source)
    curves = [  #224 (line in Coconut source)
        (x.p0.unP, x.c1.unP, x.c2.unP, x.p1.unP)  #225 (line in Coconut source)
        for x in segments  #226 (line in Coconut source)
        if (isinstance)(x, FCubic)]  #227 (line in Coconut source)

    def reach(x: float, y: float) -> float:  #230 (line in Coconut source)
        dot = lambda v: x * v.x + y * v.y  #231 (line in Coconut source)
        return max([  #232 (line in Coconut source)
            *map(dot, ends),  #233 (line in Coconut source)
            *(_reach(dot(u), dot(c1), dot(c2), dot(v)) for u, c1, c2, v in curves)])  #234 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(reach, None, lambda: {"float": lambda: float})  #230 (line in Coconut source)


    return _coconut_tail_call_of(Envelope)((reach,))  #237 (line in Coconut source)


# making them:


#: emptyLine, emptyTrail :: Trail v n
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_envelope)  #219 (line in Coconut source)


emptyLine: Trail = Line(())  #244 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #244 (line in Coconut source)
emptyTrail = emptyLine  #245 (line in Coconut source)


def trailFromSegments(segments: _coconut.typing.Iterable[Segment]) -> Trail:  #248 (line in Coconut source)
    """
    trailFromSegments :: [Segment Closed v n] -> Trail v n
    """  #251 (line in Coconut source)
    return Line(tuple(segments))  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trailFromSegments)  #248 (line in Coconut source)


lineFromSegments = trailFromSegments  #255 (line in Coconut source)


def loopFromSegments(segments: _coconut.typing.Iterable[Segment], closing: OpenSegment) -> Trail:  #258 (line in Coconut source)
    """
    loopFromSegments :: [Segment Closed v n] -> Segment Open v n -> Trail' Loop v n
    -- with another segment that goes back to the start
    """  #262 (line in Coconut source)
    return Loop(tuple(segments), closing)  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loopFromSegments)  #258 (line in Coconut source)


def trailFromOffsets(offsets: _coconut.typing.Iterable[Vector]) -> Trail:  #266 (line in Coconut source)
    """
    trailFromOffsets :: [v n] -> Trail v n
    -- of straight lines
    """  #270 (line in Coconut source)
    return Line(tuple(map(Linear, offsets)))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trailFromOffsets)  #266 (line in Coconut source)


lineFromOffsets = trailFromOffsets  #274 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def trailFromVertices(points: _coconut.typing.Iterable[Point]) -> Trail:  #277 (line in Coconut source)
    """
    trailFromVertices :: [Point v n] -> Trail v n
    -- of straight lines between points, but not located where they are:
    --  that's fromVertices
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of(trailFromOffsets)((q.unP - p.unP for p, q in windowsof(2, points)))  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trailFromVertices)  #277 (line in Coconut source)


lineFromVertices = trailFromVertices  #286 (line in Coconut source)


# from other things:


@_coconut_tco  #292 (line in Coconut source)
def toLocTrail(x: T.Any) -> Located[Trail]:  #292 (line in Coconut source)
    """
    -- (an addition of the prelude) the trail that something is, such as a
    --  diagram, or a path, of only one
    """  #296 (line in Coconut source)
    if (isinstance)(x, Located) and (isinstance)(x.unLoc, (Line, Loop)):  #298 (line in Coconut source)
        return x  #298 (line in Coconut source)
    if (isinstance)(x, Located):  #299 (line in Coconut source)
        return _coconut_tail_call_of(mapLoc)(toTrail, x)  #299 (line in Coconut source)
    if (defines)(x, "__toLocTrail__"):  #300 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__toLocTrail__"))()  #300 (line in Coconut source)
    return _coconut_tail_call_of(at)(toTrail(x), origin)  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toLocTrail)  #292 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def toTrail(x: T.Any) -> Trail:  #305 (line in Coconut source)
    """
    -- (an addition of the prelude) the trail that something is, without where
    """  #308 (line in Coconut source)
    while True:  #305 (line in Coconut source)
        if (defines)(x, "__toTrail__"):  #310 (line in Coconut source)
            return _coconut_tail_call_of(method(x, "__toTrail__"))()  #310 (line in Coconut source)
        if (defines)(x, "__toLocTrail__"):  #311 (line in Coconut source)
            return method(x, "__toLocTrail__")().unLoc  #311 (line in Coconut source)
        if (isinstance)(x, Located):  #312 (line in Coconut source)
            try:  #312 (line in Coconut source)
                _coconut_tre_check_0 = toTrail is _coconut_recursive_func_0  #312 (line in Coconut source)
            except _coconut.NameError:  #312 (line in Coconut source)
                _coconut_tre_check_0 = False  #312 (line in Coconut source)
            if _coconut_tre_check_0:  #312 (line in Coconut source)
                (x,) = (x.unLoc,)  #312 (line in Coconut source)
                continue  #312 (line in Coconut source)
            else:  #312 (line in Coconut source)
                return _coconut_tail_call_of(toTrail)(x.unLoc)  #312 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("ToPath", x)  #313 (line in Coconut source)
        return None  #305 (line in Coconut source)





_coconut_recursive_func_0 = toTrail  #305 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toTrail)  #305 (line in Coconut source)


if TYPE_CHECKING:  #320 (line in Coconut source)
    @_coconut_tco  #320 (line in Coconut source)
    def glueTrail(trail: T.Any) -> Trail:  #320 (line in Coconut source)
        """
    glueTrail :: Trail v n -> Trail v n
    -- a loop from a line that already ends where it starts, or should
    """  #320 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Linear, 'Linear', 1)  # type: _coconut_matched_fields  #327 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Cubic, 'Cubic', 3)  # type: _coconut_matched_fields  #328 (line in Coconut source)
        if _coconut.isinstance(trail, Line) and _coconut.isinstance(trail.segments, _coconut.abc.Sequence) and not _coconut.isinstance(trail.segments, (_coconut.str, _coconut.bytes)) and _coconut.len(trail.segments) == 0 and _coconut.bool():  #326 (line in Coconut source)
            return Loop((), openLinear)  #326 (line in Coconut source)
        _coconut_case_item_0 = trail  #327 (line in Coconut source)
        if _coconut.bool():  #327 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Line)  #327 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0.segments, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0.segments, (_coconut.str, _coconut.bytes))  #327 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0.segments) >= 1  #327 (line in Coconut source)
            _coconut_case_item_1 = _coconut_case_item_0.segments[-1]  # pyright: ignore[reportGeneralTypeIssues]  #327 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Linear)  #327 (line in Coconut source)
            _coconut_case_xs_2 = _coconut.list(_coconut_case_item_0.segments)[0:-1]  #327 (line in Coconut source)
            return Loop(tuple(_coconut_case_xs_2), openLinear)  #327 (line in Coconut source)
        _coconut_case_item_2 = trail  #328 (line in Coconut source)
        if _coconut.bool():  #328 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Line)  #328 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2.segments, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2.segments, (_coconut.str, _coconut.bytes))  #328 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2.segments) >= 1  #328 (line in Coconut source)
            _coconut_case_item_3 = _coconut_case_item_2.segments[-1]  # pyright: ignore[reportGeneralTypeIssues]  #328 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Cubic)  #328 (line in Coconut source)
            c1 = _coconut.fields_of(Cubic)(_coconut_case_item_3)[0]  #328 (line in Coconut source)
            c2 = _coconut.fields_of(Cubic)(_coconut_case_item_3)[1]  #328 (line in Coconut source)
            _coconut_case_xs_3 = _coconut.list(_coconut_case_item_2.segments)[0:-1]  #328 (line in Coconut source)
            return Loop(tuple(_coconut_case_xs_3), OpenCubic(c1, c2))  #328 (line in Coconut source)
        if _coconut.isinstance(trail, Loop):  #329 (line in Coconut source)
            _coconut_case_trail_0 = trail  #329 (line in Coconut source)
            return _coconut_case_trail_0  #329 (line in Coconut source)
        x = _coconut_sentinel  #330 (line in Coconut source)
        return glueTrail(toTrail(x))  #330 (line in Coconut source)


else:  #320 (line in Coconut source)
    @_coconut_tco  #320 (line in Coconut source)
    @_coconut_match_params('0 trail', {"trail": 'T.Any', "return": 'Trail'})  #324 (line in Coconut source)
    def glueTrail(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #320 (line in Coconut source)
        """
    glueTrail :: Trail v n -> Trail v n
    -- a loop from a line that already ends where it starts, or should
    """  #320 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #320 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #320 (line in Coconut source)
        while True:  #320 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #320 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #320 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #320 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #320 (line in Coconut source)
            if not _coconut_match_check_3:  #326 (line in Coconut source)
                if _coconut_match_args_len == 1:  #326 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #326 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, Line):  #326 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is Line and _coconut.len(_coconut_match_temp_22) == 1 else _coconut_match_data_fields(_coconut_match_temp_22, Line, 'Line', 1)  #326 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #326 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut_match_temp_23[0]  #326 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_24) == 0):  #326 (line in Coconut source)
                                if not _coconut_match_kwargs:  #326 (line in Coconut source)
                                    _coconut_match_check_3 = True  #326 (line in Coconut source)
                if _coconut_match_check_3:  #326 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #326 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def glueTrail:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #326 (line in Coconut source)

                    return Loop((), openLinear)  #326 (line in Coconut source)

            if not _coconut_match_check_3:  #327 (line in Coconut source)
                if _coconut_match_args_len == 1:  #327 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0]  #327 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_25, Line):  #327 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is Line and _coconut.len(_coconut_match_temp_25) == 1 else _coconut_match_data_fields(_coconut_match_temp_25, Line, 'Line', 1)  #327 (line in Coconut source)
                        if (_coconut_match_temp_26 is not None) and ((not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_temp_26[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26[0], _coconut.list)) or _coconut.isinstance(_coconut_match_temp_26[0], _coconut.abc.Iterable))):  #327 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut.list(_coconut_match_temp_26[0])  #327 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_27) >= 1:  #327 (line in Coconut source)
                                _coconut_match_temp_28 = _coconut_match_temp_27[-1]  #327 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_28, Linear):  #327 (line in Coconut source)
                                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, Linear, 'Linear', 1)  # type: _coconut_matched_fields  #327 (line in Coconut source)
                                    _coconut_match_temp_30 = _coconut_match_temp_27[:-1]  #327 (line in Coconut source)
                                    if _coconut_match_temp_29 is not None:  #327 (line in Coconut source)
                                        _coconut_match_set_name_xs = _coconut_match_temp_30  #327 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #327 (line in Coconut source)
                                            _coconut_match_check_3 = True  #327 (line in Coconut source)
                if _coconut_match_check_3:  #327 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #327 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_26[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_26[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_26[0], _coconut.str_like_types))):  #327 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def glueTrail:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #327 (line in Coconut source)

                    return Loop(tuple(xs), openLinear)  #327 (line in Coconut source)

            if not _coconut_match_check_3:  #328 (line in Coconut source)
                if _coconut_match_args_len == 1:  #328 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0]  #328 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_31, Line):  #328 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is Line and _coconut.len(_coconut_match_temp_31) == 1 else _coconut_match_data_fields(_coconut_match_temp_31, Line, 'Line', 1)  #328 (line in Coconut source)
                        if (_coconut_match_temp_32 is not None) and ((not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_temp_32[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32[0], _coconut.list)) or _coconut.isinstance(_coconut_match_temp_32[0], _coconut.abc.Iterable))):  #328 (line in Coconut source)
                            _coconut_match_temp_33 = _coconut.list(_coconut_match_temp_32[0])  #328 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_33) >= 1:  #328 (line in Coconut source)
                                _coconut_match_temp_34 = _coconut_match_temp_33[-1]  #328 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_34, Cubic):  #328 (line in Coconut source)
                                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, Cubic, 'Cubic', 3)  # type: _coconut_matched_fields  #328 (line in Coconut source)
                                    _coconut_match_temp_36 = _coconut_match_temp_33[:-1]  #328 (line in Coconut source)
                                    if _coconut_match_temp_35 is not None:  #328 (line in Coconut source)
                                        _coconut_match_set_name_c1 = _coconut_match_temp_35[0]  #328 (line in Coconut source)
                                        _coconut_match_set_name_c2 = _coconut_match_temp_35[1]  #328 (line in Coconut source)
                                        _coconut_match_set_name_xs = _coconut_match_temp_36  #328 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #328 (line in Coconut source)
                                            _coconut_match_check_3 = True  #328 (line in Coconut source)
                if _coconut_match_check_3:  #328 (line in Coconut source)
                    c1 = _coconut_match_set_name_c1  #328 (line in Coconut source)
                    c2 = _coconut_match_set_name_c2  #328 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #328 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_32[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_32[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_32[0], _coconut.str_like_types))):  #328 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def glueTrail:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #328 (line in Coconut source)

                    return Loop(tuple(xs), OpenCubic(c1, c2))  #328 (line in Coconut source)

            if not _coconut_match_check_3:  #329 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #329 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("trail" in _coconut_match_kwargs)):  #329 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("trail")  #329 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_37, Loop):  #329 (line in Coconut source)
                        _coconut_match_set_name_trail = _coconut_match_temp_37  #329 (line in Coconut source)
                        if not _coconut_match_kwargs:  #329 (line in Coconut source)
                            _coconut_match_check_3 = True  #329 (line in Coconut source)
                if _coconut_match_check_3:  #329 (line in Coconut source)
                    trail = _coconut_match_set_name_trail  #329 (line in Coconut source)

                    return trail  #329 (line in Coconut source)

            if not _coconut_match_check_3:  #330 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #330 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #330 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #330 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_38  #330 (line in Coconut source)
                    if not _coconut_match_kwargs:  #330 (line in Coconut source)
                        _coconut_match_check_3 = True  #330 (line in Coconut source)
                if _coconut_match_check_3:  #330 (line in Coconut source)
                    x = _coconut_match_set_name_x  #330 (line in Coconut source)

                    try:  #330 (line in Coconut source)
                        _coconut_tre_check_0 = glueTrail is _coconut_recursive_func_1  #330 (line in Coconut source)
                    except _coconut.NameError:  #330 (line in Coconut source)
                        _coconut_tre_check_0 = False  #330 (line in Coconut source)
                    if _coconut_tre_check_0:  #330 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(toTrail(x))  #330 (line in Coconut source)
                        continue  #330 (line in Coconut source)
                    else:  #330 (line in Coconut source)
                        return _coconut_tail_call_of(glueTrail)(toTrail(x))  #330 (line in Coconut source)




            if _coconut_match_check_3 is False:  #320 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def glueTrail:', _coconut_match_args, _coconut_match_kwargs)  #320 (line in Coconut source)
            return None  #320 (line in Coconut source)

    _coconut_recursive_func_1 = glueTrail  #320 (line in Coconut source)



glueLine = glueTrail  #333 (line in Coconut source)


if TYPE_CHECKING:  #336 (line in Coconut source)
    @_coconut_tco  #336 (line in Coconut source)
    def closeTrail(trail: T.Any) -> Trail:  #336 (line in Coconut source)
        """
    closeTrail :: Trail v n -> Trail v n
    -- a loop from a line, with a straight line from its end to its start
    """  #336 (line in Coconut source)

        if _coconut.isinstance(trail, Line):  #342 (line in Coconut source)
            xs = trail.segments  #342 (line in Coconut source)
            return Loop(xs, openLinear)  #342 (line in Coconut source)
        if _coconut.isinstance(trail, Loop):  #343 (line in Coconut source)
            _coconut_case_trail_1 = trail  #343 (line in Coconut source)
            return _coconut_case_trail_1  #343 (line in Coconut source)
        x = trail  #344 (line in Coconut source)
        return closeTrail(toTrail(x))  #344 (line in Coconut source)


else:  #336 (line in Coconut source)
    @_coconut_tco  #336 (line in Coconut source)
    @_coconut_match_params('0 trail', {"trail": 'T.Any', "return": 'Trail'})  #340 (line in Coconut source)
    def closeTrail(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #336 (line in Coconut source)
        """
    closeTrail :: Trail v n -> Trail v n
    -- a loop from a line, with a straight line from its end to its start
    """  #336 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #336 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #336 (line in Coconut source)
        while True:  #336 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #336 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #336 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #336 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #336 (line in Coconut source)
            if not _coconut_match_check_4:  #342 (line in Coconut source)
                if _coconut_match_args_len == 1:  #342 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[0]  #342 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_39, Line):  #342 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is Line and _coconut.len(_coconut_match_temp_39) == 1 else _coconut_match_data_fields(_coconut_match_temp_39, Line, 'Line', 1)  #342 (line in Coconut source)
                        if _coconut_match_temp_40 is not None:  #342 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_40[0]  #342 (line in Coconut source)
                            if not _coconut_match_kwargs:  #342 (line in Coconut source)
                                _coconut_match_check_4 = True  #342 (line in Coconut source)
                if _coconut_match_check_4:  #342 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #342 (line in Coconut source)

                    return Loop(xs, openLinear)  #342 (line in Coconut source)

            if not _coconut_match_check_4:  #343 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #343 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("trail" in _coconut_match_kwargs)):  #343 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("trail")  #343 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_41, Loop):  #343 (line in Coconut source)
                        _coconut_match_set_name_trail = _coconut_match_temp_41  #343 (line in Coconut source)
                        if not _coconut_match_kwargs:  #343 (line in Coconut source)
                            _coconut_match_check_4 = True  #343 (line in Coconut source)
                if _coconut_match_check_4:  #343 (line in Coconut source)
                    trail = _coconut_match_set_name_trail  #343 (line in Coconut source)

                    return trail  #343 (line in Coconut source)

            if not _coconut_match_check_4:  #344 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #344 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #344 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #344 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_42  #344 (line in Coconut source)
                    if not _coconut_match_kwargs:  #344 (line in Coconut source)
                        _coconut_match_check_4 = True  #344 (line in Coconut source)
                if _coconut_match_check_4:  #344 (line in Coconut source)
                    x = _coconut_match_set_name_x  #344 (line in Coconut source)

                    try:  #344 (line in Coconut source)
                        _coconut_tre_check_0 = closeTrail is _coconut_recursive_func_2  #344 (line in Coconut source)
                    except _coconut.NameError:  #344 (line in Coconut source)
                        _coconut_tre_check_0 = False  #344 (line in Coconut source)
                    if _coconut_tre_check_0:  #344 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(toTrail(x))  #344 (line in Coconut source)
                        continue  #344 (line in Coconut source)
                    else:  #344 (line in Coconut source)
                        return _coconut_tail_call_of(closeTrail)(toTrail(x))  #344 (line in Coconut source)




            if _coconut_match_check_4 is False:  #336 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def closeTrail:', _coconut_match_args, _coconut_match_kwargs)  #336 (line in Coconut source)
            return None  #336 (line in Coconut source)

    _coconut_recursive_func_2 = closeTrail  #336 (line in Coconut source)



closeLine = closeTrail  #347 (line in Coconut source)


def cutTrail(trail: T.Any) -> Trail:  #350 (line in Coconut source)
    """
    cutTrail :: Trail v n -> Trail v n
    -- a line from a loop
    """  #354 (line in Coconut source)
    return Line(_segments(toTrail(trail)))  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cutTrail)  #350 (line in Coconut source)


cutLoop = cutTrail  #358 (line in Coconut source)


if TYPE_CHECKING:  #361 (line in Coconut source)
    def _segments(trail: Trail) -> _Segments:  #361 (line in Coconut source)
        """The segments of a trail, with the last one of a loop."""  #361 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #361 (line in Coconut source)
            if _coconut.isinstance(trail, Line) or _coconut.isinstance(trail, Loop):  #361 (line in Coconut source)
                pass  #361 (line in Coconut source)
            else:  #361 (line in Coconut source)
                _coconut.match_must_be_total(trail)  #361 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, OpenLinear, 'OpenLinear', 0)  # type: _coconut_matched_fields  #365 (line in Coconut source)
        if _coconut.isinstance(trail, Line):  #364 (line in Coconut source)
            _coconut_case_xs_4 = trail.segments  #364 (line in Coconut source)
            return _coconut_case_xs_4  #364 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(OpenLinear, _coconut.typing.cast(OpenLinear, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #365 (line in Coconut source)
        if _coconut.isinstance(trail, Loop) and _coconut.isinstance(trail.segments, _coconut.abc.Sequence) and not _coconut.isinstance(trail.segments, (_coconut.str, _coconut.bytes)) and _coconut.len(trail.segments) == 0 and _coconut.is_instance(trail.closing, _coconut_case_instance_0) and _coconut.bool():  #365 (line in Coconut source)
            return ()  #365 (line in Coconut source)
        if _coconut.isinstance(trail, Loop):  #366 (line in Coconut source)
            _coconut_case_xs_5 = trail.segments  #366 (line in Coconut source)
            closing = trail.closing  #366 (line in Coconut source)
            last = -_starts(_coconut_case_xs_5)[-1]  #367 (line in Coconut source)
            return (  #368 (line in Coconut source)
                *_coconut_case_xs_5,  #369 (line in Coconut source)
                Cubic(  #370 (line in Coconut source)
                    closing.c1, closing.c2, last  #371 (line in Coconut source)
                ) if (isinstance)(closing, OpenCubic) else Linear(last))  #372 (line in Coconut source)


        raise _coconut.NotImplementedError  #361 (line in Coconut source)
else:  #361 (line in Coconut source)
    @_coconut_match_params('1 trail', {"trail": 'Trail', "return": '_Segments'})  #361 (line in Coconut source)
    def _segments(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #361 (line in Coconut source)
        """The segments of a trail, with the last one of a loop."""  #361 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #361 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #361 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #361 (line in Coconut source)
        if not _coconut_match_check_5:  #364 (line in Coconut source)
            if _coconut_match_args_len == 1:  #364 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #364 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Line):  #364 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is Line and _coconut.len(_coconut_match_temp_43) == 1 else _coconut_match_data_fields(_coconut_match_temp_43, Line, 'Line', 1)  #364 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #364 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_44[0]  #364 (line in Coconut source)
                        if not _coconut_match_kwargs:  #364 (line in Coconut source)
                            _coconut_match_check_5 = True  #364 (line in Coconut source)
            if _coconut_match_check_5:  #364 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #364 (line in Coconut source)

                return xs  #364 (line in Coconut source)

        if not _coconut_match_check_5:  #365 (line in Coconut source)
            if _coconut_match_args_len == 1:  #365 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #365 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, Loop):  #365 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_temp_45 if _coconut_type(_coconut_match_temp_45) is Loop and _coconut.len(_coconut_match_temp_45) == 2 else _coconut_match_data_fields(_coconut_match_temp_45, Loop, 'Loop', 2)  #365 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #365 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_temp_46[0]  #365 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_temp_46[1]  #365 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list) or _coconut.isinstance(_coconut_match_temp_47, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_47) == 0) and (_coconut.isinstance(_coconut_match_temp_48, OpenLinear)):  #365 (line in Coconut source)
                            _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_48, OpenLinear, 'OpenLinear', 0)  # type: _coconut_matched_fields  #365 (line in Coconut source)
                            if _coconut_match_temp_49 is not None:  #365 (line in Coconut source)
                                if not _coconut_match_kwargs:  #365 (line in Coconut source)
                                    _coconut_match_check_5 = True  #365 (line in Coconut source)
            if _coconut_match_check_5:  #365 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_47, _coconut.str_like_types)):  #365 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _segments:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #365 (line in Coconut source)

                return ()  #365 (line in Coconut source)

        if not _coconut_match_check_5:  #366 (line in Coconut source)
            if _coconut_match_args_len == 1:  #366 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0]  #366 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, Loop):  #366 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_temp_50 if _coconut_type(_coconut_match_temp_50) is Loop and _coconut.len(_coconut_match_temp_50) == 2 else _coconut_match_data_fields(_coconut_match_temp_50, Loop, 'Loop', 2)  #366 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #366 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_51[0]  #366 (line in Coconut source)
                        _coconut_match_set_name_closing = _coconut_match_temp_51[1]  #366 (line in Coconut source)
                        if not _coconut_match_kwargs:  #366 (line in Coconut source)
                            _coconut_match_check_5 = True  #366 (line in Coconut source)
            if _coconut_match_check_5:  #366 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #366 (line in Coconut source)
                closing = _coconut_match_set_name_closing  #366 (line in Coconut source)

                last = -_starts(xs)[-1]  #367 (line in Coconut source)
                return (*xs,  #369 (line in Coconut source)
                    Cubic(  #370 (line in Coconut source)
                        closing.c1, closing.c2, last  #371 (line in Coconut source)
                    ) if (isinstance)(closing, OpenCubic) else Linear(last))  #372 (line in Coconut source)



        if _coconut_match_check_5 is False:  #361 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _segments:', _coconut_match_args, _coconut_match_kwargs)  #361 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #376 (line in Coconut source)

@_coconut_tco  #376 (line in Coconut source)
def withTrail(line: _coconut.typing.Callable[[Trail], _coconut_typevar_A_0], loop: _coconut.typing.Callable[[Trail], _coconut_typevar_A_0], trail: T.Any) -> _coconut_typevar_A_0:  #376 (line in Coconut source)
    """
    withTrail :: (Trail' Line v n -> r) -> (Trail' Loop v n -> r) -> Trail v n -> r
    """  #379 (line in Coconut source)
    t = toTrail(trail)  #380 (line in Coconut source)
    if (isinstance)(t, Loop):  #381 (line in Coconut source)
        return _coconut_tail_call_of(loop)(t)  #381 (line in Coconut source)
    return _coconut_tail_call_of(line)(t)  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTrail)  #376 (line in Coconut source)


onTrail = withTrail  #384 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #387 (line in Coconut source)

@_coconut_tco  #387 (line in Coconut source)
def withLine(func: _coconut.typing.Callable[[Trail], _coconut_typevar_A_1], trail: T.Any) -> _coconut_typevar_A_1:  #387 (line in Coconut source)
    """
    withLine :: (Trail' Line v n -> r) -> Trail v n -> r
    -- with a loop cut
    """  #391 (line in Coconut source)
    return _coconut_tail_call_of(func)(cutTrail(trail))  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withLine)  #387 (line in Coconut source)


@_coconut_tco  #395 (line in Coconut source)
def onLine(func: _coconut.typing.Callable[[Trail], Trail], trail: T.Any) -> Trail:  #395 (line in Coconut source)
    """
    onLine :: (Trail' Line v n -> Trail' Line v n) -> Trail v n -> Trail v n
    -- with a loop cut, and glued again afterwards
    """  #399 (line in Coconut source)
    return _coconut_tail_call_of(withTrail)(func, lambda loop: glueTrail(func(cutTrail(loop))), trail)  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onLine)  #395 (line in Coconut source)


@_coconut_tco  #403 (line in Coconut source)
def onLineSegments(func: _coconut.typing.Callable[[_coconut.typing.Sequence[Segment]], _coconut.typing.Iterable[Segment]], trail: T.Any) -> Trail:  #403 (line in Coconut source)
    """
    onLineSegments :: ([Segment Closed v n] -> [Segment Closed v n]) -> Trail' Line v n -> Trail' Line v n
    """  #406 (line in Coconut source)
    return _coconut_tail_call_of(onLine)(lambda line: trailFromSegments(func(trailSegments(line))), trail)  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onLineSegments)  #403 (line in Coconut source)


if TYPE_CHECKING:  #410 (line in Coconut source)
    @_coconut_tco  #410 (line in Coconut source)
    def reverseTrail(trail: T.Any) -> Trail:  #410 (line in Coconut source)
        """
    reverseTrail :: Trail v n -> Trail v n
    """  #410 (line in Coconut source)

        if _coconut.isinstance(trail, Line):  #415 (line in Coconut source)
            xs = trail.segments  #415 (line in Coconut source)
            return Line(_reversed(xs))  #415 (line in Coconut source)
        if _coconut.isinstance(trail, Loop):  #416 (line in Coconut source)
            _coconut_case_trail_2 = trail  #416 (line in Coconut source)
            return glueTrail(reverseTrail(cutTrail(_coconut_case_trail_2)))  #416 (line in Coconut source)
        x = trail  #417 (line in Coconut source)
        return reverseTrail(toTrail(x))  #417 (line in Coconut source)


else:  #410 (line in Coconut source)
    @_coconut_tco  #410 (line in Coconut source)
    @_coconut_match_params('0 trail', {"trail": 'T.Any', "return": 'Trail'})  #413 (line in Coconut source)
    def reverseTrail(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #410 (line in Coconut source)
        """
    reverseTrail :: Trail v n -> Trail v n
    """  #410 (line in Coconut source)
        def _coconut_mock_2(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #410 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #410 (line in Coconut source)
        while True:  #410 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #410 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #410 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #410 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #410 (line in Coconut source)
            if not _coconut_match_check_6:  #415 (line in Coconut source)
                if _coconut_match_args_len == 1:  #415 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[0]  #415 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_52, Line):  #415 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_temp_52 if _coconut_type(_coconut_match_temp_52) is Line and _coconut.len(_coconut_match_temp_52) == 1 else _coconut_match_data_fields(_coconut_match_temp_52, Line, 'Line', 1)  #415 (line in Coconut source)
                        if _coconut_match_temp_53 is not None:  #415 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_53[0]  #415 (line in Coconut source)
                            if not _coconut_match_kwargs:  #415 (line in Coconut source)
                                _coconut_match_check_6 = True  #415 (line in Coconut source)
                if _coconut_match_check_6:  #415 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #415 (line in Coconut source)

                    return Line(_reversed(xs))  #415 (line in Coconut source)

            if not _coconut_match_check_6:  #416 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #416 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("trail" in _coconut_match_kwargs)):  #416 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("trail")  #416 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_54, Loop):  #416 (line in Coconut source)
                        _coconut_match_set_name_trail = _coconut_match_temp_54  #416 (line in Coconut source)
                        if not _coconut_match_kwargs:  #416 (line in Coconut source)
                            _coconut_match_check_6 = True  #416 (line in Coconut source)
                if _coconut_match_check_6:  #416 (line in Coconut source)
                    trail = _coconut_match_set_name_trail  #416 (line in Coconut source)

                    return _coconut_tail_call_of(glueTrail)(reverseTrail(cutTrail(trail)))  #416 (line in Coconut source)

            if not _coconut_match_check_6:  #417 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #417 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #417 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #417 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_55  #417 (line in Coconut source)
                    if not _coconut_match_kwargs:  #417 (line in Coconut source)
                        _coconut_match_check_6 = True  #417 (line in Coconut source)
                if _coconut_match_check_6:  #417 (line in Coconut source)
                    x = _coconut_match_set_name_x  #417 (line in Coconut source)

                    try:  #417 (line in Coconut source)
                        _coconut_tre_check_0 = reverseTrail is _coconut_recursive_func_3  #417 (line in Coconut source)
                    except _coconut.NameError:  #417 (line in Coconut source)
                        _coconut_tre_check_0 = False  #417 (line in Coconut source)
                    if _coconut_tre_check_0:  #417 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2(toTrail(x))  #417 (line in Coconut source)
                        continue  #417 (line in Coconut source)
                    else:  #417 (line in Coconut source)
                        return _coconut_tail_call_of(reverseTrail)(toTrail(x))  #417 (line in Coconut source)




            if _coconut_match_check_6 is False:  #410 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def reverseTrail:', _coconut_match_args, _coconut_match_kwargs)  #410 (line in Coconut source)
            return None  #410 (line in Coconut source)

    _coconut_recursive_func_3 = reverseTrail  #410 (line in Coconut source)



reverseLine = reverseTrail  #420 (line in Coconut source)
reverseLoop = reverseTrail  #421 (line in Coconut source)


@_coconut_tco  #424 (line in Coconut source)
def reverseLocTrail(trail: T.Any) -> Located[Trail]:  #424 (line in Coconut source)
    """
    reverseLocTrail :: Located (Trail v n) -> Located (Trail v n)
    """  #427 (line in Coconut source)
    return _coconut_tail_call_of(toLocTrail(trail).__reverseDomain__)()  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverseLocTrail)  #424 (line in Coconut source)


reverseLocLine = reverseLocTrail  #431 (line in Coconut source)
reverseLocLoop = reverseLocTrail  #432 (line in Coconut source)


# looking at them:


def isLoop(trail: T.Any) -> bool:  #438 (line in Coconut source)
    """
    isLoop :: Trail v n -> Bool
    """  #441 (line in Coconut source)
    return (isinstance)(toTrail(trail), Loop)  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isLoop)  #438 (line in Coconut source)


def isLine(trail: T.Any) -> bool:  #445 (line in Coconut source)
    """
    isLine :: Trail v n -> Bool
    """  #448 (line in Coconut source)
    return not isLoop(trail)  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isLine)  #445 (line in Coconut source)


def isTrailEmpty(trail: T.Any) -> bool:  #452 (line in Coconut source)
    """
    isTrailEmpty :: Trail v n -> Bool
    """  #455 (line in Coconut source)
    return toTrail(trail) == emptyTrail  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isTrailEmpty)  #452 (line in Coconut source)


isLineEmpty = isTrailEmpty  #459 (line in Coconut source)


def trailSegments(trail: T.Any) -> T.List[Segment]:  #462 (line in Coconut source)
    """
    trailSegments :: Trail v n -> [Segment Closed v n]
    """  #465 (line in Coconut source)
    return list(_segments(toTrail(trail)))  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trailSegments)  #462 (line in Coconut source)


lineSegments = trailSegments  #469 (line in Coconut source)


if TYPE_CHECKING:  #472 (line in Coconut source)
    @_coconut_tco  #472 (line in Coconut source)
    def loopSegments(trail: T.Any) -> (_coconut.typing.Tuple[T.List[Segment], OpenSegment]):  #472 (line in Coconut source)
        """
    loopSegments :: Trail' Loop v n -> ([Segment Closed v n], Segment Open v n)
    -- with the last one, whose end isn't known, on its own
    """  #472 (line in Coconut source)

        if _coconut.isinstance(trail, Loop):  #478 (line in Coconut source)
            xs = trail.segments  #478 (line in Coconut source)
            closing = trail.closing  #478 (line in Coconut source)
            return (list(xs), closing)  #478 (line in Coconut source)
        x = trail  #479 (line in Coconut source)
        return loopSegments(glueTrail(x))  #479 (line in Coconut source)


else:  #472 (line in Coconut source)
    @_coconut_tco  #472 (line in Coconut source)
    @_coconut_match_params('1 trail', {"trail": 'T.Any', "return": '(_coconut.typing.Tuple[T.List[Segment], OpenSegment])'})  #476 (line in Coconut source)
    def loopSegments(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #472 (line in Coconut source)
        """
    loopSegments :: Trail' Loop v n -> ([Segment Closed v n], Segment Open v n)
    -- with the last one, whose end isn't known, on its own
    """  #472 (line in Coconut source)
        def _coconut_mock_3(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #472 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #472 (line in Coconut source)
        while True:  #472 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #472 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #472 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #472 (line in Coconut source)
            if not _coconut_match_check_7:  #478 (line in Coconut source)
                if _coconut_match_args_len == 1:  #478 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[0]  #478 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_56, Loop):  #478 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_temp_56 if _coconut_type(_coconut_match_temp_56) is Loop and _coconut.len(_coconut_match_temp_56) == 2 else _coconut_match_data_fields(_coconut_match_temp_56, Loop, 'Loop', 2)  #478 (line in Coconut source)
                        if _coconut_match_temp_57 is not None:  #478 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_57[0]  #478 (line in Coconut source)
                            _coconut_match_set_name_closing = _coconut_match_temp_57[1]  #478 (line in Coconut source)
                            if not _coconut_match_kwargs:  #478 (line in Coconut source)
                                _coconut_match_check_7 = True  #478 (line in Coconut source)
                if _coconut_match_check_7:  #478 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #478 (line in Coconut source)
                    closing = _coconut_match_set_name_closing  #478 (line in Coconut source)

                    return (list(xs), closing)  #478 (line in Coconut source)

            if not _coconut_match_check_7:  #479 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #479 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #479 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_58  #479 (line in Coconut source)
                    if not _coconut_match_kwargs:  #479 (line in Coconut source)
                        _coconut_match_check_7 = True  #479 (line in Coconut source)
                if _coconut_match_check_7:  #479 (line in Coconut source)
                    x = _coconut_match_set_name_x  #479 (line in Coconut source)

                    try:  #479 (line in Coconut source)
                        _coconut_tre_check_0 = loopSegments is _coconut_recursive_func_4  #479 (line in Coconut source)
                    except _coconut.NameError:  #479 (line in Coconut source)
                        _coconut_tre_check_0 = False  #479 (line in Coconut source)
                    if _coconut_tre_check_0:  #479 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_3(glueTrail(x))  #479 (line in Coconut source)
                        continue  #479 (line in Coconut source)
                    else:  #479 (line in Coconut source)
                        return _coconut_tail_call_of(loopSegments)(glueTrail(x))  #479 (line in Coconut source)




            if _coconut_match_check_7 is False:  #472 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def loopSegments:', _coconut_match_args, _coconut_match_kwargs)  #472 (line in Coconut source)
            return None  #472 (line in Coconut source)

    _coconut_recursive_func_4 = loopSegments  #472 (line in Coconut source)



def trailOffsets(trail: T.Any) -> T.List[Vector]:  #482 (line in Coconut source)
    """
    trailOffsets :: Trail v n -> [v n]
    -- that of each segment
    """  #486 (line in Coconut source)
    return [x.offset for x in trailSegments(trail)]  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trailOffsets)  #482 (line in Coconut source)


lineOffsets = trailOffsets  #490 (line in Coconut source)
loopOffsets = trailOffsets  #491 (line in Coconut source)


@_coconut_tco  #494 (line in Coconut source)
def trailOffset(trail: T.Any) -> Vector:  #494 (line in Coconut source)
    """
    trailOffset :: Trail v n -> v n
    -- from its start to its end
    """  #498 (line in Coconut source)
    return _coconut_tail_call_of(withTrail)(lambda line: _starts(_segments(line))[-1], lambda _: V2(0, 0), trail)  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trailOffset)  #494 (line in Coconut source)


lineOffset = trailOffset  #502 (line in Coconut source)


def trailPoints(trail: T.Any) -> T.List[Point]:  #505 (line in Coconut source)
    """
    trailPoints :: Located (Trail v n) -> [Point v n]
    -- where its segments meet, and the ends of a line
    """  #509 (line in Coconut source)
    _coconut_where_start_0, _coconut_where_t_0 = toLocTrail(trail)  #511 (line in Coconut source)


    return [P(_plus(_coconut_where_start_0.unP, v)) for v in _starts(toTrail(_coconut_where_t_0).segments)]  #510 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(trailPoints)  #505 (line in Coconut source)


linePoints = trailPoints  #514 (line in Coconut source)
loopPoints = trailPoints  #515 (line in Coconut source)


@_coconut_tco  #518 (line in Coconut source)
def trailVertices_(tolerance: float, trail: T.Any) -> T.List[Point]:  #518 (line in Coconut source)
    """
    trailVertices' :: n -> Located (Trail v n) -> [Point v n]
    -- where a trail turns by enough that the difference between vectors with
    --  a length of 1, along both of its sides, is larger than tolerance
    """  #523 (line in Coconut source)
    start, t = toLocTrail(trail)  #524 (line in Coconut source)
    segments = _segments(t)  #525 (line in Coconut source)
    if not segments:  #526 (line in Coconut source)
        return _coconut_tail_call_of(trailPoints)(at(t, start))  #527 (line in Coconut source)
    points = [P(_plus(start.unP, v)) for v in _starts(segments)]  #528 (line in Coconut source)
    ends = [  #529 (line in Coconut source)
        (_unit(x.__tangentAtStart__()), _unit(x.__tangentAtEnd__())) for x in segments]  #530 (line in Coconut source)
    turns = [  #532 (line in Coconut source)
        _distance(into, out) > tolerance for (_, into), (out, _) in windowsof(2, ends)]  #533 (line in Coconut source)
    if (isinstance)(t, Loop):  #535 (line in Coconut source)
        around = [_distance(ends[-1][1], ends[0][0]) > tolerance, *turns]  #536 (line in Coconut source)
        return [p for p, turned in zip(points, around) if turned]  #537 (line in Coconut source)
    return [  #538 (line in Coconut source)
        points[0], *(p for p, turned in zip(points[1:], turns) if turned), points[-1]]  #539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trailVertices_)  #518 (line in Coconut source)


@_coconut_tco  #543 (line in Coconut source)
def _unit(v: Vector) -> Vector:  #543 (line in Coconut source)
    length = _math.hypot(v.x, v.y)  #544 (line in Coconut source)
    if length:  #545 (line in Coconut source)
        return _coconut_tail_call_of(V2)(v.x / length, v.y / length)  #545 (line in Coconut source)
    return v  #545 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unit)  #543 (line in Coconut source)


@_coconut_tco  #548 (line in Coconut source)
def _distance(u: Vector, v: Vector) -> float:  #548 (line in Coconut source)
    return _coconut_tail_call_of(_math.hypot)(u.x - v.x, u.y - v.y)  #548 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_distance)  #548 (line in Coconut source)


@_coconut_tco  #551 (line in Coconut source)
def trailVertices(trail: T.Any) -> T.List[Point]:  #551 (line in Coconut source)
    """
    trailVertices :: Located (Trail v n) -> [Point v n]
    -- its corners, and the ends of a line
    """  #555 (line in Coconut source)
    return _coconut_tail_call_of(trailVertices_)(1e-14, trail)  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trailVertices)  #551 (line in Coconut source)


lineVertices_ = trailVertices_  #559 (line in Coconut source)
loopVertices_ = trailVertices_  #560 (line in Coconut source)
lineVertices = trailVertices  #561 (line in Coconut source)
loopVertices = trailVertices  #562 (line in Coconut source)


if TYPE_CHECKING:  #565 (line in Coconut source)
    @_coconut_tco  #565 (line in Coconut source)
    def toPoints(points: T.Any) -> _coconut.typing.Iterable[Point]:  #565 (line in Coconut source)
        """
    -- (an addition of the prelude) points as they are, or the vertices of
    --  anything that's a trail: a list of points is TrailLike in Haskell,
    --  which is why its regPoly(5, 1) can be either
    """  #565 (line in Coconut source)

        _coconut_case_item_4 = points  #572 (line in Coconut source)
        if _coconut.bool():  #572 (line in Coconut source)
            x = _coconut_sentinel  #572 (line in Coconut source)
            return trailVertices(x)  #572 (line in Coconut source)
        _coconut_case_points_0 = _coconut_sentinel  #573 (line in Coconut source)
        return _coconut_case_points_0  #573 (line in Coconut source)


else:  #565 (line in Coconut source)
    @_coconut_tco  #565 (line in Coconut source)
    @_coconut_match_params('0 points', {"points": 'T.Any', "return": '_coconut.typing.Iterable[Point]'})  #570 (line in Coconut source)
    def toPoints(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #565 (line in Coconut source)
        """
    -- (an addition of the prelude) points as they are, or the vertices of
    --  anything that's a trail: a list of points is TrailLike in Haskell,
    --  which is why its regPoly(5, 1) can be either
    """  #565 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #565 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #565 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #565 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #565 (line in Coconut source)
        if not _coconut_match_check_8:  #572 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #572 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #572 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #572 (line in Coconut source)
                if (defines)(_coconut_match_temp_59, "__toLocTrail__"):  #572 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_59  #572 (line in Coconut source)
                    if not _coconut_match_kwargs:  #572 (line in Coconut source)
                        _coconut_match_check_8 = True  #572 (line in Coconut source)
            if _coconut_match_check_8:  #572 (line in Coconut source)
                x = _coconut_match_set_name_x  #572 (line in Coconut source)

                return _coconut_tail_call_of(trailVertices)(x)  #572 (line in Coconut source)

        if not _coconut_match_check_8:  #573 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #573 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("points" in _coconut_match_kwargs)):  #573 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("points")  #573 (line in Coconut source)
                _coconut_match_set_name_points = _coconut_match_temp_60  #573 (line in Coconut source)
                if not _coconut_match_kwargs:  #573 (line in Coconut source)
                    _coconut_match_check_8 = True  #573 (line in Coconut source)
            if _coconut_match_check_8:  #573 (line in Coconut source)
                points = _coconut_match_set_name_points  #573 (line in Coconut source)

                return points  #573 (line in Coconut source)



        if _coconut_match_check_8 is False:  #565 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toPoints:', _coconut_match_args, _coconut_match_kwargs)  #565 (line in Coconut source)




def trailLocSegments(trail: T.Any) -> T.List[Located[Segment]]:  #576 (line in Coconut source)
    """
    trailLocSegments :: Located (Trail v n) -> [Located (Segment Closed v n)]
    """  #579 (line in Coconut source)
    start, t = toLocTrail(trail)  #580 (line in Coconut source)
    segments = _segments(t)  #581 (line in Coconut source)
    return [at(x, P(_plus(start.unP, v))) for v, x in zip(_starts(segments), segments)]  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trailLocSegments)  #576 (line in Coconut source)


def fixTrail(trail: T.Any) -> T.List[FixedSegment]:  #585 (line in Coconut source)
    """
    fixTrail :: Located (Trail v n) -> [FixedSegment v n]
    """  #588 (line in Coconut source)
    return (list)(map(mkFixedSeg, trailLocSegments(trail)))  #589 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fixTrail)  #585 (line in Coconut source)


@_coconut_tco  #592 (line in Coconut source)
def unfixTrail(segments: _coconut.typing.Sequence[FixedSegment]) -> Located[Trail]:  #592 (line in Coconut source)
    """
    unfixTrail :: [FixedSegment v n] -> Located (Trail v n)
    -- which only looks at where the first one starts
    """  #596 (line in Coconut source)
    located = (list)(map(fromFixedSeg, segments))  #597 (line in Coconut source)
    return _coconut_tail_call_of(at)(  #598 (line in Coconut source)
        trailFromSegments((x.unLoc for x in located)),  #599 (line in Coconut source)
        located[0].loc if located else origin)  #600 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfixTrail)  #592 (line in Coconut source)


__all__ = [  #604 (line in Coconut source)
    "Trail",  #605 (line in Coconut source)
    "Line",  #606 (line in Coconut source)
    "Loop",  #607 (line in Coconut source)
    "emptyLine",  #608 (line in Coconut source)
    "emptyTrail",  #609 (line in Coconut source)
    "trailFromSegments",  #610 (line in Coconut source)
    "lineFromSegments",  #611 (line in Coconut source)
    "loopFromSegments",  #612 (line in Coconut source)
    "trailFromOffsets",  #613 (line in Coconut source)
    "lineFromOffsets",  #614 (line in Coconut source)
    "trailFromVertices",  #615 (line in Coconut source)
    "lineFromVertices",  #616 (line in Coconut source)
    "toLocTrail",  #617 (line in Coconut source)
    "toTrail",  #618 (line in Coconut source)
    "glueTrail",  #619 (line in Coconut source)
    "glueLine",  #620 (line in Coconut source)
    "closeTrail",  #621 (line in Coconut source)
    "closeLine",  #622 (line in Coconut source)
    "cutTrail",  #623 (line in Coconut source)
    "cutLoop",  #624 (line in Coconut source)
    "withTrail",  #625 (line in Coconut source)
    "onTrail",  #626 (line in Coconut source)
    "withLine",  #627 (line in Coconut source)
    "onLine",  #628 (line in Coconut source)
    "onLineSegments",  #629 (line in Coconut source)
    "reverseTrail",  #630 (line in Coconut source)
    "reverseLine",  #631 (line in Coconut source)
    "reverseLoop",  #632 (line in Coconut source)
    "reverseLocTrail",  #633 (line in Coconut source)
    "reverseLocLine",  #634 (line in Coconut source)
    "reverseLocLoop",  #635 (line in Coconut source)
    "isLoop",  #636 (line in Coconut source)
    "isLine",  #637 (line in Coconut source)
    "isTrailEmpty",  #638 (line in Coconut source)
    "isLineEmpty",  #639 (line in Coconut source)
    "trailSegments",  #640 (line in Coconut source)
    "lineSegments",  #641 (line in Coconut source)
    "loopSegments",  #642 (line in Coconut source)
    "trailOffsets",  #643 (line in Coconut source)
    "lineOffsets",  #644 (line in Coconut source)
    "loopOffsets",  #645 (line in Coconut source)
    "trailOffset",  #646 (line in Coconut source)
    "lineOffset",  #647 (line in Coconut source)
    "trailPoints",  #648 (line in Coconut source)
    "linePoints",  #649 (line in Coconut source)
    "loopPoints",  #650 (line in Coconut source)
    "trailVertices_",  #651 (line in Coconut source)
    "lineVertices_",  #652 (line in Coconut source)
    "loopVertices_",  #653 (line in Coconut source)
    "trailVertices",  #654 (line in Coconut source)
    "toPoints",  #655 (line in Coconut source)
    "lineVertices",  #656 (line in Coconut source)
    "loopVertices",  #657 (line in Coconut source)
    "trailLocSegments",  #658 (line in Coconut source)
    "fixTrail",  #659 (line in Coconut source)
    "unfixTrail"]  #660 (line in Coconut source)
