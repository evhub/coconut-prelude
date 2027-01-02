#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x30b8795d

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Linear/Plucker.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Linear.Plucker: Plücker coordinates, which stand for lines in three dimensions.

    # two lines, given two points on each:
    a = plucker(point(V3(0, 0, 0)), point(V3(1, 0, 0)))
    b = plucker(point(V3(0, 0, 0)), point(V3(0, 1, 0)))
    intersects(a, b)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.Control.Lens.Lens import lens  #12 (line in Coconut source)
from prelude.Linear.Epsilon import nearZero  #13 (line in Coconut source)
from prelude.Linear.Internal import E  #14 (line in Coconut source)
from prelude.Linear.Internal import Vector  #14 (line in Coconut source)
from prelude.Linear.Internal import component  #14 (line in Coconut source)
from prelude.Linear.Metric import dot  #15 (line in Coconut source)
from prelude.Linear.V3 import V3  #16 (line in Coconut source)
from prelude.Linear.V3 import cross  #16 (line in Coconut source)
from prelude.Linear.V4 import V4  #17 (line in Coconut source)
from prelude.Linear.V4 import _extended  #17 (line in Coconut source)
from prelude.Linear.V4 import normalizePoint  #17 (line in Coconut source)
from prelude.base.deriving import deriving  #18 (line in Coconut source)
from prelude.base.deriving import Ord  #18 (line in Coconut source)
from prelude.base.deriving import Read  #18 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #22 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    class _coconut_data_fields_Plucker(_coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut_typevar_A_0', '_coconut_typevar_A_0', '_coconut_typevar_A_0', '_coconut_typevar_A_0', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
        __match_args__ = ('x01', 'x02', 'x03', 'x23', 'x31', 'x12')  #22 (line in Coconut source)
        def __new__(cls, x01: '_coconut_typevar_A_0', x02: '_coconut_typevar_A_0', x03: '_coconut_typevar_A_0', x23: '_coconut_typevar_A_0', x31: '_coconut_typevar_A_0', x12: '_coconut_typevar_A_0'):  #22 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def x01(self) -> '_coconut_typevar_A_0':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def x02(self) -> '_coconut_typevar_A_0':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def x03(self) -> '_coconut_typevar_A_0':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def x23(self) -> '_coconut_typevar_A_0':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def x31(self) -> '_coconut_typevar_A_0':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def x12(self) -> '_coconut_typevar_A_0':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    class _coconut_data_fields_Plucker(_coconut.NamedTuple("Plucker", [("x01", '_coconut_typevar_A_0'), ("x02", '_coconut_typevar_A_0'), ("x03", '_coconut_typevar_A_0'), ("x23", '_coconut_typevar_A_0'), ("x31", '_coconut_typevar_A_0'), ("x12", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
        __slots__ = ()  #22 (line in Coconut source)
@deriving(Ord, Read)  #21 (line in Coconut source)
class Plucker(_coconut_data_fields_Plucker[_coconut_typevar_A_0], Vector[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
    """
    data Plucker a = Plucker !a !a !a !a !a !a
    """  #25 (line in Coconut source)


    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('x01', 'x02', 'x03', 'x23', 'x31', 'x12')  #22 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #22 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #22 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        x01: _coconut_typevar_A_0  #22 (line in Coconut source)
        x02: _coconut_typevar_A_0  #22 (line in Coconut source)
        x03: _coconut_typevar_A_0  #22 (line in Coconut source)
        x23: _coconut_typevar_A_0  #22 (line in Coconut source)
        x31: _coconut_typevar_A_0  #22 (line in Coconut source)
        x12: _coconut_typevar_A_0  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x01, x02, x03, x23, x31, x12,) = _coconut.data_field_getters(6)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #22 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #22 (line in Coconut source)
        __iter_getitem__ = None  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x01', 'x02', 'x03', 'x23', 'x31', 'x12'))  #22 (line in Coconut source)

@_coconut_tco  #28 (line in Coconut source)
def plucker(p: V4[T.Any], q: V4[T.Any]) -> Plucker[T.Any]:  #28 (line in Coconut source)
    """
    plucker :: Num a => V4 a -> V4 a -> Plucker a
    -- the line through two points, in homogeneous coordinates
    """  #32 (line in Coconut source)
    return _coconut_tail_call_of(Plucker)(  #33 (line in Coconut source)
        p.x * q.y - p.y * q.x,  #34 (line in Coconut source)
        p.x * q.z - p.z * q.x,  #35 (line in Coconut source)
        p.y * q.z - p.z * q.y,  #36 (line in Coconut source)
        p.x * q.w - p.w * q.x,  #37 (line in Coconut source)
        p.y * q.w - p.w * q.y,  #38 (line in Coconut source)
        p.z * q.w - p.w * q.z)  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plucker)  #28 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def plucker3D(p: V3[T.Any], q: V3[T.Any]) -> Plucker[T.Any]:  #43 (line in Coconut source)
    """
    plucker3D :: Num a => V3 a -> V3 a -> Plucker a
    -- the line through two points: the way it goes, and its moment. (This lays
    --  the coordinates out differently from plucker. The functions below that
    --  need to know which is which, such as passes, take these.)
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(Plucker)(*(p - q)._elements(), *cross(p, q)._elements())  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plucker3D)  #43 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def _negated_component(name: str) -> T.Any:  #53 (line in Coconut source)
    return _coconut_tail_call_of(lens)(lambda v: -v._component(name), lambda v, x: v._with_component(name, -x))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_negated_component)  #53 (line in Coconut source)


p01 = component("x01")  #57 (line in Coconut source)
p02 = component("x02")  #58 (line in Coconut source)
p03 = component("x03")  #59 (line in Coconut source)
p23 = component("x23")  #60 (line in Coconut source)
p31 = component("x31")  #61 (line in Coconut source)
p12 = component("x12")  #62 (line in Coconut source)
p10 = _negated_component("x01")  #63 (line in Coconut source)
p20 = _negated_component("x02")  #64 (line in Coconut source)
p30 = _negated_component("x03")  #65 (line in Coconut source)
p32 = _negated_component("x23")  #66 (line in Coconut source)
p13 = _negated_component("x31")  #67 (line in Coconut source)
p21 = _negated_component("x12")  #68 (line in Coconut source)

e01: E = E(p01)  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)
e02: E = E(p02)  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)
e03: E = E(p03)  #72 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #72 (line in Coconut source)
e23: E = E(p23)  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)
e31: E = E(p31)  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)
e12: E = E(p12)  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)




def _coconut_op_U3e_U3c(u: Plucker[T.Any], v: Plucker[T.Any]) -> T.Any:  #81 (line in Coconut source)
    """
    (><) :: Num a => Plucker a -> Plucker a -> a
    -- the bilinear form that's 0 for plucker's coordinates of two lines that meet
    """  #85 (line in Coconut source)
    return (  #86 (line in Coconut source)
        u.x01 * v.x12  #87 (line in Coconut source)
        - u.x02 * v.x31  #88 (line in Coconut source)
        + u.x03 * v.x23  #89 (line in Coconut source)
        + u.x23 * v.x03  #90 (line in Coconut source)
        - u.x31 * v.x02  #91 (line in Coconut source)
        + u.x12 * v.x01)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U3c)  #81 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def squaredError(v: Plucker[T.Any]) -> T.Any:  #96 (line in Coconut source)
    """
    squaredError :: Num a => Plucker a -> a
    -- how far v is from being a line, which is 0 for one
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3e_U3c))(v, v)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(squaredError)  #96 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def isotropic(v: Plucker[T.Any]) -> bool:  #104 (line in Coconut source)
    """
    isotropic :: Epsilon a => Plucker a -> Bool
    -- whether v is close to being a line, for plucker's coordinates
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(nearZero)(squaredError(v))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isotropic)  #104 (line in Coconut source)


def _parts(v: Plucker[T.Any]) -> (_coconut.typing.Tuple[V3[T.Any], V3[T.Any]]):  #112 (line in Coconut source)
    """The way that a line goes, and its moment."""  #113 (line in Coconut source)
    return (V3(v.x01, v.x02, v.x03), V3(v.x23, v.x31, v.x12))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parts)  #112 (line in Coconut source)


class _coconut_union_LinePass(_coconut.union_base):  #117 (line in Coconut source)
    """
    data LinePass = Coplanar | Clockwise | Counterclockwise
    -- how one line goes past another
    """  #121 (line in Coconut source)
    __slots__ = ()  #117 (line in Coconut source)
    if TYPE_CHECKING:  #117 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Coplanar], _coconut.typing.Type[Clockwise], _coconut.typing.Type[Counterclockwise]], ...]]'  #117 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_LinePass]]'  #117 (line in Coconut source)
    else:  #117 (line in Coconut source)
        _coconut_union_variants = ('Coplanar', 'Clockwise', 'Counterclockwise')  #117 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_LinePass = _coconut.class_named(_coconut_py_str('LinePass'))(_coconut_union_LinePass)  #117 (line in Coconut source)
class Coplanar(_coconut_union_LinePass, _coconut.collections.namedtuple("Coplanar", ()), _coconut.union_variant):  #122 (line in Coconut source)
    __slots__ = ()  #122 (line in Coconut source)
    _coconut_is_data = True  #122 (line in Coconut source)
    __match_args__ = ()  #122 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #122 (line in Coconut source)
    def __eq__(self, other):  #122 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #122 (line in Coconut source)
    def __hash__(self):  #122 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #122 (line in Coconut source)
    if not TYPE_CHECKING:  #122 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #122 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #122 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #122 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #122 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #122 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #122 (line in Coconut source)

class Clockwise(_coconut_union_LinePass, _coconut.collections.namedtuple("Clockwise", ()), _coconut.union_variant):  #123 (line in Coconut source)
    __slots__ = ()  #123 (line in Coconut source)
    _coconut_is_data = True  #123 (line in Coconut source)
    __match_args__ = ()  #123 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #123 (line in Coconut source)
    def __eq__(self, other):  #123 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #123 (line in Coconut source)
    def __hash__(self):  #123 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #123 (line in Coconut source)
    if not TYPE_CHECKING:  #123 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #123 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #123 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #123 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #123 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #123 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #123 (line in Coconut source)

class Counterclockwise(_coconut_union_LinePass, _coconut.collections.namedtuple("Counterclockwise", ()), _coconut.union_variant):  #124 (line in Coconut source)
    __slots__ = ()  #124 (line in Coconut source)
    _coconut_is_data = True  #124 (line in Coconut source)
    __match_args__ = ()  #124 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #124 (line in Coconut source)
    def __eq__(self, other):  #124 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #124 (line in Coconut source)
    def __hash__(self):  #124 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #124 (line in Coconut source)
    if not TYPE_CHECKING:  #124 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #124 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #124 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #124 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #124 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #124 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #124 (line in Coconut source)



if TYPE_CHECKING:  #117 (line in Coconut source)
    LinePass: _coconut.typing.TypeAlias = Coplanar | Clockwise | Counterclockwise  #117 (line in Coconut source)
else:  #117 (line in Coconut source)
    _coconut_union_LinePass.__union_variants__ = (Coplanar, Clockwise, Counterclockwise)  #117 (line in Coconut source)
    _coconut_union_LinePass.__union__ = _coconut_union_LinePass  #117 (line in Coconut source)
    LinePass = _coconut_union_LinePass  #117 (line in Coconut source)

def passes(a: Plucker[T.Any], b: Plucker[T.Any]) -> LinePass:  #127 (line in Coconut source)
    """
    passes :: (Epsilon a, Ord a) => Plucker a -> Plucker a -> LinePass
    -- which way around a the line b goes, or whether they're in one plane
    """  #131 (line in Coconut source)
    _coconut_where_u1_0, _coconut_where_v1_0 = _parts(a)  #135 (line in Coconut source)
    _coconut_where_u2_0, _coconut_where_v2_0 = _parts(b)  #136 (line in Coconut source)
    _coconut_where_side_0 = dot(_coconut_where_u1_0, _coconut_where_v2_0) + dot(_coconut_where_u2_0, _coconut_where_v1_0)  #137 (line in Coconut source)


    return (  #132 (line in Coconut source)
        Coplanar() if nearZero(_coconut_where_side_0) else Counterclockwise() if _coconut_where_side_0 > 0 else Clockwise())  #133 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(passes)  #127 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def parallel(a: Plucker[T.Any], b: Plucker[T.Any]) -> bool:  #140 (line in Coconut source)
    """
    parallel :: Epsilon a => Plucker a -> Plucker a -> Bool
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(nearZero)(cross(_parts(a)[0], _parts(b)[0]))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parallel)  #140 (line in Coconut source)


def intersects(a: Plucker[T.Any], b: Plucker[T.Any]) -> bool:  #147 (line in Coconut source)
    """
    intersects :: (Epsilon a, Ord a) => Plucker a -> Plucker a -> Bool
    -- whether two lines meet at a point
    """  #151 (line in Coconut source)
    return not parallel(a, b) and passes(a, b) == Coplanar()  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersects)  #147 (line in Coconut source)


def _ratio(a: Plucker[T.Any], b: Plucker[T.Any]) -> T.Any:  #155 (line in Coconut source)
    """How many times as long as b a is, going by the first element of b that isn't 0."""  #156 (line in Coconut source)
    return next((x / y for x, y in zip(a._elements(), b._elements()) if not nearZero(y)), 1)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ratio)  #155 (line in Coconut source)


def coincides(a: Plucker[T.Any], b: Plucker[T.Any]) -> bool:  #160 (line in Coconut source)
    """
    coincides :: (Epsilon a, Fractional a) => Plucker a -> Plucker a -> Bool
    -- whether two are the same line, going either way
    """  #164 (line in Coconut source)
    return all(map(nearZero, (b * _ratio(a, b) - a)._elements()))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coincides)  #160 (line in Coconut source)


def coincides_(a: Plucker[T.Any], b: Plucker[T.Any]) -> bool:  #168 (line in Coconut source)
    """
    coincides' :: (Epsilon a, Fractional a, Ord a) => Plucker a -> Plucker a -> Bool
    -- whether two are the same line, going the same way
    """  #172 (line in Coconut source)
    return coincides(a, b) and _ratio(a, b) > 0  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coincides_)  #168 (line in Coconut source)


def quadranceToOrigin(v: Plucker[T.Any]) -> T.Any:  #176 (line in Coconut source)
    """
    quadranceToOrigin :: Fractional a => Plucker a -> a
    -- the square of how far a line is from the origin
    """  #180 (line in Coconut source)
    _coconut_where_way_0, _coconut_where_moment_0 = _parts(v)  #182 (line in Coconut source)


    return dot(_coconut_where_moment_0, _coconut_where_moment_0) / dot(_coconut_where_way_0, _coconut_where_way_0)  #181 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(quadranceToOrigin)  #176 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def closestToOrigin(v: Plucker[T.Any]) -> V3[T.Any]:  #185 (line in Coconut source)
    """
    closestToOrigin :: Fractional a => Plucker a -> V3 a
    -- the point on a line that's closest to the origin
    """  #189 (line in Coconut source)
    _coconut_where_way_1, _coconut_where_moment_1 = _parts(v)  #191 (line in Coconut source)


    return _coconut_tail_call_of(normalizePoint)(_extended(cross(_coconut_where_moment_1, _coconut_where_way_1), dot(_coconut_where_way_1, _coconut_where_way_1)))  #190 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(closestToOrigin)  #185 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def isLine(v: Plucker[T.Any]) -> bool:  #194 (line in Coconut source)
    """
    isLine :: Epsilon a => Plucker a -> Bool
    -- whether v is close to being a line, for plucker3D's coordinates
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(nearZero)(dot(*_parts(v)))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isLine)  #194 (line in Coconut source)


__all__ = [  #202 (line in Coconut source)
    "Plucker",  #203 (line in Coconut source)
    "plucker",  #204 (line in Coconut source)
    "plucker3D",  #205 (line in Coconut source)
    "p01",  #206 (line in Coconut source)
    "p02",  #207 (line in Coconut source)
    "p03",  #208 (line in Coconut source)
    "p23",  #209 (line in Coconut source)
    "p31",  #210 (line in Coconut source)
    "p12",  #211 (line in Coconut source)
    "p10",  #212 (line in Coconut source)
    "p20",  #213 (line in Coconut source)
    "p30",  #214 (line in Coconut source)
    "p32",  #215 (line in Coconut source)
    "p13",  #216 (line in Coconut source)
    "p21",  #217 (line in Coconut source)
    "e01",  #218 (line in Coconut source)
    "e02",  #219 (line in Coconut source)
    "e03",  #220 (line in Coconut source)
    "e23",  #221 (line in Coconut source)
    "e31",  #222 (line in Coconut source)
    "e12",  #223 (line in Coconut source)
    "squaredError",  #224 (line in Coconut source)
    "isotropic",  #225 (line in Coconut source)
    "LinePass",  #226 (line in Coconut source)
    "passes",  #227 (line in Coconut source)
    "parallel",  #228 (line in Coconut source)
    "intersects",  #229 (line in Coconut source)
    "coincides",  #230 (line in Coconut source)
    "coincides_",  #231 (line in Coconut source)
    "quadranceToOrigin",  #232 (line in Coconut source)
    "closestToOrigin",  #233 (line in Coconut source)
    "isLine", "_coconut_op_U3e_U3c"]  #234 (line in Coconut source)
