#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x10e78e74

# Compiled with Coconut version 3.4.0-post_dev144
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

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
                raise _coconut_FunctionMatchError('case def __mappend__', _coconut_match_args, _coconut_match_kwargs)  #65 (line in Coconut source)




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
                raise _coconut_FunctionMatchError('case def __transform__', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)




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
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #96 (line in Coconut source)
                _coconut_match_set_name_start = _coconut.unmatched  #96 (line in Coconut source)
                _coconut_match_set_name_segment = _coconut.unmatched  #96 (line in Coconut source)
                _coconut_match_set_name_u = _coconut.unmatched  #96 (line in Coconut source)
                start = _coconut.unmatched  #96 (line in Coconut source)
                segment = _coconut.unmatched  #96 (line in Coconut source)
                u = _coconut.unmatched  #96 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 4):  #96 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_case_match_to_0[1]  #96 (line in Coconut source)
                _coconut_match_set_name_segment = _coconut_case_match_to_0[2]  #96 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_case_match_to_0[3]  #96 (line in Coconut source)
                _coconut_case_match_check_0 = True  #96 (line in Coconut source)
            if _coconut_case_match_check_0:  #96 (line in Coconut source)
                start = _coconut_match_set_name_start  #96 (line in Coconut source)
                segment = _coconut_match_set_name_segment  #96 (line in Coconut source)
                u = _coconut_match_set_name_u  #96 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #96 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, start, segment, u)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #96 (line in Coconut source)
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
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #107 (line in Coconut source)
                _coconut_match_set_name_segment = _coconut.unmatched  #107 (line in Coconut source)
                _coconut_match_set_name_u = _coconut.unmatched  #107 (line in Coconut source)
                segment = _coconut.unmatched  #107 (line in Coconut source)
                u = _coconut.unmatched  #107 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 4):  #107 (line in Coconut source)
                _coconut_match_set_name_segment = _coconut_case_match_to_1[2]  #107 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_case_match_to_1[3]  #107 (line in Coconut source)
                _coconut_case_match_check_1 = True  #107 (line in Coconut source)
            if _coconut_case_match_check_1:  #107 (line in Coconut source)
                segment = _coconut_match_set_name_segment  #107 (line in Coconut source)
                u = _coconut_match_set_name_u  #107 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #107 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, _, segment, u)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #107 (line in Coconut source)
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
        return _coconut_tail_call_of(_length)(  #128 (line in Coconut source)
            _segments(self), eps)  #129 (line in Coconut source)


    @_coconut_tco  #132 (line in Coconut source)
    def __arcLengthToParam__(self: Trail, eps: float, length: float) -> float:  # pyright: ignore[reportGeneralTypeIssues]  #132 (line in Coconut source)
        return _coconut_tail_call_of(_param_at)(  #132 (line in Coconut source)
            eps, _segments(self), length)  #133 (line in Coconut source)


    def __toTrail__(self: Trail) -> Trail:  # pyright: ignore[reportGeneralTypeIssues]  #136 (line in Coconut source)
        return self  #136 (line in Coconut source)


    # places along some segments, each of which gets the same share of the numbers from 0 to 1:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #56 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Trail = _coconut.class_named(_coconut_py_str('Trail'))(_coconut_union_Trail)  #56 (line in Coconut source)
class Line(_coconut_union_Trail, _coconut.NamedTuple("Line", [("segments", '_Segments')]), _coconut.union_variant):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('segments',)  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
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
class Loop(_coconut_union_Trail, _coconut.NamedTuple("Loop", [("segments", '_Segments'), ("closing", 'OpenSegment')]), _coconut.union_variant):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('segments', 'closing')  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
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
    Trail: _coconut.typing.TypeAlias = Line | Loop  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    _coconut_union_Trail.__union_variants__ = (Line, Loop)  #56 (line in Coconut source)
    _coconut_union_Trail.__union__ = _coconut_union_Trail  #56 (line in Coconut source)
    Trail = _coconut_union_Trail  #56 (line in Coconut source)

def _place(total: int, t: float) -> (_coconut.typing.Tuple[int, float]):  #142 (line in Coconut source)
    """Which segment that is, and how far along it."""  #143 (line in Coconut source)
    if t < 0:  #144 (line in Coconut source)
        return (0, t * total)  #145 (line in Coconut source)
    if t >= 1:  #146 (line in Coconut source)
        return (total - 1, 1 + (t - 1) * total)  #147 (line in Coconut source)
    whole = _math.floor(t * total)  #148 (line in Coconut source)
    return (whole, t * total - whole)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_place)  #142 (line in Coconut source)


def _along(trail: Trail, t: float) -> _coconut.typing.Optional[((_coconut.typing.Tuple[int, Vector, Segment, float]))]:  #152 (line in Coconut source)
    """The segment at some place, with its index, where it starts, and how far along it the place is."""  #153 (line in Coconut source)
    segments = _segments(trail)  #154 (line in Coconut source)
    if not segments:  #155 (line in Coconut source)
        return None  #156 (line in Coconut source)
    index, u = _place(len(segments), t % 1 if (_coconut.isinstance)(trail, Loop) else t)  #157 (line in Coconut source)
    return (index, _starts(segments[:index])[-1], segments[index], u)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_along)  #152 (line in Coconut source)


def _split(segments: _Segments, t: float) -> (_coconut.typing.Tuple[_Segments, _Segments, _coconut.typing.Callable[[float], float]]):  #161 (line in Coconut source)
    """What's before a place and after it, and how to turn a place in all of it into one in what's before."""  #162 (line in Coconut source)
    if not segments:  #163 (line in Coconut source)
        return ((), (), ident)  #164 (line in Coconut source)
    total = len(segments)  #165 (line in Coconut source)
    index, u = _place(total, t)  #166 (line in Coconut source)
    first, second = ((), segments[index:index + 1]) if u == 0 else (segments[index:index + 1], ()) if u == 1 else (  #167 (line in Coconut source)
        (x,) for x in segments[index].__splitAtParam__(u))  #168 (line in Coconut source)
    before, after = (*segments[:index], *first), (*second, *segments[index + 1:])  #170 (line in Coconut source)

    last, share = (index - 1, 1) if u == 0 else (index, u)  #172 (line in Coconut source)

    def rescaled(t1: float) -> float:  #174 (line in Coconut source)
        at_index, at_share = _place(total, t1)  #175 (line in Coconut source)
        return (  #176 (line in Coconut source)
            (at_index + at_share / share) / (last + 1)  #177 (line in Coconut source)
            if at_index == last  #178 (line in Coconut source)
            else t1 * total / (last + 1))  #179 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(rescaled, None, lambda: {"float": lambda: float})  #174 (line in Coconut source)


    return (before, after, rescaled)  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split)  #161 (line in Coconut source)


def _reversed(segments: _Segments) -> _Segments:  #185 (line in Coconut source)
    return tuple(  #185 (line in Coconut source)
        (x.__reverseDomain__() for x in reversed(segments)))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reversed)  #185 (line in Coconut source)


if TYPE_CHECKING:  #190 (line in Coconut source)
    @_coconut_tco  #190 (line in Coconut source)
    def _section(segments: _Segments, t1: float, t2: float) -> _Segments:  #190 (line in Coconut source)

        if t2 == 0:  #192 (line in Coconut source)
            return _reversed(_split(segments, t1)[0])  #192 (line in Coconut source)
        if t1 <= t2:  #193 (line in Coconut source)
            before, _, rescaled = _split(segments, t2)  #194 (line in Coconut source)
            return _split(before, rescaled(t1))[1]  #195 (line in Coconut source)
        return _reversed(_section(segments, t2, t1))  #196 (line in Coconut source)


else:  #190 (line in Coconut source)
    @_coconut_tco  #190 (line in Coconut source)
    @_coconut_match_params('0 segments, t1, t2', {"segments": '_Segments', "t1": 'float', "t2": 'float', "return": '_Segments'})  #190 (line in Coconut source)
    def _section(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #190 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #190 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #190 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #190 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #190 (line in Coconut source)
        if not _coconut_match_check_2:  #192 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #192 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("segments" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t2" in _coconut_match_kwargs)):  #192 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("segments")  #192 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t1")  #192 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t2")  #192 (line in Coconut source)
                _coconut_match_set_name_segments = _coconut_match_temp_13  #192 (line in Coconut source)
                _coconut_match_set_name_t1 = _coconut_match_temp_14  #192 (line in Coconut source)
                _coconut_match_set_name_t2 = _coconut_match_temp_15  #192 (line in Coconut source)
                if not _coconut_match_kwargs:  #192 (line in Coconut source)
                    _coconut_match_check_2 = True  #192 (line in Coconut source)
            if _coconut_match_check_2:  #192 (line in Coconut source)
                segments = _coconut_match_set_name_segments  #192 (line in Coconut source)
                t1 = _coconut_match_set_name_t1  #192 (line in Coconut source)
                t2 = _coconut_match_set_name_t2  #192 (line in Coconut source)
                if t2 == 0:  #192 (line in Coconut source)

                    return _coconut_tail_call_of(_reversed)(_split(segments, t1)[0])  #192 (line in Coconut source)
                else:  #192 (line in Coconut source)
                    _coconut_match_check_2 = False  #192 (line in Coconut source)

        if not _coconut_match_check_2:  #193 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #193 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("segments" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t2" in _coconut_match_kwargs)):  #193 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("segments")  #193 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t1")  #193 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t2")  #193 (line in Coconut source)
                _coconut_match_set_name_segments = _coconut_match_temp_16  #193 (line in Coconut source)
                _coconut_match_set_name_t1 = _coconut_match_temp_17  #193 (line in Coconut source)
                _coconut_match_set_name_t2 = _coconut_match_temp_18  #193 (line in Coconut source)
                if not _coconut_match_kwargs:  #193 (line in Coconut source)
                    _coconut_match_check_2 = True  #193 (line in Coconut source)
            if _coconut_match_check_2:  #193 (line in Coconut source)
                segments = _coconut_match_set_name_segments  #193 (line in Coconut source)
                t1 = _coconut_match_set_name_t1  #193 (line in Coconut source)
                t2 = _coconut_match_set_name_t2  #193 (line in Coconut source)
                if t1 <= t2:  #193 (line in Coconut source)

                    before, _, rescaled = _split(segments, t2)  #194 (line in Coconut source)
                    return _split(before, rescaled(t1))[1]  #195 (line in Coconut source)
                else:  #193 (line in Coconut source)
                    _coconut_match_check_2 = False  #193 (line in Coconut source)

        if not _coconut_match_check_2:  #196 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #196 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("segments" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t2" in _coconut_match_kwargs)):  #196 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("segments")  #196 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t1")  #196 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t2")  #196 (line in Coconut source)
                _coconut_match_set_name_segments = _coconut_match_temp_19  #196 (line in Coconut source)
                _coconut_match_set_name_t1 = _coconut_match_temp_20  #196 (line in Coconut source)
                _coconut_match_set_name_t2 = _coconut_match_temp_21  #196 (line in Coconut source)
                if not _coconut_match_kwargs:  #196 (line in Coconut source)
                    _coconut_match_check_2 = True  #196 (line in Coconut source)
            if _coconut_match_check_2:  #196 (line in Coconut source)
                segments = _coconut_match_set_name_segments  #196 (line in Coconut source)
                t1 = _coconut_match_set_name_t1  #196 (line in Coconut source)
                t2 = _coconut_match_set_name_t2  #196 (line in Coconut source)

                return _coconut_tail_call_of(_reversed)(_section(segments, t2, t1))  #196 (line in Coconut source)



        if _coconut_match_check_2 is False:  #190 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _section', _coconut_match_args, _coconut_match_kwargs)  #190 (line in Coconut source)




def _length(segments: _Segments, eps: float) -> (_coconut.typing.Tuple[float, float]):  #199 (line in Coconut source)
    bounds = [x.__arcLengthBounded__(eps / len(segments)) for x in segments]  #200 (line in Coconut source)
    return (sum((lo for lo, _ in bounds)), sum((hi for _, hi in bounds)))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_length)  #199 (line in Coconut source)


def _param_at(eps: float, segments: _Segments, length: float) -> float:  #204 (line in Coconut source)
    if not segments:  #205 (line in Coconut source)
        return 0  #206 (line in Coconut source)
    total = len(segments)  #207 (line in Coconut source)
    sums = (  #208 (line in Coconut source)
        (list)(  #212 (line in Coconut source)
        scan(  #209 (line in Coconut source)
            (_coconut.operator.add), (_mid(x.__arcLengthBounded__(eps / (2 * total))) for x in segments), 0.0)))  #210 (line in Coconut source)
    index = min(total - 1, len([x for x in sums[1:] if x <= length]))  #214 (line in Coconut source)
    return (  #215 (line in Coconut source)
        (index + segments[index].__arcLengthToParam__(eps / 2, length - sums[index]))  #216 (line in Coconut source)
        / total)  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_param_at)  #204 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def _envelope(segments: _coconut.typing.Sequence[FixedSegment]) -> Envelope:  #221 (line in Coconut source)
    """Of many segments, which is faster than joining theirs."""  #222 (line in Coconut source)
    if not segments:  #223 (line in Coconut source)
        return emptyEnvelope  #224 (line in Coconut source)
    ends = [segments[0].p0.unP, *(x.p1.unP for x in segments)]  #225 (line in Coconut source)
    curves = [  #226 (line in Coconut source)
        (x.p0.unP, x.c1.unP, x.c2.unP, x.p1.unP)  #227 (line in Coconut source)
        for x in segments  #228 (line in Coconut source)
        if (isinstance)(x, FCubic)]  #229 (line in Coconut source)

    def reach(x: float, y: float) -> float:  #232 (line in Coconut source)
        dot = lambda v: x * v.x + y * v.y  #233 (line in Coconut source)
        return max([  #234 (line in Coconut source)
            *map(dot, ends),  #235 (line in Coconut source)
            *(_reach(dot(u), dot(c1), dot(c2), dot(v)) for u, c1, c2, v in curves)])  #236 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(reach, None, lambda: {"float": lambda: float})  #232 (line in Coconut source)


    return _coconut_tail_call_of(Envelope)((reach,))  #239 (line in Coconut source)


# making them:


#: emptyLine, emptyTrail :: Trail v n
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_envelope)  #221 (line in Coconut source)


emptyLine: Trail = Line(())  #246 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #246 (line in Coconut source)
emptyTrail = emptyLine  #247 (line in Coconut source)


def trailFromSegments(segments: _coconut.typing.Iterable[Segment]) -> Trail:  #250 (line in Coconut source)
    """
    trailFromSegments :: [Segment Closed v n] -> Trail v n
    """  #253 (line in Coconut source)
    return Line(tuple(segments))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trailFromSegments)  #250 (line in Coconut source)


lineFromSegments = trailFromSegments  #257 (line in Coconut source)


def loopFromSegments(segments: _coconut.typing.Iterable[Segment], closing: OpenSegment) -> Trail:  #260 (line in Coconut source)
    """
    loopFromSegments :: [Segment Closed v n] -> Segment Open v n -> Trail' Loop v n
    -- with another segment that goes back to the start
    """  #264 (line in Coconut source)
    return Loop(tuple(segments), closing)  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loopFromSegments)  #260 (line in Coconut source)


def trailFromOffsets(offsets: _coconut.typing.Iterable[Vector]) -> Trail:  #268 (line in Coconut source)
    """
    trailFromOffsets :: [v n] -> Trail v n
    -- of straight lines
    """  #272 (line in Coconut source)
    return Line(tuple(map(Linear, offsets)))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trailFromOffsets)  #268 (line in Coconut source)


lineFromOffsets = trailFromOffsets  #276 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def trailFromVertices(points: _coconut.typing.Iterable[Point]) -> Trail:  #279 (line in Coconut source)
    """
    trailFromVertices :: [Point v n] -> Trail v n
    -- of straight lines between points, but not located where they are:
    --  that's fromVertices
    """  #284 (line in Coconut source)
    return _coconut_tail_call_of(trailFromOffsets)((q.unP - p.unP for p, q in windowsof(2, points)))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trailFromVertices)  #279 (line in Coconut source)


lineFromVertices = trailFromVertices  #288 (line in Coconut source)


# from other things:


@_coconut_tco  #294 (line in Coconut source)
def toLocTrail(x: T.Any) -> Located[Trail]:  #294 (line in Coconut source)
    """
    -- (an addition of the prelude) the trail that something is, such as a
    --  diagram, or a path, of only one
    """  #298 (line in Coconut source)
    if (isinstance)(x, Located) and (_coconut.isinstance)(x.unLoc, (Line, Loop)):  #300 (line in Coconut source)
        return x  #300 (line in Coconut source)
    if (isinstance)(x, Located):  #301 (line in Coconut source)
        return _coconut_tail_call_of(mapLoc)(toTrail, x)  #301 (line in Coconut source)
    if (defines)(x, "__toLocTrail__"):  #302 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__toLocTrail__"))()  #302 (line in Coconut source)
    return _coconut_tail_call_of(at)(toTrail(x), origin)  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toLocTrail)  #294 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def toTrail(x: T.Any) -> Trail:  #307 (line in Coconut source)
    """
    -- (an addition of the prelude) the trail that something is, without where
    """  #310 (line in Coconut source)
    while True:  #307 (line in Coconut source)
        if (defines)(x, "__toTrail__"):  #312 (line in Coconut source)
            return _coconut_tail_call_of(method(x, "__toTrail__"))()  #312 (line in Coconut source)
        if (defines)(x, "__toLocTrail__"):  #313 (line in Coconut source)
            return method(x, "__toLocTrail__")().unLoc  #313 (line in Coconut source)
        if (isinstance)(x, Located):  #314 (line in Coconut source)
            try:  #314 (line in Coconut source)
                _coconut_tre_check_0 = toTrail is _coconut_recursive_func_0  #314 (line in Coconut source)
            except _coconut.NameError:  #314 (line in Coconut source)
                _coconut_tre_check_0 = False  #314 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #314 (line in Coconut source)
                (x,) = (x.unLoc,)  #314 (line in Coconut source)
                continue  #314 (line in Coconut source)
            else:  #314 (line in Coconut source)
                return _coconut_tail_call_of(toTrail)(x.unLoc)  #314 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("ToPath", x)  #315 (line in Coconut source)
        return None  #307 (line in Coconut source)





_coconut_recursive_func_0 = toTrail  #307 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toTrail)  #307 (line in Coconut source)


# changing them:
if TYPE_CHECKING:  #322 (line in Coconut source)
    @_coconut_tco  #322 (line in Coconut source)
    def glueTrail(trail: T.Any) -> Trail:  #322 (line in Coconut source)
        """
    glueTrail :: Trail v n -> Trail v n
    -- a loop from a line that already ends where it starts, or should
    """  #322 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Linear, 'Linear', 1)  # type: _coconut_matched_fields  #329 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Cubic, 'Cubic', 3)  # type: _coconut_matched_fields  #330 (line in Coconut source)
        if _coconut.isinstance(trail, Line) and _coconut.isinstance(trail.segments, _coconut.abc.Sequence) and not _coconut.isinstance(trail.segments, (_coconut.str, _coconut.bytes)) and _coconut.len(trail.segments) == 0 and _coconut.bool():  #328 (line in Coconut source)
            return Loop((), openLinear)  #328 (line in Coconut source)
        _coconut_case_item_0 = trail  #329 (line in Coconut source)
        if _coconut.bool():  #329 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Line)  #329 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0.segments, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0.segments, (_coconut.str, _coconut.bytes))  #329 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0.segments) >= 1  #329 (line in Coconut source)
            _coconut_case_item_1 = _coconut_case_item_0.segments[-1]  # pyright: ignore[reportGeneralTypeIssues]  #329 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Linear)  #329 (line in Coconut source)
            _coconut_case_xs_2 = _coconut.list(_coconut_case_item_0.segments)[0:-1]  #329 (line in Coconut source)
            return Loop(tuple(_coconut_case_xs_2), openLinear)  #329 (line in Coconut source)
        _coconut_case_item_2 = trail  #330 (line in Coconut source)
        if _coconut.bool():  #330 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Line)  #330 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2.segments, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2.segments, (_coconut.str, _coconut.bytes))  #330 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2.segments) >= 1  #330 (line in Coconut source)
            _coconut_case_item_3 = _coconut_case_item_2.segments[-1]  # pyright: ignore[reportGeneralTypeIssues]  #330 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Cubic)  #330 (line in Coconut source)
            c1 = _coconut.data_fields_tuple(_coconut.fields_of(Cubic)(_coconut_case_item_3))[0]  #330 (line in Coconut source)
            c2 = _coconut.data_fields_tuple(_coconut.fields_of(Cubic)(_coconut_case_item_3))[1]  #330 (line in Coconut source)
            _coconut_case_xs_3 = _coconut.list(_coconut_case_item_2.segments)[0:-1]  #330 (line in Coconut source)
            return Loop(tuple(_coconut_case_xs_3), OpenCubic(c1, c2))  #330 (line in Coconut source)
        if _coconut.isinstance(trail, Loop):  #331 (line in Coconut source)
            _coconut_case_trail_0 = trail  #331 (line in Coconut source)
            return _coconut_case_trail_0  #331 (line in Coconut source)
        x = _coconut_sentinel  #332 (line in Coconut source)
        return glueTrail(toTrail(x))  #332 (line in Coconut source)


else:  #322 (line in Coconut source)
    @_coconut_tco  #322 (line in Coconut source)
    @_coconut_match_params('0 trail', {"trail": 'T.Any', "return": 'Trail'})  #322 (line in Coconut source)
    def glueTrail(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #322 (line in Coconut source)
        """
    glueTrail :: Trail v n -> Trail v n
    -- a loop from a line that already ends where it starts, or should
    """  #322 (line in Coconut source)
        while True:  #322 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #322 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #322 (line in Coconut source)

            _coconut_match_iterators_0 = _coconut_match_iterators()  #322 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #322 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #322 (line in Coconut source)
            if not _coconut_match_check_3:  #328 (line in Coconut source)
                if not TYPE_CHECKING:  #328 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Line)) if _coconut_match_args_len == 1 else False  #328 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #328 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #328 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_args[0]  #328 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_22, Line)):  #328 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is Line and _coconut.len(_coconut_match_temp_22) == 1 else _coconut_match_data_fields(_coconut_match_temp_22, Line, 'Line', 1)  #328 (line in Coconut source)
                            if _coconut_match_temp_23 is not None:  #328 (line in Coconut source)
                                _coconut_match_temp_24 = _coconut_match_temp_23[0]  #328 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_24, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_24) == 0):  #328 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #328 (line in Coconut source)
                                        _coconut_match_check_3 = True  #328 (line in Coconut source)
                    if _coconut_match_check_3:  #328 (line in Coconut source)
                        if _coconut_match_iterators_0 and not TYPE_CHECKING:  #328 (line in Coconut source)
                            _coconut_match_iterators_0.clear()  #328 (line in Coconut source)
                        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #328 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Line(()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #328 (line in Coconut source)

                        return Loop((), openLinear)  #328 (line in Coconut source)

            if not _coconut_match_check_3:  #329 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #329 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #329 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_args[0]  #329 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_25, Line)):  #329 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is Line and _coconut.len(_coconut_match_temp_25) == 1 else _coconut_match_data_fields(_coconut_match_temp_25, Line, 'Line', 1)  #329 (line in Coconut source)
                            if _coconut_match_temp_26 is not None:  #329 (line in Coconut source)
                                _coconut_match_temp_27 = _coconut_match_temp_26[0]  #329 (line in Coconut source)
                                if (not TYPE_CHECKING and _coconut_type(_coconut_match_temp_27) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_27, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_27, "ndim", 1) != 0)):  #329 (line in Coconut source)
                                    _coconut_match_temp_28 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_temp_27), _coconut_match_temp_27)) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_27) is not _coconut.list else _coconut_match_temp_27  #329 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_28) >= 1:  #329 (line in Coconut source)
                                        _coconut_match_temp_29 = _coconut_match_temp_28[-1]  #329 (line in Coconut source)
                                        if _coconut.isinstance(_coconut_match_temp_29, Linear if TYPE_CHECKING or _coconut_type(Linear) is _coconut_type else _coconut_checkable(Linear)):  #329 (line in Coconut source)
                                            _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, Linear, 'Linear', 1)  # type: _coconut_matched_fields  #329 (line in Coconut source)
                                            _coconut_match_temp_31 = _coconut_match_temp_28[:-1]  #329 (line in Coconut source)
                                            if _coconut_match_temp_30 is not None:  #329 (line in Coconut source)
                                                _coconut_match_set_name_xs = _coconut_match_temp_31  #329 (line in Coconut source)
                                                if not _coconut_match_kwargs:  #329 (line in Coconut source)
                                                    _coconut_match_check_3 = True  #329 (line in Coconut source)
                                            elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #329 (line in Coconut source)
                                                _coconut_match_check_3 = None  #329 (line in Coconut source)
                                                _coconut_match_left_out_0 = (_coconut_match_temp_29, Linear, 'Linear', 1, ())  #329 (line in Coconut source)
                    if _coconut_match_check_3:  #329 (line in Coconut source)
                        xs = _coconut_match_set_name_xs  #329 (line in Coconut source)
                        if _coconut_match_iterators_0 and not TYPE_CHECKING:  #329 (line in Coconut source)
                            _coconut_match_iterators_0.clear()  #329 (line in Coconut source)
                        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_27, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_27, _coconut.str_like_types))):  #329 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Line((*xs, Linear(_))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #329 (line in Coconut source)

                        return Loop(tuple(xs), openLinear)  #329 (line in Coconut source)

            if not _coconut_match_check_3:  #330 (line in Coconut source)
                if _coconut_match_args_len == 1:  #330 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0]  #330 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_32, Line):  #330 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is Line and _coconut.len(_coconut_match_temp_32) == 1 else _coconut_match_data_fields(_coconut_match_temp_32, Line, 'Line', 1)  #330 (line in Coconut source)
                        if _coconut_match_temp_33 is not None:  #330 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut_match_temp_33[0]  #330 (line in Coconut source)
                            if (not TYPE_CHECKING and _coconut_type(_coconut_match_temp_34) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_34, "ndim", 1) != 0)):  #330 (line in Coconut source)
                                _coconut_match_temp_35 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_temp_34), _coconut_match_temp_34)) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_34) is not _coconut.list else _coconut_match_temp_34  #330 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_35) >= 1:  #330 (line in Coconut source)
                                    _coconut_match_temp_36 = _coconut_match_temp_35[-1]  #330 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_match_temp_36, Cubic if TYPE_CHECKING or _coconut_type(Cubic) is _coconut_type else _coconut_checkable(Cubic)):  #330 (line in Coconut source)
                                        _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, Cubic, 'Cubic', 3)  # type: _coconut_matched_fields  #330 (line in Coconut source)
                                        _coconut_match_temp_38 = _coconut_match_temp_35[:-1]  #330 (line in Coconut source)
                                        if _coconut_match_temp_37 is not None:  #330 (line in Coconut source)
                                            _coconut_match_set_name_c1 = _coconut_match_temp_37[0]  #330 (line in Coconut source)
                                            _coconut_match_set_name_c2 = _coconut_match_temp_37[1]  #330 (line in Coconut source)
                                            _coconut_match_set_name_xs = _coconut_match_temp_38  #330 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #330 (line in Coconut source)
                                                _coconut_match_check_3 = True  #330 (line in Coconut source)
                                        elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #330 (line in Coconut source)
                                            _coconut_match_check_3 = None  #330 (line in Coconut source)
                                            _coconut_match_left_out_0 = (_coconut_match_temp_36, Cubic, 'Cubic', 3, ())  #330 (line in Coconut source)
                if _coconut_match_check_3:  #330 (line in Coconut source)
                    c1 = _coconut_match_set_name_c1  #330 (line in Coconut source)
                    c2 = _coconut_match_set_name_c2  #330 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #330 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #330 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #330 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types))):  #330 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Line((*xs, Cubic(c1, c2, _))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #330 (line in Coconut source)

                    return Loop(tuple(xs), OpenCubic(c1, c2))  #330 (line in Coconut source)

            if not _coconut_match_check_3:  #331 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #331 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("trail" in _coconut_match_kwargs)):  #331 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("trail")  #331 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_39, Loop):  #331 (line in Coconut source)
                        _coconut_match_set_name_trail = _coconut_match_temp_39  #331 (line in Coconut source)
                        if not _coconut_match_kwargs:  #331 (line in Coconut source)
                            _coconut_match_check_3 = True  #331 (line in Coconut source)
                if _coconut_match_check_3:  #331 (line in Coconut source)
                    trail = _coconut_match_set_name_trail  #331 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #331 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #331 (line in Coconut source)

                    return trail  #331 (line in Coconut source)

            if not _coconut_match_check_3:  #332 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #332 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #332 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #332 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_40  #332 (line in Coconut source)
                    if not _coconut_match_kwargs:  #332 (line in Coconut source)
                        _coconut_match_check_3 = True  #332 (line in Coconut source)
                if _coconut_match_check_3:  #332 (line in Coconut source)
                    x = _coconut_match_set_name_x  #332 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #332 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #332 (line in Coconut source)

                    try:  #332 (line in Coconut source)
                        _coconut_tre_check_0 = glueTrail is _coconut_recursive_func_1  #332 (line in Coconut source)
                    except _coconut.NameError:  #332 (line in Coconut source)
                        _coconut_tre_check_0 = False  #332 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #332 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (toTrail(x),), {}  #332 (line in Coconut source)
                        continue  #332 (line in Coconut source)
                    else:  #332 (line in Coconut source)
                        return _coconut_tail_call_of(glueTrail)(toTrail(x))  #332 (line in Coconut source)




            if not _coconut_match_check_3:  #322 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def glueTrail', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_0)  #322 (line in Coconut source)
            return None  #322 (line in Coconut source)

    _coconut_recursive_func_1 = glueTrail  #322 (line in Coconut source)



glueLine = glueTrail  #335 (line in Coconut source)


if TYPE_CHECKING:  #338 (line in Coconut source)
    @_coconut_tco  #338 (line in Coconut source)
    def closeTrail(trail: T.Any) -> Trail:  #338 (line in Coconut source)
        """
    closeTrail :: Trail v n -> Trail v n
    -- a loop from a line, with a straight line from its end to its start
    """  #338 (line in Coconut source)

        if _coconut.isinstance(trail, Line):  #344 (line in Coconut source)
            xs = trail.segments  #344 (line in Coconut source)
            return Loop(xs, openLinear)  #344 (line in Coconut source)
        if _coconut.isinstance(trail, Loop):  #345 (line in Coconut source)
            _coconut_case_trail_1 = trail  #345 (line in Coconut source)
            return _coconut_case_trail_1  #345 (line in Coconut source)
        x = trail  #346 (line in Coconut source)
        return closeTrail(toTrail(x))  #346 (line in Coconut source)


else:  #338 (line in Coconut source)
    @_coconut_tco  #338 (line in Coconut source)
    @_coconut_match_params('0 trail', {"trail": 'T.Any', "return": 'Trail'})  #338 (line in Coconut source)
    def closeTrail(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #338 (line in Coconut source)
        """
    closeTrail :: Trail v n -> Trail v n
    -- a loop from a line, with a straight line from its end to its start
    """  #338 (line in Coconut source)
        while True:  #338 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #338 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #338 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #338 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #338 (line in Coconut source)
            if not _coconut_match_check_4:  #344 (line in Coconut source)
                if _coconut_match_args_len == 1:  #344 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[0]  #344 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_41, Line):  #344 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is Line and _coconut.len(_coconut_match_temp_41) == 1 else _coconut_match_data_fields(_coconut_match_temp_41, Line, 'Line', 1)  #344 (line in Coconut source)
                        if _coconut_match_temp_42 is not None:  #344 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_42[0]  #344 (line in Coconut source)
                            if not _coconut_match_kwargs:  #344 (line in Coconut source)
                                _coconut_match_check_4 = True  #344 (line in Coconut source)
                if _coconut_match_check_4:  #344 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #344 (line in Coconut source)

                    return Loop(xs, openLinear)  #344 (line in Coconut source)

            if not _coconut_match_check_4:  #345 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #345 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("trail" in _coconut_match_kwargs)):  #345 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("trail")  #345 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_43, Loop):  #345 (line in Coconut source)
                        _coconut_match_set_name_trail = _coconut_match_temp_43  #345 (line in Coconut source)
                        if not _coconut_match_kwargs:  #345 (line in Coconut source)
                            _coconut_match_check_4 = True  #345 (line in Coconut source)
                if _coconut_match_check_4:  #345 (line in Coconut source)
                    trail = _coconut_match_set_name_trail  #345 (line in Coconut source)

                    return trail  #345 (line in Coconut source)

            if not _coconut_match_check_4:  #346 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #346 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #346 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #346 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_44  #346 (line in Coconut source)
                    if not _coconut_match_kwargs:  #346 (line in Coconut source)
                        _coconut_match_check_4 = True  #346 (line in Coconut source)
                if _coconut_match_check_4:  #346 (line in Coconut source)
                    x = _coconut_match_set_name_x  #346 (line in Coconut source)

                    try:  #346 (line in Coconut source)
                        _coconut_tre_check_0 = closeTrail is _coconut_recursive_func_2  #346 (line in Coconut source)
                    except _coconut.NameError:  #346 (line in Coconut source)
                        _coconut_tre_check_0 = False  #346 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #346 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (toTrail(x),), {}  #346 (line in Coconut source)
                        continue  #346 (line in Coconut source)
                    else:  #346 (line in Coconut source)
                        return _coconut_tail_call_of(closeTrail)(toTrail(x))  #346 (line in Coconut source)




            if _coconut_match_check_4 is False:  #338 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def closeTrail', _coconut_match_args, _coconut_match_kwargs)  #338 (line in Coconut source)
            return None  #338 (line in Coconut source)

    _coconut_recursive_func_2 = closeTrail  #338 (line in Coconut source)



closeLine = closeTrail  #349 (line in Coconut source)


def cutTrail(trail: T.Any) -> Trail:  #352 (line in Coconut source)
    """
    cutTrail :: Trail v n -> Trail v n
    -- a line from a loop
    """  #356 (line in Coconut source)
    return Line(_segments(toTrail(trail)))  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cutTrail)  #352 (line in Coconut source)


cutLoop = cutTrail  #360 (line in Coconut source)


if TYPE_CHECKING:  #363 (line in Coconut source)
    def _segments(trail: Trail) -> _Segments:  #363 (line in Coconut source)
        """The segments of a trail, with the last one of a loop."""  #363 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #363 (line in Coconut source)
            if _coconut.isinstance(trail, Line) or _coconut.isinstance(trail, Loop):  #363 (line in Coconut source)
                pass  #363 (line in Coconut source)
            else:  #363 (line in Coconut source)
                _coconut.match_must_be_total(trail)  #363 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, OpenLinear, 'OpenLinear', 0)  # type: _coconut_matched_fields  #367 (line in Coconut source)
        if _coconut.isinstance(trail, Line):  #366 (line in Coconut source)
            _coconut_case_xs_4 = trail.segments  #366 (line in Coconut source)
            return _coconut_case_xs_4  #366 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(OpenLinear, _coconut.typing.cast(OpenLinear, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #367 (line in Coconut source)
        if _coconut.isinstance(trail, Loop) and _coconut.isinstance(trail.segments, _coconut.abc.Sequence) and not _coconut.isinstance(trail.segments, (_coconut.str, _coconut.bytes)) and _coconut.len(trail.segments) == 0 and _coconut.is_instance(trail.closing, _coconut_case_instance_0) and _coconut.bool():  #367 (line in Coconut source)
            return ()  #367 (line in Coconut source)
        if _coconut.isinstance(trail, Loop):  #368 (line in Coconut source)
            _coconut_case_xs_5 = trail.segments  #368 (line in Coconut source)
            closing = trail.closing  #368 (line in Coconut source)
            last = -_starts(_coconut_case_xs_5)[-1]  #369 (line in Coconut source)
            return (  #370 (line in Coconut source)
                *_coconut_case_xs_5,  #371 (line in Coconut source)
                Cubic(  #372 (line in Coconut source)
                    closing.c1, closing.c2, last  #373 (line in Coconut source)
                ) if (isinstance)(closing, OpenCubic) else Linear(last))  #374 (line in Coconut source)


        raise _coconut.NotImplementedError  #363 (line in Coconut source)
else:  #363 (line in Coconut source)
    @_coconut_match_params('1 trail', {"trail": 'Trail', "return": '_Segments'})  #363 (line in Coconut source)
    def _segments(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #363 (line in Coconut source)
        """The segments of a trail, with the last one of a loop."""  #363 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #363 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #363 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #363 (line in Coconut source)
        if not _coconut_match_check_5:  #366 (line in Coconut source)
            if _coconut_match_args_len == 1:  #366 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #366 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, Line):  #366 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_temp_45 if _coconut_type(_coconut_match_temp_45) is Line and _coconut.len(_coconut_match_temp_45) == 1 else _coconut_match_data_fields(_coconut_match_temp_45, Line, 'Line', 1)  #366 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #366 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_46[0]  #366 (line in Coconut source)
                        if not _coconut_match_kwargs:  #366 (line in Coconut source)
                            _coconut_match_check_5 = True  #366 (line in Coconut source)
            if _coconut_match_check_5:  #366 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #366 (line in Coconut source)

                return xs  #366 (line in Coconut source)

        if not _coconut_match_check_5:  #367 (line in Coconut source)
            if not TYPE_CHECKING:  #367 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], Loop)) if _coconut_match_args_len == 1 else False  #367 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #367 (line in Coconut source)
                if _coconut_match_args_len == 1:  #367 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[0]  #367 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_47, Loop)):  #367 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is Loop and _coconut.len(_coconut_match_temp_47) == 2 else _coconut_match_data_fields(_coconut_match_temp_47, Loop, 'Loop', 2)  #367 (line in Coconut source)
                        if _coconut_match_temp_48 is not None:  #367 (line in Coconut source)
                            _coconut_match_temp_49 = _coconut_match_temp_48[0]  #367 (line in Coconut source)
                            _coconut_match_temp_50 = _coconut_match_temp_48[1]  #367 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list) or _coconut.isinstance(_coconut_match_temp_49, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_49, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_49) == 0) and (_coconut.isinstance(_coconut_match_temp_50, OpenLinear if TYPE_CHECKING or _coconut_type(OpenLinear) is _coconut_type else _coconut_checkable(OpenLinear))):  #367 (line in Coconut source)
                                _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_50, OpenLinear, 'OpenLinear', 0)  # type: _coconut_matched_fields  #367 (line in Coconut source)
                                if _coconut_match_temp_51 is not None:  #367 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #367 (line in Coconut source)
                                        _coconut_match_check_5 = True  #367 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_51 is None:  #367 (line in Coconut source)
                                    _coconut_match_check_5 = None  #367 (line in Coconut source)
                                    _coconut_match_left_out_1 = (_coconut_match_temp_50, OpenLinear, 'OpenLinear', 0, ())  #367 (line in Coconut source)
                if _coconut_match_check_5:  #367 (line in Coconut source)
                    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_49, _coconut.str_like_types)):  #367 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Loop((), OpenLinear()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #367 (line in Coconut source)

                    return ()  #367 (line in Coconut source)

        if not _coconut_match_check_5:  #368 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #368 (line in Coconut source)
                if _coconut_match_args_len == 1:  #368 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[0]  #368 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_52, Loop)):  #368 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_temp_52 if _coconut_type(_coconut_match_temp_52) is Loop and _coconut.len(_coconut_match_temp_52) == 2 else _coconut_match_data_fields(_coconut_match_temp_52, Loop, 'Loop', 2)  #368 (line in Coconut source)
                        if _coconut_match_temp_53 is not None:  #368 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_53[0]  #368 (line in Coconut source)
                            _coconut_match_set_name_closing = _coconut_match_temp_53[1]  #368 (line in Coconut source)
                            if not _coconut_match_kwargs:  #368 (line in Coconut source)
                                _coconut_match_check_5 = True  #368 (line in Coconut source)
                if _coconut_match_check_5:  #368 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #368 (line in Coconut source)
                    closing = _coconut_match_set_name_closing  #368 (line in Coconut source)

                    last = -_starts(xs)[-1]  #369 (line in Coconut source)
                    return (*xs,  #371 (line in Coconut source)
                        Cubic(  #372 (line in Coconut source)
                            closing.c1, closing.c2, last  #373 (line in Coconut source)
                        ) if (isinstance)(closing, OpenCubic) else Linear(last))  #374 (line in Coconut source)



        if not _coconut_match_check_5:  #363 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _segments', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_1)  #363 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #378 (line in Coconut source)

@_coconut_tco  #381 (line in Coconut source)
def withTrail(line: _coconut.typing.Callable[[Trail], _coconut_typevar_A_0], loop: _coconut.typing.Callable[[Trail], _coconut_typevar_A_0], trail: T.Any) -> _coconut_typevar_A_0:  #378 (line in Coconut source)
    """
    withTrail :: (Trail' Line v n -> r) -> (Trail' Loop v n -> r) -> Trail v n -> r
    """  #381 (line in Coconut source)
    t = toTrail(trail)  #382 (line in Coconut source)
    if (_coconut.isinstance)(t, Loop):  #383 (line in Coconut source)
        return _coconut_tail_call_of(loop)(t)  #383 (line in Coconut source)
    return _coconut_tail_call_of(line)(t)  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTrail)  #378 (line in Coconut source)


onTrail = withTrail  #386 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #389 (line in Coconut source)

@_coconut_tco  #393 (line in Coconut source)
def withLine(func: _coconut.typing.Callable[[Trail], _coconut_typevar_A_1], trail: T.Any) -> _coconut_typevar_A_1:  #389 (line in Coconut source)
    """
    withLine :: (Trail' Line v n -> r) -> Trail v n -> r
    -- with a loop cut
    """  #393 (line in Coconut source)
    return _coconut_tail_call_of(func)(cutTrail(trail))  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withLine)  #389 (line in Coconut source)


@_coconut_tco  #397 (line in Coconut source)
def onLine(func: _coconut.typing.Callable[[Trail], Trail], trail: T.Any) -> Trail:  #397 (line in Coconut source)
    """
    onLine :: (Trail' Line v n -> Trail' Line v n) -> Trail v n -> Trail v n
    -- with a loop cut, and glued again afterwards
    """  #401 (line in Coconut source)
    return _coconut_tail_call_of(withTrail)(func, lambda loop: glueTrail(func(cutTrail(loop))), trail)  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onLine)  #397 (line in Coconut source)


@_coconut_tco  #405 (line in Coconut source)
def onLineSegments(func: _coconut.typing.Callable[[_coconut.typing.Sequence[Segment]], _coconut.typing.Iterable[Segment]], trail: T.Any) -> Trail:  #405 (line in Coconut source)
    """
    onLineSegments :: ([Segment Closed v n] -> [Segment Closed v n]) -> Trail' Line v n -> Trail' Line v n
    """  #408 (line in Coconut source)
    return _coconut_tail_call_of(onLine)(lambda line: trailFromSegments(func(trailSegments(line))), trail)  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onLineSegments)  #405 (line in Coconut source)


if TYPE_CHECKING:  #412 (line in Coconut source)
    @_coconut_tco  #412 (line in Coconut source)
    def reverseTrail(trail: T.Any) -> Trail:  #412 (line in Coconut source)
        """
    reverseTrail :: Trail v n -> Trail v n
    """  #412 (line in Coconut source)

        if _coconut.isinstance(trail, Line):  #417 (line in Coconut source)
            xs = trail.segments  #417 (line in Coconut source)
            return Line(_reversed(xs))  #417 (line in Coconut source)
        if _coconut.isinstance(trail, Loop):  #418 (line in Coconut source)
            _coconut_case_trail_2 = trail  #418 (line in Coconut source)
            return glueTrail(reverseTrail(cutTrail(_coconut_case_trail_2)))  #418 (line in Coconut source)
        x = trail  #419 (line in Coconut source)
        return reverseTrail(toTrail(x))  #419 (line in Coconut source)


else:  #412 (line in Coconut source)
    @_coconut_tco  #412 (line in Coconut source)
    @_coconut_match_params('0 trail', {"trail": 'T.Any', "return": 'Trail'})  #412 (line in Coconut source)
    def reverseTrail(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #412 (line in Coconut source)
        """
    reverseTrail :: Trail v n -> Trail v n
    """  #412 (line in Coconut source)
        while True:  #412 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #412 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #412 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #412 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #412 (line in Coconut source)
            if not _coconut_match_check_6:  #417 (line in Coconut source)
                if _coconut_match_args_len == 1:  #417 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[0]  #417 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_54, Line):  #417 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_match_temp_54 if _coconut_type(_coconut_match_temp_54) is Line and _coconut.len(_coconut_match_temp_54) == 1 else _coconut_match_data_fields(_coconut_match_temp_54, Line, 'Line', 1)  #417 (line in Coconut source)
                        if _coconut_match_temp_55 is not None:  #417 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_55[0]  #417 (line in Coconut source)
                            if not _coconut_match_kwargs:  #417 (line in Coconut source)
                                _coconut_match_check_6 = True  #417 (line in Coconut source)
                if _coconut_match_check_6:  #417 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #417 (line in Coconut source)

                    return Line(_reversed(xs))  #417 (line in Coconut source)

            if not _coconut_match_check_6:  #418 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #418 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("trail" in _coconut_match_kwargs)):  #418 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("trail")  #418 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_56, Loop):  #418 (line in Coconut source)
                        _coconut_match_set_name_trail = _coconut_match_temp_56  #418 (line in Coconut source)
                        if not _coconut_match_kwargs:  #418 (line in Coconut source)
                            _coconut_match_check_6 = True  #418 (line in Coconut source)
                if _coconut_match_check_6:  #418 (line in Coconut source)
                    trail = _coconut_match_set_name_trail  #418 (line in Coconut source)

                    return _coconut_tail_call_of(glueTrail)(reverseTrail(cutTrail(trail)))  #418 (line in Coconut source)

            if not _coconut_match_check_6:  #419 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #419 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #419 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #419 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_57  #419 (line in Coconut source)
                    if not _coconut_match_kwargs:  #419 (line in Coconut source)
                        _coconut_match_check_6 = True  #419 (line in Coconut source)
                if _coconut_match_check_6:  #419 (line in Coconut source)
                    x = _coconut_match_set_name_x  #419 (line in Coconut source)

                    try:  #419 (line in Coconut source)
                        _coconut_tre_check_0 = reverseTrail is _coconut_recursive_func_3  #419 (line in Coconut source)
                    except _coconut.NameError:  #419 (line in Coconut source)
                        _coconut_tre_check_0 = False  #419 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #419 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (toTrail(x),), {}  #419 (line in Coconut source)
                        continue  #419 (line in Coconut source)
                    else:  #419 (line in Coconut source)
                        return _coconut_tail_call_of(reverseTrail)(toTrail(x))  #419 (line in Coconut source)




            if _coconut_match_check_6 is False:  #412 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def reverseTrail', _coconut_match_args, _coconut_match_kwargs)  #412 (line in Coconut source)
            return None  #412 (line in Coconut source)

    _coconut_recursive_func_3 = reverseTrail  #412 (line in Coconut source)



reverseLine = reverseTrail  #422 (line in Coconut source)
reverseLoop = reverseTrail  #423 (line in Coconut source)


@_coconut_tco  #426 (line in Coconut source)
def reverseLocTrail(trail: T.Any) -> Located[Trail]:  #426 (line in Coconut source)
    """
    reverseLocTrail :: Located (Trail v n) -> Located (Trail v n)
    """  #429 (line in Coconut source)
    return _coconut_tail_call_of(toLocTrail(trail).__reverseDomain__)()  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverseLocTrail)  #426 (line in Coconut source)


reverseLocLine = reverseLocTrail  #433 (line in Coconut source)
reverseLocLoop = reverseLocTrail  #434 (line in Coconut source)


# looking at them:


def isLoop(trail: T.Any) -> bool:  #440 (line in Coconut source)
    """
    isLoop :: Trail v n -> Bool
    """  #443 (line in Coconut source)
    return (_coconut.isinstance)(toTrail(trail), Loop)  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isLoop)  #440 (line in Coconut source)


def isLine(trail: T.Any) -> bool:  #447 (line in Coconut source)
    """
    isLine :: Trail v n -> Bool
    """  #450 (line in Coconut source)
    return not isLoop(trail)  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isLine)  #447 (line in Coconut source)


def isTrailEmpty(trail: T.Any) -> bool:  #454 (line in Coconut source)
    """
    isTrailEmpty :: Trail v n -> Bool
    """  #457 (line in Coconut source)
    return toTrail(trail) == emptyTrail  #458 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isTrailEmpty)  #454 (line in Coconut source)


isLineEmpty = isTrailEmpty  #461 (line in Coconut source)


def trailSegments(trail: T.Any) -> T.List[Segment]:  #464 (line in Coconut source)
    """
    trailSegments :: Trail v n -> [Segment Closed v n]
    """  #467 (line in Coconut source)
    return list(_segments(toTrail(trail)))  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trailSegments)  #464 (line in Coconut source)


lineSegments = trailSegments  #471 (line in Coconut source)


if TYPE_CHECKING:  #474 (line in Coconut source)
    @_coconut_tco  #474 (line in Coconut source)
    def loopSegments(trail: T.Any) -> (_coconut.typing.Tuple[T.List[Segment], OpenSegment]):  #474 (line in Coconut source)
        """
    loopSegments :: Trail' Loop v n -> ([Segment Closed v n], Segment Open v n)
    -- with the last one, whose end isn't known, on its own
    """  #474 (line in Coconut source)

        if _coconut.isinstance(trail, Loop):  #480 (line in Coconut source)
            xs = trail.segments  #480 (line in Coconut source)
            closing = trail.closing  #480 (line in Coconut source)
            return (list(xs), closing)  #480 (line in Coconut source)
        x = trail  #481 (line in Coconut source)
        return loopSegments(glueTrail(x))  #481 (line in Coconut source)


else:  #474 (line in Coconut source)
    @_coconut_tco  #474 (line in Coconut source)
    @_coconut_match_params('1 trail', {"trail": 'T.Any', "return": '(_coconut.typing.Tuple[T.List[Segment], OpenSegment])'})  #474 (line in Coconut source)
    def loopSegments(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #474 (line in Coconut source)
        """
    loopSegments :: Trail' Loop v n -> ([Segment Closed v n], Segment Open v n)
    -- with the last one, whose end isn't known, on its own
    """  #474 (line in Coconut source)
        while True:  #474 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #474 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #474 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #474 (line in Coconut source)
            if not _coconut_match_check_7:  #480 (line in Coconut source)
                if _coconut_match_args_len == 1:  #480 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[0]  #480 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_58, Loop):  #480 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_match_temp_58 if _coconut_type(_coconut_match_temp_58) is Loop and _coconut.len(_coconut_match_temp_58) == 2 else _coconut_match_data_fields(_coconut_match_temp_58, Loop, 'Loop', 2)  #480 (line in Coconut source)
                        if _coconut_match_temp_59 is not None:  #480 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_59[0]  #480 (line in Coconut source)
                            _coconut_match_set_name_closing = _coconut_match_temp_59[1]  #480 (line in Coconut source)
                            if not _coconut_match_kwargs:  #480 (line in Coconut source)
                                _coconut_match_check_7 = True  #480 (line in Coconut source)
                if _coconut_match_check_7:  #480 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #480 (line in Coconut source)
                    closing = _coconut_match_set_name_closing  #480 (line in Coconut source)

                    return (list(xs), closing)  #480 (line in Coconut source)

            if not _coconut_match_check_7:  #481 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #481 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #481 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_60  #481 (line in Coconut source)
                    if not _coconut_match_kwargs:  #481 (line in Coconut source)
                        _coconut_match_check_7 = True  #481 (line in Coconut source)
                if _coconut_match_check_7:  #481 (line in Coconut source)
                    x = _coconut_match_set_name_x  #481 (line in Coconut source)

                    try:  #481 (line in Coconut source)
                        _coconut_tre_check_0 = loopSegments is _coconut_recursive_func_4  #481 (line in Coconut source)
                    except _coconut.NameError:  #481 (line in Coconut source)
                        _coconut_tre_check_0 = False  #481 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #481 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (glueTrail(x),), {}  #481 (line in Coconut source)
                        continue  #481 (line in Coconut source)
                    else:  #481 (line in Coconut source)
                        return _coconut_tail_call_of(loopSegments)(glueTrail(x))  #481 (line in Coconut source)




            if _coconut_match_check_7 is False:  #474 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def loopSegments', _coconut_match_args, _coconut_match_kwargs)  #474 (line in Coconut source)
            return None  #474 (line in Coconut source)

    _coconut_recursive_func_4 = loopSegments  #474 (line in Coconut source)



def trailOffsets(trail: T.Any) -> T.List[Vector]:  #484 (line in Coconut source)
    """
    trailOffsets :: Trail v n -> [v n]
    -- that of each segment
    """  #488 (line in Coconut source)
    return [x.offset for x in trailSegments(trail)]  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trailOffsets)  #484 (line in Coconut source)


lineOffsets = trailOffsets  #492 (line in Coconut source)
loopOffsets = trailOffsets  #493 (line in Coconut source)


@_coconut_tco  #496 (line in Coconut source)
def trailOffset(trail: T.Any) -> Vector:  #496 (line in Coconut source)
    """
    trailOffset :: Trail v n -> v n
    -- from its start to its end
    """  #500 (line in Coconut source)
    return _coconut_tail_call_of(withTrail)(lambda line: _starts(_segments(line))[-1], lambda _: V2(0, 0), trail)  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trailOffset)  #496 (line in Coconut source)


lineOffset = trailOffset  #504 (line in Coconut source)


def trailPoints(trail: T.Any) -> T.List[Point]:  #507 (line in Coconut source)
    """
    trailPoints :: Located (Trail v n) -> [Point v n]
    -- where its segments meet, and the ends of a line
    """  #511 (line in Coconut source)
    _coconut_where_start_0, _coconut_where_t_0 = toLocTrail(trail)  #513 (line in Coconut source)


    return [P(_plus(_coconut_where_start_0.unP, v)) for v in _starts(toTrail(_coconut_where_t_0).segments)]  #512 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(trailPoints)  #507 (line in Coconut source)


linePoints = trailPoints  #516 (line in Coconut source)
loopPoints = trailPoints  #517 (line in Coconut source)


@_coconut_tco  #520 (line in Coconut source)
def trailVertices_(tolerance: float, trail: T.Any) -> T.List[Point]:  #520 (line in Coconut source)
    """
    trailVertices' :: n -> Located (Trail v n) -> [Point v n]
    -- where a trail turns by enough that the difference between vectors with
    --  a length of 1, along both of its sides, is larger than tolerance
    """  #525 (line in Coconut source)
    start, t = toLocTrail(trail)  #526 (line in Coconut source)
    segments = _segments(t)  #527 (line in Coconut source)
    if not segments:  #528 (line in Coconut source)
        return _coconut_tail_call_of(trailPoints)(at(t, start))  #529 (line in Coconut source)
    points = [P(_plus(start.unP, v)) for v in _starts(segments)]  #530 (line in Coconut source)
    ends = [  #531 (line in Coconut source)
        (_unit(x.__tangentAtStart__()), _unit(x.__tangentAtEnd__())) for x in segments]  #532 (line in Coconut source)
    turns = [  #534 (line in Coconut source)
        _distance(into, out) > tolerance for (_, into), (out, _) in windowsof(2, ends)]  #535 (line in Coconut source)
    if (_coconut.isinstance)(t, Loop):  #537 (line in Coconut source)
        around = [_distance(ends[-1][1], ends[0][0]) > tolerance, *turns]  #538 (line in Coconut source)
        return [p for p, turned in zip(points, around) if turned]  #539 (line in Coconut source)
    return [  #540 (line in Coconut source)
        points[0], *(p for p, turned in zip(points[1:], turns) if turned), points[-1]]  #541 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trailVertices_)  #520 (line in Coconut source)


@_coconut_tco  #545 (line in Coconut source)
def _unit(v: Vector) -> Vector:  #545 (line in Coconut source)
    length = _math.hypot(v.x, v.y)  #546 (line in Coconut source)
    if length:  #547 (line in Coconut source)
        return _coconut_tail_call_of(V2)(v.x / length, v.y / length)  #547 (line in Coconut source)
    return v  #547 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unit)  #545 (line in Coconut source)


@_coconut_tco  #550 (line in Coconut source)
def _distance(u: Vector, v: Vector) -> float:  #550 (line in Coconut source)
    return _coconut_tail_call_of(_math.hypot)(u.x - v.x, u.y - v.y)  #550 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_distance)  #550 (line in Coconut source)


@_coconut_tco  #553 (line in Coconut source)
def trailVertices(trail: T.Any) -> T.List[Point]:  #553 (line in Coconut source)
    """
    trailVertices :: Located (Trail v n) -> [Point v n]
    -- its corners, and the ends of a line
    """  #557 (line in Coconut source)
    return _coconut_tail_call_of(trailVertices_)(1e-14, trail)  #558 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trailVertices)  #553 (line in Coconut source)


lineVertices_ = trailVertices_  #561 (line in Coconut source)
loopVertices_ = trailVertices_  #562 (line in Coconut source)
lineVertices = trailVertices  #563 (line in Coconut source)
loopVertices = trailVertices  #564 (line in Coconut source)


if TYPE_CHECKING:  #567 (line in Coconut source)
    @_coconut_tco  #567 (line in Coconut source)
    def toPoints(points: T.Any) -> _coconut.typing.Iterable[Point]:  #567 (line in Coconut source)
        """
    -- (an addition of the prelude) points as they are, or the vertices of
    --  anything that's a trail: a list of points is TrailLike in Haskell,
    --  which is why its regPoly(5, 1) can be either
    """  #567 (line in Coconut source)

        _coconut_case_item_4 = points  #574 (line in Coconut source)
        if _coconut.bool():  #574 (line in Coconut source)
            x = _coconut_sentinel  #574 (line in Coconut source)
            return trailVertices(x)  #574 (line in Coconut source)
        _coconut_case_points_0 = _coconut_sentinel  #575 (line in Coconut source)
        return _coconut_case_points_0  #575 (line in Coconut source)


else:  #567 (line in Coconut source)
    @_coconut_tco  #567 (line in Coconut source)
    @_coconut_match_params('0 points', {"points": 'T.Any', "return": '_coconut.typing.Iterable[Point]'})  #567 (line in Coconut source)
    def toPoints(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #567 (line in Coconut source)
        """
    -- (an addition of the prelude) points as they are, or the vertices of
    --  anything that's a trail: a list of points is TrailLike in Haskell,
    --  which is why its regPoly(5, 1) can be either
    """  #567 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #567 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #567 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #567 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #567 (line in Coconut source)
        if not _coconut_match_check_8:  #574 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #574 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #574 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #574 (line in Coconut source)
                if (defines)(_coconut_match_temp_61, "__toLocTrail__"):  #574 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_61  #574 (line in Coconut source)
                    if not _coconut_match_kwargs:  #574 (line in Coconut source)
                        _coconut_match_check_8 = True  #574 (line in Coconut source)
            if _coconut_match_check_8:  #574 (line in Coconut source)
                x = _coconut_match_set_name_x  #574 (line in Coconut source)

                return _coconut_tail_call_of(trailVertices)(x)  #574 (line in Coconut source)

        if not _coconut_match_check_8:  #575 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #575 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("points" in _coconut_match_kwargs)):  #575 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("points")  #575 (line in Coconut source)
                _coconut_match_set_name_points = _coconut_match_temp_62  #575 (line in Coconut source)
                if not _coconut_match_kwargs:  #575 (line in Coconut source)
                    _coconut_match_check_8 = True  #575 (line in Coconut source)
            if _coconut_match_check_8:  #575 (line in Coconut source)
                points = _coconut_match_set_name_points  #575 (line in Coconut source)

                return points  #575 (line in Coconut source)



        if _coconut_match_check_8 is False:  #567 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toPoints', _coconut_match_args, _coconut_match_kwargs)  #567 (line in Coconut source)




def trailLocSegments(trail: T.Any) -> T.List[Located[Segment]]:  #578 (line in Coconut source)
    """
    trailLocSegments :: Located (Trail v n) -> [Located (Segment Closed v n)]
    """  #581 (line in Coconut source)
    start, t = toLocTrail(trail)  #582 (line in Coconut source)
    segments = _segments(t)  #583 (line in Coconut source)
    return [at(x, P(_plus(start.unP, v))) for v, x in zip(_starts(segments), segments)]  #584 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trailLocSegments)  #578 (line in Coconut source)


def fixTrail(trail: T.Any) -> T.List[FixedSegment]:  #587 (line in Coconut source)
    """
    fixTrail :: Located (Trail v n) -> [FixedSegment v n]
    """  #590 (line in Coconut source)
    return (list)(map(mkFixedSeg, trailLocSegments(trail)))  #591 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fixTrail)  #587 (line in Coconut source)


@_coconut_tco  #594 (line in Coconut source)
def unfixTrail(segments: _coconut.typing.Sequence[FixedSegment]) -> Located[Trail]:  #594 (line in Coconut source)
    """
    unfixTrail :: [FixedSegment v n] -> Located (Trail v n)
    -- which only looks at where the first one starts
    """  #598 (line in Coconut source)
    located = (list)(map(fromFixedSeg, segments))  #599 (line in Coconut source)
    return _coconut_tail_call_of(at)(  #600 (line in Coconut source)
        trailFromSegments((x.unLoc for x in located)),  #601 (line in Coconut source)
        located[0].loc if located else origin)  #602 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfixTrail)  #594 (line in Coconut source)


__all__ = [  #606 (line in Coconut source)
    "Trail",  #607 (line in Coconut source)
    "Line",  #608 (line in Coconut source)
    "Loop",  #609 (line in Coconut source)
    "emptyLine",  #610 (line in Coconut source)
    "emptyTrail",  #611 (line in Coconut source)
    "trailFromSegments",  #612 (line in Coconut source)
    "lineFromSegments",  #613 (line in Coconut source)
    "loopFromSegments",  #614 (line in Coconut source)
    "trailFromOffsets",  #615 (line in Coconut source)
    "lineFromOffsets",  #616 (line in Coconut source)
    "trailFromVertices",  #617 (line in Coconut source)
    "lineFromVertices",  #618 (line in Coconut source)
    "toLocTrail",  #619 (line in Coconut source)
    "toTrail",  #620 (line in Coconut source)
    "glueTrail",  #621 (line in Coconut source)
    "glueLine",  #622 (line in Coconut source)
    "closeTrail",  #623 (line in Coconut source)
    "closeLine",  #624 (line in Coconut source)
    "cutTrail",  #625 (line in Coconut source)
    "cutLoop",  #626 (line in Coconut source)
    "withTrail",  #627 (line in Coconut source)
    "onTrail",  #628 (line in Coconut source)
    "withLine",  #629 (line in Coconut source)
    "onLine",  #630 (line in Coconut source)
    "onLineSegments",  #631 (line in Coconut source)
    "reverseTrail",  #632 (line in Coconut source)
    "reverseLine",  #633 (line in Coconut source)
    "reverseLoop",  #634 (line in Coconut source)
    "reverseLocTrail",  #635 (line in Coconut source)
    "reverseLocLine",  #636 (line in Coconut source)
    "reverseLocLoop",  #637 (line in Coconut source)
    "isLoop",  #638 (line in Coconut source)
    "isLine",  #639 (line in Coconut source)
    "isTrailEmpty",  #640 (line in Coconut source)
    "isLineEmpty",  #641 (line in Coconut source)
    "trailSegments",  #642 (line in Coconut source)
    "lineSegments",  #643 (line in Coconut source)
    "loopSegments",  #644 (line in Coconut source)
    "trailOffsets",  #645 (line in Coconut source)
    "lineOffsets",  #646 (line in Coconut source)
    "loopOffsets",  #647 (line in Coconut source)
    "trailOffset",  #648 (line in Coconut source)
    "lineOffset",  #649 (line in Coconut source)
    "trailPoints",  #650 (line in Coconut source)
    "linePoints",  #651 (line in Coconut source)
    "loopPoints",  #652 (line in Coconut source)
    "trailVertices_",  #653 (line in Coconut source)
    "lineVertices_",  #654 (line in Coconut source)
    "loopVertices_",  #655 (line in Coconut source)
    "trailVertices",  #656 (line in Coconut source)
    "toPoints",  #657 (line in Coconut source)
    "lineVertices",  #658 (line in Coconut source)
    "loopVertices",  #659 (line in Coconut source)
    "trailLocSegments",  #660 (line in Coconut source)
    "fixTrail",  #661 (line in Coconut source)
    "unfixTrail"]  #662 (line in Coconut source)
