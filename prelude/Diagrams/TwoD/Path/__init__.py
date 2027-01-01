#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x135357c2

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Diagrams/TwoD/Path/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Path (the diagrams-lib package): drawing paths, which is what
makes diagrams of them, and what's inside of them.

    stroke(toPath(circle(2)) <> toPath(circle(1)) |> reversePath) |> fc$(blue)

A diagram of a path is only made explicitly when a path has been changed
itself, or for a ring like that one: circle(1) and the rest are already
diagrams.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.Control.Lens.Iso import iso  #14 (line in Coconut source)
from prelude.Control.Lens.Iso import mapping  #14 (line in Coconut source)
from prelude.Control.Lens.Iso import non  #14 (line in Coconut source)
from prelude.Data.Monoid import Any  #15 (line in Coconut source)
from prelude.Diagrams.Core.Envelope import getEnvelope  #16 (line in Coconut source)
from prelude.Diagrams.Core.Envelope import mkEnvelope  #16 (line in Coconut source)
from prelude.Diagrams.Core.Query import Query  #17 (line in Coconut source)
from prelude.Diagrams.Core.Style import applyAttr  #18 (line in Coconut source)
from prelude.Diagrams.Core.Style import applyTAttr  #18 (line in Coconut source)
from prelude.Diagrams.Core.Style import atAttr  #18 (line in Coconut source)
from prelude.Diagrams.Core.Style import atTAttr  #18 (line in Coconut source)
from prelude.Diagrams.Core.Trace import getTrace  #19 (line in Coconut source)
from prelude.Diagrams.Core.Trace import mkTrace  #19 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Transformation  #20 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Vector  #20 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #21 (line in Coconut source)
from prelude.Diagrams.Core.Types import fromNames  #21 (line in Coconut source)
from prelude.Diagrams.Core.Types import mkQD  #21 (line in Coconut source)
from prelude.Diagrams.Core.Types import query  #21 (line in Coconut source)
from prelude.Diagrams.Core.Types import setEnvelope  #21 (line in Coconut source)
from prelude.Diagrams.Core.Types import setTrace  #21 (line in Coconut source)
from prelude.Diagrams.Core.Types import subPoint  #21 (line in Coconut source)
from prelude.Diagrams.Located import Located  #30 (line in Coconut source)
from prelude.Diagrams.Path import Path  #31 (line in Coconut source)
from prelude.Diagrams.Path import fixPath  #31 (line in Coconut source)
from prelude.Diagrams.Path import partitionPath  #31 (line in Coconut source)
from prelude.Diagrams.Path import pathTrails  #31 (line in Coconut source)
from prelude.Diagrams.Path import pathVertices  #31 (line in Coconut source)
from prelude.Diagrams.Path import toPath  #31 (line in Coconut source)
from prelude.Diagrams.Segment import FCubic  #39 (line in Coconut source)
from prelude.Diagrams.Segment import FixedSegment  #39 (line in Coconut source)
from prelude.Diagrams.Segment import FLinear  #39 (line in Coconut source)
from prelude.Diagrams.Solve.Polynomial import cubForm  #40 (line in Coconut source)
from prelude.Diagrams.Trail import Trail  #41 (line in Coconut source)
from prelude.Diagrams.Trail import fixTrail  #41 (line in Coconut source)
from prelude.Diagrams.Trail import isLoop  #41 (line in Coconut source)
from prelude.Diagrams.TwoD.Segment import intersectPointsS_  #42 (line in Coconut source)
from prelude.Linear.Affine import P  #43 (line in Coconut source)
from prelude.Linear.Affine import Point  #43 (line in Coconut source)
from prelude.Linear.V2 import V2  #44 (line in Coconut source)


class _coconut_union_FillRule(_coconut.union_base):  #47 (line in Coconut source)
    """
    data FillRule
    -- what's inside of a path: where its loops go around more times one way
    --  than the other, or where they go around an odd number of times
    """  #52 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    if TYPE_CHECKING:  #47 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Winding], _coconut.typing.Type[EvenOdd]], ...]]'  #47 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FillRule]]'  #47 (line in Coconut source)
    else:  #47 (line in Coconut source)
        _coconut_union_variants = ('Winding', 'EvenOdd')  #47 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FillRule = _coconut.class_named(_coconut_py_str('FillRule'))(_coconut_union_FillRule)  #47 (line in Coconut source)
class Winding(_coconut_union_FillRule, _coconut.collections.namedtuple("Winding", ()), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ()  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)

class EvenOdd(_coconut_union_FillRule, _coconut.collections.namedtuple("EvenOdd", ()), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ()  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)



if TYPE_CHECKING:  #47 (line in Coconut source)
    FillRule: _coconut.typing.TypeAlias = Winding | EvenOdd  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    _coconut_union_FillRule.__union_variants__ = (Winding, EvenOdd)  #47 (line in Coconut source)
    _coconut_union_FillRule.__union__ = _coconut_union_FillRule  #47 (line in Coconut source)
    FillRule = _coconut_union_FillRule  #47 (line in Coconut source)

class _Rule(_coconut.NamedTuple("_Rule", [("rule", 'FillRule')])):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('rule',)  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        rule: FillRule  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rule,) = _coconut.data_field_getters(1)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)

    def __mappend__(self, other: _Rule) -> _Rule:  #58 (line in Coconut source)
        return other  #58 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rule',))  #58 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #61 (line in Coconut source)

@_coconut_tco  #64 (line in Coconut source)
def fillRule(rule: FillRule, x: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #61 (line in Coconut source)
    """
    fillRule :: HasStyle a => FillRule -> a -> a
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(applyAttr)(_Rule(rule), x)  #65 (line in Coconut source)


#: _fillRule :: Lens' (Style V2 n) FillRule
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillRule)  #61 (line in Coconut source)


_fillRule = _coconut_forward_compose(non(Winding()), mapping(iso(((lambda _coconut_obj: _coconut_obj.rule) if TYPE_CHECKING else _coconut.operator.attrgetter("rule")), _Rule)), atAttr(_Rule))  #69 (line in Coconut source)


# how many times loops go around a point:


if TYPE_CHECKING:  #75 (line in Coconut source)
    _Crosses = _coconut.TypeAliasType("_Crosses", '_coconut.typing.Callable[[float, float], int]')  # type: _coconut.typing.TypeAlias  #75 (line in Coconut source)
else:  #75 (line in Coconut source)
    _Crosses = _coconut_type_alias('_Crosses', '_coconut.typing.Callable[[float, float], int]', _coconut.globals())  #75 (line in Coconut source)



if TYPE_CHECKING:  #78 (line in Coconut source)
    def _crosses(segment: FixedSegment) -> _Crosses:  #78 (line in Coconut source)
        """How often a segment crosses the line to the right of a point upwards, less how often it does downwards."""  #78 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #78 (line in Coconut source)
            if _coconut.isinstance(segment, _coconut.unhandled_data_type(FLinear, 2)[0] or FLinear) and _coconut.isinstance(segment, _coconut.unhandled_data_type(FCubic, 4)[0] or FCubic):  #78 (line in Coconut source)
                pass  #78 (line in Coconut source)
            elif _coconut.isinstance(segment, _coconut.unhandled_data_type(FLinear, 2)[0] or FLinear):  #78 (line in Coconut source)
                _coconut.match_unhandled(segment)  #78 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(FLinear)(segment))[0]  #78 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(FLinear)(segment))[1]  #78 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(P, 1)[0] or P):  #78 (line in Coconut source)
                    _coconut_exhaustiveness_field_2 = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_exhaustiveness_field_0))[0]  #78 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.unhandled_data_type(V2, 2)[0] or V2):  #78 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(P, 1)[0] or P):  #78 (line in Coconut source)
                            _coconut_exhaustiveness_field_3 = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_exhaustiveness_field_1))[0]  #78 (line in Coconut source)
                            if _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(V2, 2)[0] or V2):  #78 (line in Coconut source)
                                pass  #78 (line in Coconut source)
                            else:  #78 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_exhaustiveness_field_3)  #78 (line in Coconut source)
                        else:  #78 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #78 (line in Coconut source)
                    else:  #78 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_2)  #78 (line in Coconut source)
                else:  #78 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #78 (line in Coconut source)
            elif _coconut.isinstance(segment, _coconut.unhandled_data_type(FCubic, 4)[0] or FCubic):  #78 (line in Coconut source)
                _coconut.match_unhandled(segment)  #78 (line in Coconut source)
                _coconut_exhaustiveness_field_4 = _coconut.data_fields_tuple(_coconut.fields_of(FCubic)(segment))[0]  #78 (line in Coconut source)
                _coconut_exhaustiveness_field_5 = _coconut.data_fields_tuple(_coconut.fields_of(FCubic)(segment))[1]  #78 (line in Coconut source)
                _coconut_exhaustiveness_field_6 = _coconut.data_fields_tuple(_coconut.fields_of(FCubic)(segment))[2]  #78 (line in Coconut source)
                _coconut_exhaustiveness_field_7 = _coconut.data_fields_tuple(_coconut.fields_of(FCubic)(segment))[3]  #78 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_4, _coconut.unhandled_data_type(P, 1)[0] or P):  #78 (line in Coconut source)
                    _coconut_exhaustiveness_field_8 = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_exhaustiveness_field_4))[0]  #78 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_8, _coconut.unhandled_data_type(V2, 2)[0] or V2):  #78 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_5, _coconut.unhandled_data_type(P, 1)[0] or P):  #78 (line in Coconut source)
                            _coconut_exhaustiveness_field_9 = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_exhaustiveness_field_5))[0]  #78 (line in Coconut source)
                            if _coconut.isinstance(_coconut_exhaustiveness_field_9, _coconut.unhandled_data_type(V2, 2)[0] or V2):  #78 (line in Coconut source)
                                if _coconut.isinstance(_coconut_exhaustiveness_field_6, _coconut.unhandled_data_type(P, 1)[0] or P):  #78 (line in Coconut source)
                                    _coconut_exhaustiveness_field_10 = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_exhaustiveness_field_6))[0]  #78 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_exhaustiveness_field_10, _coconut.unhandled_data_type(V2, 2)[0] or V2):  #78 (line in Coconut source)
                                        if _coconut.isinstance(_coconut_exhaustiveness_field_7, _coconut.unhandled_data_type(P, 1)[0] or P):  #78 (line in Coconut source)
                                            _coconut_exhaustiveness_field_11 = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_exhaustiveness_field_7))[0]  #78 (line in Coconut source)
                                            if _coconut.isinstance(_coconut_exhaustiveness_field_11, _coconut.unhandled_data_type(V2, 2)[0] or V2):  #78 (line in Coconut source)
                                                pass  #78 (line in Coconut source)
                                            else:  #78 (line in Coconut source)
                                                _coconut.match_must_be_total(_coconut_exhaustiveness_field_11)  #78 (line in Coconut source)
                                        else:  #78 (line in Coconut source)
                                            _coconut.match_must_be_total(_coconut_exhaustiveness_field_7)  #78 (line in Coconut source)
                                    else:  #78 (line in Coconut source)
                                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_10)  #78 (line in Coconut source)
                                else:  #78 (line in Coconut source)
                                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_6)  #78 (line in Coconut source)
                            else:  #78 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_exhaustiveness_field_9)  #78 (line in Coconut source)
                        else:  #78 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_exhaustiveness_field_5)  #78 (line in Coconut source)
                    else:  #78 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_8)  #78 (line in Coconut source)
                else:  #78 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_4)  #78 (line in Coconut source)
            else:  #78 (line in Coconut source)
                _coconut.match_must_be_total(segment)  #78 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, FLinear, 'FLinear', 2)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, P, 'P', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, V2, 'V2', 2)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, FCubic, 'FCubic', 4)  # type: _coconut_matched_fields  #87 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, P, 'P', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, V2, 'V2', 2)  # type: _coconut_matched_fields  #87 (line in Coconut source)
        if _coconut.isinstance(segment, FLinear) and _coconut.bool():  #81 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(FLinear)(segment))[0]  #81 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, P)  #81 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_case_item_0))[0]  #81 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, V2)  #81 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(FLinear)(segment))[1]  #81 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, P)  #81 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_case_item_2))[0]  #81 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, V2)  #81 (line in Coconut source)
            ax = _coconut.data_fields_tuple(_coconut.fields_of(V2)(_coconut_case_item_1))[0]  #81 (line in Coconut source)
            ay = _coconut.data_fields_tuple(_coconut.fields_of(V2)(_coconut_case_item_1))[1]  #81 (line in Coconut source)
            bx = _coconut.data_fields_tuple(_coconut.fields_of(V2)(_coconut_case_item_3))[0]  #81 (line in Coconut source)
            by = _coconut.data_fields_tuple(_coconut.fields_of(V2)(_coconut_case_item_3))[1]  #81 (line in Coconut source)
            return lambda x, y: (  #81 (line in Coconut source)
                0 if (ay <= y) == (by <= y)  #82 (line in Coconut source)
                else 1 if ay <= y and (bx - ax) * (y - ay) - (x - ax) * (by - ay) > 0  #83 (line in Coconut source)
                else -1 if ay > y and (bx - ax) * (y - ay) - (x - ax) * (by - ay) < 0  #84 (line in Coconut source)
                else 0)  #85 (line in Coconut source)
        if _coconut.isinstance(segment, FCubic) and _coconut.bool():  #87 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(FCubic)(segment))[0]  #87 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, P)  #87 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_case_item_4))[0]  #87 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, V2)  #87 (line in Coconut source)
            _coconut_case_item_6 = _coconut.data_fields_tuple(_coconut.fields_of(FCubic)(segment))[1]  #87 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, P)  #87 (line in Coconut source)
            _coconut_case_item_7 = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_case_item_6))[0]  #87 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, V2)  #87 (line in Coconut source)
            _coconut_case_item_8 = _coconut.data_fields_tuple(_coconut.fields_of(FCubic)(segment))[2]  #87 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, P)  #87 (line in Coconut source)
            _coconut_case_item_9 = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_case_item_8))[0]  #87 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, V2)  #87 (line in Coconut source)
            _coconut_case_item_10 = _coconut.data_fields_tuple(_coconut.fields_of(FCubic)(segment))[3]  #87 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, P)  #87 (line in Coconut source)
            _coconut_case_item_11 = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_case_item_10))[0]  #87 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, V2)  #87 (line in Coconut source)
            x0 = _coconut.data_fields_tuple(_coconut.fields_of(V2)(_coconut_case_item_5))[0]  #87 (line in Coconut source)
            y0 = _coconut.data_fields_tuple(_coconut.fields_of(V2)(_coconut_case_item_5))[1]  #87 (line in Coconut source)
            x1 = _coconut.data_fields_tuple(_coconut.fields_of(V2)(_coconut_case_item_7))[0]  #87 (line in Coconut source)
            y1 = _coconut.data_fields_tuple(_coconut.fields_of(V2)(_coconut_case_item_7))[1]  #87 (line in Coconut source)
            x2 = _coconut.data_fields_tuple(_coconut.fields_of(V2)(_coconut_case_item_9))[0]  #87 (line in Coconut source)
            y2 = _coconut.data_fields_tuple(_coconut.fields_of(V2)(_coconut_case_item_9))[1]  #87 (line in Coconut source)
            x3 = _coconut.data_fields_tuple(_coconut.fields_of(V2)(_coconut_case_item_11))[0]  #87 (line in Coconut source)
            y3 = _coconut.data_fields_tuple(_coconut.fields_of(V2)(_coconut_case_item_11))[1]  #87 (line in Coconut source)
            a, b, c = y3 - 3 * y2 + 3 * y1 - y0, 3 * y0 - 6 * y1 + 3 * y2, 3 * (y1 - y0)  #88 (line in Coconut source)
            low, high, right = min(y0, y1, y2, y3), max(y0, y1, y2, y3), max(x0, x1, x2, x3)  #89 (line in Coconut source)

            def direction(x: float, t: float) -> int:  #91 (line in Coconut source)
                s = 1 - t  #92 (line in Coconut source)
                slope = (3 * a * t + 2 * b) * t + c  #93 (line in Coconut source)
                if (  #94 (line in Coconut source)
                    s * s * s * x0 + 3 * s * s * t * x1 + 3 * s * t * t * x2 + t * t * t * x3  #95 (line in Coconut source)
                    <= x):  #96 (line in Coconut source)
                    return 0  #98 (line in Coconut source)
                return 1 if slope > 0 and t < 1 else -1 if slope < 0 and t > 0 else 0  #99 (line in Coconut source)

            if not TYPE_CHECKING: _coconut_lazy_annotate_def(direction, None, lambda: {"float": lambda: float, "int": lambda: int})  #91 (line in Coconut source)


            return lambda x, y: (  #101 (line in Coconut source)
                sum((direction(x, t) for t in cubForm(a, b, c, y0 - y) if 0 <= t <= 1))  #102 (line in Coconut source)
                if low <= y <= high and x <= right else 0)  #103 (line in Coconut source)


        raise _coconut.NotImplementedError  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    @_coconut_match_params('1 segment', {"segment": 'FixedSegment', "return": '_Crosses'})  #78 (line in Coconut source)
    def _crosses(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #78 (line in Coconut source)
        """How often a segment crosses the line to the right of a point upwards, less how often it does downwards."""  #78 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #78 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #78 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
        if not TYPE_CHECKING:  #78 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_temp_1 = _coconut_match_temp_2 = _coconut_match_temp_3 = _coconut_sentinel  #78 (line in Coconut source)
        if not _coconut_match_check_0:  #81 (line in Coconut source)
            if _coconut_match_args_len == 1:  #81 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #81 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, FLinear if TYPE_CHECKING or _coconut_type(FLinear) is _coconut_type else _coconut_checkable(FLinear)):  #81 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, FLinear, 'FLinear', 2)  # type: _coconut_matched_fields  #81 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #81 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_5[0]  #81 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_5[1]  #81 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_6, P if TYPE_CHECKING or _coconut_type(P) is _coconut_type else _coconut_checkable(P))) and (_coconut.isinstance(_coconut_match_temp_7, P if TYPE_CHECKING or _coconut_type(P) is _coconut_type else _coconut_checkable(P))):  #81 (line in Coconut source)
                            _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_6, P, 'P', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_7, P, 'P', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
                            if (_coconut_match_temp_0 is not None) and (_coconut_match_temp_2 is not None):  #81 (line in Coconut source)
                                _coconut_match_temp_8 = _coconut_match_temp_0[0]  #81 (line in Coconut source)
                                _coconut_match_temp_9 = _coconut_match_temp_2[0]  #81 (line in Coconut source)
                                if (_coconut.isinstance(_coconut_match_temp_8, V2 if TYPE_CHECKING or _coconut_type(V2) is _coconut_type else _coconut_checkable(V2))) and (_coconut.isinstance(_coconut_match_temp_9, V2 if TYPE_CHECKING or _coconut_type(V2) is _coconut_type else _coconut_checkable(V2))):  #81 (line in Coconut source)
                                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_8, V2, 'V2', 2)  # type: _coconut_matched_fields  #81 (line in Coconut source)
                                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_9, V2, 'V2', 2)  # type: _coconut_matched_fields  #81 (line in Coconut source)
                                    if (_coconut_match_temp_1 is not None) and (_coconut_match_temp_3 is not None):  #81 (line in Coconut source)
                                        _coconut_match_set_name_ax = _coconut_match_temp_1[0]  #81 (line in Coconut source)
                                        _coconut_match_set_name_ay = _coconut_match_temp_1[1]  #81 (line in Coconut source)
                                        _coconut_match_set_name_bx = _coconut_match_temp_3[0]  #81 (line in Coconut source)
                                        _coconut_match_set_name_by = _coconut_match_temp_3[1]  #81 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #81 (line in Coconut source)
                                            _coconut_match_check_0 = True  #81 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #81 (line in Coconut source)
                                        _coconut_match_check_0 = None  #81 (line in Coconut source)
                                        _coconut_match_left_out_0 = (_coconut_match_temp_8, V2, 'V2', 2, ())  #81 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #81 (line in Coconut source)
                                _coconut_match_check_0 = None  #81 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_6, P, 'P', 1, ())  #81 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #81 (line in Coconut source)
                        _coconut_match_check_0 = None  #81 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, FLinear, 'FLinear', 2, ())  #81 (line in Coconut source)
            if _coconut_match_check_0:  #81 (line in Coconut source)
                ax = _coconut_match_set_name_ax  #81 (line in Coconut source)
                ay = _coconut_match_set_name_ay  #81 (line in Coconut source)
                bx = _coconut_match_set_name_bx  #81 (line in Coconut source)
                by = _coconut_match_set_name_by  #81 (line in Coconut source)

                return lambda x, y: (  #81 (line in Coconut source)
                    0 if (ay <= y) == (by <= y)  #82 (line in Coconut source)
                    else 1 if ay <= y and (bx - ax) * (y - ay) - (x - ax) * (by - ay) > 0  #83 (line in Coconut source)
                    else -1 if ay > y and (bx - ax) * (y - ay) - (x - ax) * (by - ay) < 0  #84 (line in Coconut source)
                    else 0)  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            if _coconut_match_args_len == 1:  #87 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #87 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, FCubic if TYPE_CHECKING or _coconut_type(FCubic) is _coconut_type else _coconut_checkable(FCubic)):  #87 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, FCubic, 'FCubic', 4)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #87 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_11[0]  #87 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_11[1]  #87 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_11[2]  #87 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_11[3]  #87 (line in Coconut source)
                        if ((not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_match_temp_12 or _coconut.isinstance(_coconut_match_temp_12, P if TYPE_CHECKING or _coconut_type(P) is _coconut_type else _coconut_checkable(P)))) and ((not TYPE_CHECKING and _coconut_match_temp_2 is _coconut_match_temp_13 or _coconut.isinstance(_coconut_match_temp_13, P if TYPE_CHECKING or _coconut_type(P) is _coconut_type else _coconut_checkable(P)))) and (_coconut.isinstance(_coconut_match_temp_14, P if TYPE_CHECKING or _coconut_type(P) is _coconut_type else _coconut_checkable(P))) and (_coconut.isinstance(_coconut_match_temp_15, P if TYPE_CHECKING or _coconut_type(P) is _coconut_type else _coconut_checkable(P))):  #87 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_12, P, 'P', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_12 else _coconut_match_temp_12  # type: _coconut_matched_fields  #87 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_13, P, 'P', 1) if TYPE_CHECKING or _coconut_match_temp_2 is not _coconut_match_temp_13 else _coconut_match_temp_13  # type: _coconut_matched_fields  #87 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_14, P, 'P', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_15, P, 'P', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                            if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_17 is not None) and (_coconut_match_temp_18 is not None) and (_coconut_match_temp_19 is not None):  #87 (line in Coconut source)
                                _coconut_match_temp_20 = _coconut_match_temp_16[0]  #87 (line in Coconut source)
                                _coconut_match_temp_21 = _coconut_match_temp_17[0]  #87 (line in Coconut source)
                                _coconut_match_temp_22 = _coconut_match_temp_18[0]  #87 (line in Coconut source)
                                _coconut_match_temp_23 = _coconut_match_temp_19[0]  #87 (line in Coconut source)
                                if ((not TYPE_CHECKING and _coconut_match_temp_1 is _coconut_match_temp_20 or _coconut.isinstance(_coconut_match_temp_20, V2 if TYPE_CHECKING or _coconut_type(V2) is _coconut_type else _coconut_checkable(V2)))) and ((not TYPE_CHECKING and _coconut_match_temp_3 is _coconut_match_temp_21 or _coconut.isinstance(_coconut_match_temp_21, V2 if TYPE_CHECKING or _coconut_type(V2) is _coconut_type else _coconut_checkable(V2)))) and (_coconut.isinstance(_coconut_match_temp_22, V2 if TYPE_CHECKING or _coconut_type(V2) is _coconut_type else _coconut_checkable(V2))) and (_coconut.isinstance(_coconut_match_temp_23, V2 if TYPE_CHECKING or _coconut_type(V2) is _coconut_type else _coconut_checkable(V2))):  #87 (line in Coconut source)
                                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_20, V2, 'V2', 2) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_match_temp_20 else _coconut_match_temp_20  # type: _coconut_matched_fields  #87 (line in Coconut source)
                                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_21, V2, 'V2', 2) if TYPE_CHECKING or _coconut_match_temp_3 is not _coconut_match_temp_21 else _coconut_match_temp_21  # type: _coconut_matched_fields  #87 (line in Coconut source)
                                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_22, V2, 'V2', 2)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_23, V2, 'V2', 2)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                                    if (_coconut_match_temp_24 is not None) and (_coconut_match_temp_25 is not None) and (_coconut_match_temp_26 is not None) and (_coconut_match_temp_27 is not None):  #87 (line in Coconut source)
                                        _coconut_match_set_name_x0 = _coconut_match_temp_24[0]  #87 (line in Coconut source)
                                        _coconut_match_set_name_y0 = _coconut_match_temp_24[1]  #87 (line in Coconut source)
                                        _coconut_match_set_name_x1 = _coconut_match_temp_25[0]  #87 (line in Coconut source)
                                        _coconut_match_set_name_y1 = _coconut_match_temp_25[1]  #87 (line in Coconut source)
                                        _coconut_match_set_name_x2 = _coconut_match_temp_26[0]  #87 (line in Coconut source)
                                        _coconut_match_set_name_y2 = _coconut_match_temp_26[1]  #87 (line in Coconut source)
                                        _coconut_match_set_name_x3 = _coconut_match_temp_27[0]  #87 (line in Coconut source)
                                        _coconut_match_set_name_y3 = _coconut_match_temp_27[1]  #87 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                                            _coconut_match_check_0 = True  #87 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #87 (line in Coconut source)
                                        _coconut_match_check_0 = None  #87 (line in Coconut source)
                                        _coconut_match_left_out_0 = (_coconut_match_temp_20, V2, 'V2', 2, ())  #87 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #87 (line in Coconut source)
                                _coconut_match_check_0 = None  #87 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_12, P, 'P', 1, ())  #87 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #87 (line in Coconut source)
                        _coconut_match_check_0 = None  #87 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, FCubic, 'FCubic', 4, ())  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                x0 = _coconut_match_set_name_x0  #87 (line in Coconut source)
                y0 = _coconut_match_set_name_y0  #87 (line in Coconut source)
                x1 = _coconut_match_set_name_x1  #87 (line in Coconut source)
                y1 = _coconut_match_set_name_y1  #87 (line in Coconut source)
                x2 = _coconut_match_set_name_x2  #87 (line in Coconut source)
                y2 = _coconut_match_set_name_y2  #87 (line in Coconut source)
                x3 = _coconut_match_set_name_x3  #87 (line in Coconut source)
                y3 = _coconut_match_set_name_y3  #87 (line in Coconut source)

                a, b, c = y3 - 3 * y2 + 3 * y1 - y0, 3 * y0 - 6 * y1 + 3 * y2, 3 * (y1 - y0)  #88 (line in Coconut source)
                low, high, right = min(y0, y1, y2, y3), max(y0, y1, y2, y3), max(x0, x1, x2, x3)  #89 (line in Coconut source)

                def direction(x: float, t: float) -> int:  #91 (line in Coconut source)
                    s = 1 - t  #92 (line in Coconut source)
                    slope = (3 * a * t + 2 * b) * t + c  #93 (line in Coconut source)
                    if (s * s * s * x0 + 3 * s * s * t * x1 + 3 * s * t * t * x2 + t * t * t * x3  #95 (line in Coconut source)
                        <= x):  #96 (line in Coconut source)
                        return 0  #98 (line in Coconut source)
                    return 1 if slope > 0 and t < 1 else -1 if slope < 0 and t > 0 else 0  #99 (line in Coconut source)

                if not TYPE_CHECKING: _coconut_lazy_annotate_def(direction, None, lambda: {"float": lambda: float, "int": lambda: int})  #91 (line in Coconut source)


                return lambda x, y: (  #101 (line in Coconut source)
                    sum((direction(x, t) for t in cubForm(a, b, c, y0 - y) if 0 <= t <= 1))  #102 (line in Coconut source)
                    if low <= y <= high and x <= right else 0)  #103 (line in Coconut source)



        if not _coconut_match_check_0:  #78 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _crosses', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #78 (line in Coconut source)




def _windings(trails: _coconut.typing.Sequence[Located[Trail]]) -> _coconut.typing.Callable[[Point], int]:  #107 (line in Coconut source)
    counts = [_crosses(segment) for t in trails if isLoop(t) for segment in fixTrail(t)]  #108 (line in Coconut source)
    return lambda p: sum((crosses(p.unP.x, p.unP.y) for crosses in counts))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_windings)  #107 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def isInsideWinding(path: T.Any, p: Point) -> bool:  #112 (line in Coconut source)
    """
    isInsideWinding :: HasQuery t Crossings => t -> Point (V t) (N t) -> Bool
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(_inside(Winding(), path))(p)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isInsideWinding)  #112 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def isInsideEvenOdd(path: T.Any, p: Point) -> bool:  #119 (line in Coconut source)
    """
    isInsideEvenOdd :: HasQuery t Crossings => t -> Point (V t) (N t) -> Bool
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(_inside(EvenOdd(), path))(p)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isInsideEvenOdd)  #119 (line in Coconut source)


if TYPE_CHECKING:  #126 (line in Coconut source)
    def _inside(rule: FillRule, path: T.Any) -> _coconut.typing.Callable[[Point], bool]:  #126 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #126 (line in Coconut source)
            if _coconut.isinstance(rule, Winding) or _coconut.isinstance(rule, EvenOdd):  #126 (line in Coconut source)
                pass  #126 (line in Coconut source)
            else:  #126 (line in Coconut source)
                _coconut.match_must_be_total(rule)  #126 (line in Coconut source)
        if _coconut.isinstance(rule, Winding):  #128 (line in Coconut source)
            return _coconut_base_compose(_windings(pathTrails(path)), (_coconut_partial((_coconut.operator.ne), 0), 0, False))  #128 (line in Coconut source)
        if _coconut.isinstance(rule, EvenOdd):  #129 (line in Coconut source)
            return _coconut_base_compose(_windings(pathTrails(path)), (lambda times: times % 2 == 1, 0, False))  #129 (line in Coconut source)


        # drawing them:


        raise _coconut.NotImplementedError  #126 (line in Coconut source)
else:  #126 (line in Coconut source)
    @_coconut_match_params('1 rule, path', {"rule": 'FillRule', "path": 'T.Any', "return": '_coconut.typing.Callable[[Point], bool]'})  #126 (line in Coconut source)
    def _inside(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #126 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #126 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #126 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #126 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #126 (line in Coconut source)
        if not _coconut_match_check_1:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #128 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("path" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #128 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("path")  #128 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, Winding):  #128 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is Winding and _coconut.len(_coconut_match_temp_28) == 0 else _coconut_match_data_fields(_coconut_match_temp_28, Winding, 'Winding', 0)  #128 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_29  #128 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_1 = True  #128 (line in Coconut source)
            if _coconut_match_check_1:  #128 (line in Coconut source)
                path = _coconut_match_set_name_path  #128 (line in Coconut source)

                return _coconut_base_compose(_windings(pathTrails(path)), (_coconut_partial((_coconut.operator.ne), 0), 0, False))  #128 (line in Coconut source)

        if not _coconut_match_check_1:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #129 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("path" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #129 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("path")  #129 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, EvenOdd):  #129 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is EvenOdd and _coconut.len(_coconut_match_temp_31) == 0 else _coconut_match_data_fields(_coconut_match_temp_31, EvenOdd, 'EvenOdd', 0)  #129 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_32  #129 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_1 = True  #129 (line in Coconut source)
            if _coconut_match_check_1:  #129 (line in Coconut source)
                path = _coconut_match_set_name_path  #129 (line in Coconut source)

                return _coconut_base_compose(_windings(pathTrails(path)), (lambda times: times % 2 == 1, 0, False))  #129 (line in Coconut source)






        if _coconut_match_check_1 is False:  #126 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _inside', _coconut_match_args, _coconut_match_kwargs)  #126 (line in Coconut source)




@_coconut_tco  #135 (line in Coconut source)
def stroke(path: T.Any) -> QDiagram:  #135 (line in Coconut source)
    """
    stroke :: ToPath t => t -> QDiagram b V2 n Any
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(stroke_)(path)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stroke)  #135 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def stroke_(  #142 (line in Coconut source)
    path: T.Any,  #143 (line in Coconut source)
    vertexNames: _coconut.typing.Sequence[_coconut.typing.Sequence[T.Any]]=(),  #144 (line in Coconut source)
    queryFillRule: FillRule=Winding()  #145 (line in Coconut source)
    ) -> QDiagram:  #146 (line in Coconut source)
    """
    stroke' :: ToPath t => StrokeOpts a -> t -> QDiagram b V2 n Any
    -- with names for the vertices of each trail, and a rule for which points
    --  are inside of the diagram (but it's drawn with fillRule's)
    """  #151 (line in Coconut source)
    # what's a diagram already stays one, unless it's to be drawn otherwise
    if ((isinstance)(  #153 (line in Coconut source)
        path, QDiagram)  #154 (line in Coconut source)
        and not vertexNames  #155 (line in Coconut source)
        and (_coconut.isinstance)(queryFillRule, Winding)):  #156 (line in Coconut source)
        return path  #158 (line in Coconut source)
    lines, loops = partitionPath(lambda t: not isLoop(t), path)  #159 (line in Coconut source)
    drawn = _coconut_partial(_drawn, vertexNames, queryFillRule)  #160 (line in Coconut source)
    if not lines.trails:  #162 (line in Coconut source)
        return _coconut_tail_call_of(drawn)(loops)  #162 (line in Coconut source)
    if not loops.trails:  #163 (line in Coconut source)
        return _coconut_tail_call_of(drawn)(lines)  #163 (line in Coconut source)
    return _coconut_tail_call_of(drawn(lines).__mappend__)(drawn(loops))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stroke_)  #142 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def _drawn(vertexNames: _coconut.typing.Sequence[_coconut.typing.Sequence[T.Any]], rule: FillRule, path: Path) -> QDiagram:  #168 (line in Coconut source)
    named = [  #169 (line in Coconut source)
        (name, subPoint(p))  #170 (line in Coconut source)
        for names, ps in zip(vertexNames, pathVertices(path) if vertexNames else ())  #171 (line in Coconut source)
        for name, p in zip(names, ps)]  #172 (line in Coconut source)
    return _coconut_tail_call_of(mkQD)(  #174 (line in Coconut source)
        path,  #175 (line in Coconut source)
        getEnvelope(path),  #176 (line in Coconut source)
        getTrace(path),  #177 (line in Coconut source)
        fromNames(named),  #178 (line in Coconut source)
        Query(_coconut_base_compose(_inside(rule, path), (Any, 0, False))))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drawn)  #168 (line in Coconut source)


strokeP = stroke  #183 (line in Coconut source)
strokeP_ = stroke_  #184 (line in Coconut source)
strokePath = stroke  #185 (line in Coconut source)
strokeTrail = stroke  #186 (line in Coconut source)
strokeT = stroke  #187 (line in Coconut source)
strokeLine = stroke  #188 (line in Coconut source)
strokeLoop = stroke  #189 (line in Coconut source)
strokeLocTrail = stroke  #190 (line in Coconut source)
strokeLocT = stroke  #191 (line in Coconut source)
strokeLocLine = stroke  #192 (line in Coconut source)
strokeLocLoop = stroke  #193 (line in Coconut source)


# clipping:


class Clip(_coconut.NamedTuple("Clip", [("paths", 'T.Tuple[Path, ...]')])):  #199 (line in Coconut source)
    """
    newtype Clip n = Clip [Path V2 n]
    -- only what's inside of all of these is drawn
    """  #203 (line in Coconut source)

    __slots__ = ()  #199 (line in Coconut source)
    _coconut_is_data = True  #199 (line in Coconut source)
    __match_args__ = ('paths',)  #199 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #199 (line in Coconut source)
    def __eq__(self, other):  #199 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #199 (line in Coconut source)
    def __hash__(self):  #199 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #199 (line in Coconut source)
    if not TYPE_CHECKING:  #199 (line in Coconut source)
        paths: T.Tuple[Path, ...]  #199 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #199 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #199 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #199 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #199 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #199 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (paths,) = _coconut.data_field_getters(1)  #199 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #199 (line in Coconut source)

    def __mappend__(self, other: Clip) -> Clip:  #205 (line in Coconut source)
        return Clip(self.paths + other.paths)  #205 (line in Coconut source)


    def __transform__(self, t: Transformation) -> Clip:  #207 (line in Coconut source)
        return Clip(  #207 (line in Coconut source)
            tuple((p.__transform__(t) for p in self.paths)))  #208 (line in Coconut source)


    #: _clip :: Lens' (Style V2 n) [Path V2 n]

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('paths',))  #207 (line in Coconut source)

_clip = _coconut_forward_compose(non([]), mapping(iso(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.paths) if TYPE_CHECKING else _coconut.operator.attrgetter("paths")), (list, 0, False)), lambda ps: Clip(tuple(ps)))), atTAttr(Clip))  #213 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #216 (line in Coconut source)

@_coconut_tco  #220 (line in Coconut source)
def clipBy(path: T.Any, x: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #216 (line in Coconut source)
    """
    clipBy :: HasStyle a => Path V2 n -> a -> a
    -- without changing the envelope or trace
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(applyTAttr)(Clip((toPath(path),)), x)  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clipBy)  #216 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def clipTo(path: T.Any, d: QDiagram) -> QDiagram:  #224 (line in Coconut source)
    """
    clipTo :: Path V2 n -> QDiagram b V2 n Any -> QDiagram b V2 n Any
    -- with the envelope and trace of what's still drawn (an envelope that
    --  might be larger, since it's what's in both of theirs)
    """  #229 (line in Coconut source)
    p = toPath(path)  #230 (line in Coconut source)
    e1, e2 = getEnvelope(p), getEnvelope(d)  #231 (line in Coconut source)
    t1, t2 = getTrace(p), getTrace(d)  #232 (line in Coconut source)
    in_path, in_diagram = _inside(Winding(), p), query(d)  #233 (line in Coconut source)

    def hits(start: Point, v: Vector) -> T.List[float]:  #235 (line in Coconut source)
        along = lambda s: P(V2(start.unP.x + s * v.x, start.unP.y + s * v.y))  #236 (line in Coconut source)
        px, py, vx, vy = *start.unP, *v  #237 (line in Coconut source)
        return [  #238 (line in Coconut source)
            *(s for s in t2._all_hits(px, py, vx, vy) if in_path(along(s))), *(  #239 (line in Coconut source)
                s  #241 (line in Coconut source)
                for s in t1._all_hits(px, py, vx, vy)  #242 (line in Coconut source)
                if in_diagram.runQuery(along(s)) == Any(True))]  #243 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(hits, None, lambda: {"Point": lambda: Point, "Vector": lambda: Vector, "T": lambda: T, "float": lambda: float})  #235 (line in Coconut source)


    clipped_d = clipBy(p, d)  #247 (line in Coconut source)
    enveloped = setEnvelope(  #248 (line in Coconut source)
        mkEnvelope(lambda v: min(e1._reach(v.x, v.y), e2._reach(v.x, v.y))), clipped_d  #249 (line in Coconut source)
        ) if e1.reaches and e2.reaches else clipped_d  #250 (line in Coconut source)
    return _coconut_tail_call_of(setTrace)(mkTrace(hits), enveloped)  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clipTo)  #224 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def clipped(path: T.Any, d: QDiagram) -> QDiagram:  #254 (line in Coconut source)
    """
    clipped :: Path V2 n -> QDiagram b V2 n Any -> QDiagram b V2 n Any
    -- with the envelope and trace of the path
    """  #258 (line in Coconut source)
    p = toPath(path)  #259 (line in Coconut source)
    return _coconut_tail_call_of((setTrace))(getTrace(p),  #260 (line in Coconut source)
        (setEnvelope)(getEnvelope(p),  #262 (line in Coconut source)
        clipBy(p, d)))  #261 (line in Coconut source)


# where they cross:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clipped)  #254 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def intersectPoints(x: T.Any, y: T.Any) -> T.List[Point]:  #270 (line in Coconut source)
    """
    intersectPoints :: (ToPath t, ToPath s) => t -> s -> [P2 n]
    -- where paths (or trails, or diagrams) cross
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(intersectPoints_)(1e-8, x, y)  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectPoints)  #270 (line in Coconut source)


def intersectPoints_(eps: float, x: T.Any, y: T.Any) -> T.List[Point]:  #278 (line in Coconut source)
    """
    intersectPoints' :: (ToPath t, ToPath s) => n -> t -> s -> [P2 n]
    """  #281 (line in Coconut source)
    return [  #282 (line in Coconut source)
        p  #283 (line in Coconut source)
        for xs in fixPath(x)  #284 (line in Coconut source)
        for ys in fixPath(y)  #285 (line in Coconut source)
        for a in xs  #286 (line in Coconut source)
        for b in ys  #287 (line in Coconut source)
        for p in intersectPointsS_(eps, a, b)]  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectPoints_)  #278 (line in Coconut source)


intersectPointsP = intersectPoints  #292 (line in Coconut source)
intersectPointsP_ = intersectPoints_  #293 (line in Coconut source)
intersectPointsT = intersectPoints  #294 (line in Coconut source)
intersectPointsT_ = intersectPoints_  #295 (line in Coconut source)


__all__ = [  #298 (line in Coconut source)
    "FillRule",  #299 (line in Coconut source)
    "Winding",  #300 (line in Coconut source)
    "EvenOdd",  #301 (line in Coconut source)
    "fillRule",  #302 (line in Coconut source)
    "_fillRule",  #303 (line in Coconut source)
    "isInsideWinding",  #304 (line in Coconut source)
    "isInsideEvenOdd",  #305 (line in Coconut source)
    "stroke",  #306 (line in Coconut source)
    "stroke_",  #307 (line in Coconut source)
    "strokeP",  #308 (line in Coconut source)
    "strokeP_",  #309 (line in Coconut source)
    "strokePath",  #310 (line in Coconut source)
    "strokeTrail",  #311 (line in Coconut source)
    "strokeT",  #312 (line in Coconut source)
    "strokeLine",  #313 (line in Coconut source)
    "strokeLoop",  #314 (line in Coconut source)
    "strokeLocTrail",  #315 (line in Coconut source)
    "strokeLocT",  #316 (line in Coconut source)
    "strokeLocLine",  #317 (line in Coconut source)
    "strokeLocLoop",  #318 (line in Coconut source)
    "Clip",  #319 (line in Coconut source)
    "_clip",  #320 (line in Coconut source)
    "clipBy",  #321 (line in Coconut source)
    "clipTo",  #322 (line in Coconut source)
    "clipped",  #323 (line in Coconut source)
    "intersectPoints",  #324 (line in Coconut source)
    "intersectPoints_",  #325 (line in Coconut source)
    "intersectPointsP",  #326 (line in Coconut source)
    "intersectPointsP_",  #327 (line in Coconut source)
    "intersectPointsT",  #328 (line in Coconut source)
    "intersectPointsT_"]  #329 (line in Coconut source)
