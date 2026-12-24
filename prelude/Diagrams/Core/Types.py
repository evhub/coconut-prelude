#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x78149462

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Diagrams/Core/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.Core.Types (the diagrams-core package): diagrams, which are trees of
primitives, such as paths and pieces of text, with everything that's been
done to them.

x <> y puts x on top of y.

A diagram's leaves can be of any type that its backend can draw. A backend
is a Backend, with a method that makes something out of a tree of what's to
be drawn (see Diagrams.Backend.SVG).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)

from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Nothing  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #16 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #17 (line in Coconut source)
from prelude.Data.Maybe import listToMaybe  #17 (line in Coconut source)
from prelude.Data.Monoid.Deletable import Deletable  #18 (line in Coconut source)
from prelude.Data.Monoid.Deletable import deleteL  #18 (line in Coconut source)
from prelude.Data.Monoid.Deletable import deleteR  #18 (line in Coconut source)
from prelude.Data.Monoid.Deletable import toDeletable  #18 (line in Coconut source)
from prelude.Data.Monoid.Deletable import unDelete  #18 (line in Coconut source)
from prelude.Data.Tree import Tree  #19 (line in Coconut source)
from prelude.Data.Tree.DUAL import DUALTree  #20 (line in Coconut source)
from prelude.Data.Tree.DUAL import annot  #20 (line in Coconut source)
from prelude.Data.Tree.DUAL import applyD  #20 (line in Coconut source)
from prelude.Data.Tree.DUAL import applyUpost  #20 (line in Coconut source)
from prelude.Data.Tree.DUAL import applyUpre  #20 (line in Coconut source)
from prelude.Data.Tree.DUAL import empty  #20 (line in Coconut source)
from prelude.Data.Tree.DUAL import getU  #20 (line in Coconut source)
from prelude.Data.Tree.DUAL import leaf  #20 (line in Coconut source)
from prelude.Data.Tree.DUAL import leafU  #20 (line in Coconut source)
from prelude.Data.Tree.DUAL import mapU  #20 (line in Coconut source)
from prelude.Diagrams.Core.Envelope import Envelope  #21 (line in Coconut source)
from prelude.Diagrams.Core.Envelope import emptyEnvelope  #21 (line in Coconut source)
from prelude.Diagrams.Core.Envelope import pointEnvelope  #21 (line in Coconut source)
from prelude.Diagrams.Core.Names import Name  #22 (line in Coconut source)
from prelude.Diagrams.Core.Names import toName  #22 (line in Coconut source)
from prelude.Diagrams.Core.Points import origin  #23 (line in Coconut source)
from prelude.Diagrams.Core.Query import Query  #24 (line in Coconut source)
from prelude.Diagrams.Core.Style import Style  #25 (line in Coconut source)
from prelude.Diagrams.Core.Trace import Trace  #26 (line in Coconut source)
from prelude.Diagrams.Core.Trace import emptyTrace  #26 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Transformation  #27 (line in Coconut source)
from prelude.Diagrams.Core.Transform import identity  #27 (line in Coconut source)
from prelude.Diagrams.Core.Transform import papply  #27 (line in Coconut source)
from prelude.Diagrams.Core.Transform import translation  #27 (line in Coconut source)
from prelude.Linear.Affine import Point  #28 (line in Coconut source)


# annotations:


class _coconut_union_Annotation(_coconut.union_base):  #34 (line in Coconut source)
    """
    data Annotation
    -- which are for a whole diagram, rather than for what's in it, and so
    --  aren't part of its style
    """  #39 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    if TYPE_CHECKING:  #34 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Href], _coconut.typing.Type[OpacityGroup], _coconut.typing.Type[KeyVal]], ...]]'  #34 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Annotation]]'  #34 (line in Coconut source)
    else:  #34 (line in Coconut source)
        _coconut_union_variants = ('Href', 'OpacityGroup', 'KeyVal')  #34 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Annotation'))(_coconut_union_Annotation)  #34 (line in Coconut source)
class Href(_coconut_union_Annotation, _coconut.typing.NamedTuple("Href", [("url", 'str')]), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('url',)  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        url: str  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (url,) = _coconut.data_field_getters(1)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('url',))  #40 (line in Coconut source)
class OpacityGroup(_coconut_union_Annotation, _coconut.typing.NamedTuple("OpacityGroup", [("opacity", 'float')]), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('opacity',)  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        opacity: float  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (opacity,) = _coconut.data_field_getters(1)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('opacity',))  #41 (line in Coconut source)
class KeyVal(_coconut_union_Annotation, _coconut.typing.NamedTuple("KeyVal", [("key", 'str'), ("value", 'str')]), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('key', 'value')  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        key: str  #42 (line in Coconut source)
        value: str  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, value,) = _coconut.data_field_getters(2)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'value'))  #42 (line in Coconut source)


if TYPE_CHECKING:  #34 (line in Coconut source)
    Annotation = Href | OpacityGroup | KeyVal  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    _coconut_union_Annotation.__union_variants__ = (Href, OpacityGroup, KeyVal)  #34 (line in Coconut source)
    _coconut_union_Annotation.__union__ = _coconut_union_Annotation  #34 (line in Coconut source)
    Annotation = _coconut_union_Annotation  #34 (line in Coconut source)

@_coconut_tco  #45 (line in Coconut source)
def _changed(func: _coconut.typing.Callable[[T.Any], T.Any], x: Deletable[T.Any]) -> Deletable[T.Any]:  #45 (line in Coconut source)
    return _coconut_tail_call_of(x._replace)(value=func(x.value))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changed)  #45 (line in Coconut source)


class DownAnnots(_coconut.typing.NamedTuple("DownAnnots", [("transformation", 'Transformation'), ("style", 'Style'), ("name", 'Name')])):  #48 (line in Coconut source)
    """
    type DownAnnots v n
    -- what's done to everything in a diagram: transforming it, and then
    --  applying a style to it
    """  #53 (line in Coconut source)

    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('transformation', 'style', 'name')  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        transformation: Transformation  #48 (line in Coconut source)
        style: Style  #48 (line in Coconut source)
        name: Name  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (transformation, style, name,) = _coconut.data_field_getters(3)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    def __new__(cls, transformation: Transformation=identity, style: Style=Style(), name: Name=Name(())):  #48 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (transformation, style, name))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #48 (line in Coconut source)
        _field_defaults = {"transformation": __new__.__defaults__[0], "style": __new__.__defaults__[1], "name": __new__.__defaults__[2]}  #48 (line in Coconut source)

    def __mappend__(self, other: DownAnnots) -> DownAnnots:  #55 (line in Coconut source)
        return DownAnnots(  #55 (line in Coconut source)
            self.transformation.__mappend__(other.transformation),  #56 (line in Coconut source)
            self.style.__mappend__(other.style.__transform__(self.transformation)),  #57 (line in Coconut source)
            self.name.__mappend__(other.name))  #58 (line in Coconut source)


    @staticmethod  #61 (line in Coconut source)
    def __mempty__() -> DownAnnots:  #62 (line in Coconut source)
        return DownAnnots()  #62 (line in Coconut source)


    @_coconut_tco  #64 (line in Coconut source)
    def __act__(self, ups: UpAnnots) -> UpAnnots:  #64 (line in Coconut source)
        t = self.transformation  #65 (line in Coconut source)
        moved = ups if t == identity else UpAnnots(  #66 (line in Coconut source)
            _changed(lambda e: e.__transform__(t), ups.envelope),  #67 (line in Coconut source)
            _changed(lambda e: e.__transform__(t), ups.trace),  #68 (line in Coconut source)
            _changed(lambda e: e.__transform__(t), ups.names),  #69 (line in Coconut source)
            ups.query.__transform__(t))  #70 (line in Coconut source)
        if self.name.parts:  #72 (line in Coconut source)
            return _coconut_tail_call_of(moved._replace)(names=_changed(lambda m: m.__qualify__(self.name), moved.names))  #72 (line in Coconut source)
        return moved  #72 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('transformation', 'style', 'name'))  #72 (line in Coconut source)

def _down(done: T.Any) -> DownAnnots:  #75 (line in Coconut source)
    """What's gone down to somewhere in a tree, where that might be nothing."""  #76 (line in Coconut source)
    return done if (isinstance)(done, DownAnnots) else DownAnnots()  #77 (line in Coconut source)


# subdiagrams:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_down)  #75 (line in Coconut source)


class Subdiagram(_coconut.typing.NamedTuple("Subdiagram", [("diagram", 'QDiagram'), ("done", 'DownAnnots')])):  #83 (line in Coconut source)
    """
    data Subdiagram b v n m
    -- a diagram that's part of another one, with what's been done to it there
    """  #87 (line in Coconut source)

    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ('diagram', 'done')  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        diagram: QDiagram  #83 (line in Coconut source)
        done: DownAnnots  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (diagram, done,) = _coconut.data_field_getters(2)  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)
    def __new__(cls, diagram: QDiagram, done: DownAnnots=DownAnnots()):  #83 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (diagram, done))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #83 (line in Coconut source)
        _field_defaults = {"done": __new__.__defaults__[0]}  #83 (line in Coconut source)

    @_coconut_tco  #89 (line in Coconut source)
    def __transform__(self, t: Transformation) -> Subdiagram:  #89 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(done=DownAnnots(t).__mappend__(self.done))  #90 (line in Coconut source)


    @_coconut_tco  #92 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Subdiagram:  #92 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(diagram=self.diagram.__fmap__(func))  #92 (line in Coconut source)


    @_coconut_tco  #94 (line in Coconut source)
    def __getEnvelope__(self) -> Envelope:  #94 (line in Coconut source)
        return _coconut_tail_call_of(self.diagram.__getEnvelope__().__transform__)(self.done.transformation)  #94 (line in Coconut source)


    @_coconut_tco  #96 (line in Coconut source)
    def __getTrace__(self) -> Trace:  #96 (line in Coconut source)
        return _coconut_tail_call_of(self.diagram.__getTrace__().__transform__)(self.done.transformation)  #96 (line in Coconut source)


    def __repr__(self) -> str:  #98 (line in Coconut source)
        return f"<subdiagram at {location(self)!r}>"  #98 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('diagram', 'done'))  #98 (line in Coconut source)

def mkSubdiagram(d: QDiagram) -> Subdiagram:  #101 (line in Coconut source)
    """
    mkSubdiagram :: QDiagram b v n m -> Subdiagram b v n m
    """  #104 (line in Coconut source)
    return Subdiagram(d)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkSubdiagram)  #101 (line in Coconut source)


def subPoint(p: Point) -> Subdiagram:  #108 (line in Coconut source)
    """
    subPoint :: Point v n -> Subdiagram b v n m
    -- one that's only a point
    """  #112 (line in Coconut source)
    return Subdiagram(pointDiagram(origin), DownAnnots(translation(p.unP)))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subPoint)  #108 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def location(sub: Subdiagram) -> Point:  #116 (line in Coconut source)
    """
    location :: Subdiagram b v n m -> Point v n
    -- where its origin is
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(papply)(sub.done.transformation, origin)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(location)  #116 (line in Coconut source)


def getSub(sub: Subdiagram) -> QDiagram:  #124 (line in Coconut source)
    """
    getSub :: Subdiagram b v n m -> QDiagram b v n m
    -- as it is inside of the other diagram
    """  #128 (line in Coconut source)
    return QDiagram(applyD(sub.done, sub.diagram.tree))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSub)  #124 (line in Coconut source)


def rawSub(sub: Subdiagram) -> QDiagram:  #132 (line in Coconut source)
    """
    rawSub :: Subdiagram b v n m -> QDiagram b v n m
    -- as it was
    """  #136 (line in Coconut source)
    return sub.diagram  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rawSub)  #132 (line in Coconut source)


class SubMap(_coconut.typing.NamedTuple("SubMap", [("subs", 'T.Mapping[Name, T.List[Subdiagram]]')])):  #140 (line in Coconut source)
    """
    newtype SubMap b v n m = SubMap (Map Name [Subdiagram b v n m])
    """  #143 (line in Coconut source)

    __slots__ = ()  #140 (line in Coconut source)
    _coconut_is_data = True  #140 (line in Coconut source)
    __match_args__ = ('subs',)  #140 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #140 (line in Coconut source)
    def __eq__(self, other):  #140 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #140 (line in Coconut source)
    def __hash__(self):  #140 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #140 (line in Coconut source)
    if not TYPE_CHECKING:  #140 (line in Coconut source)
        subs: T.Mapping[Name, T.List[Subdiagram]]  #140 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #140 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #140 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #140 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #140 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #140 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (subs,) = _coconut.data_field_getters(1)  #140 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #140 (line in Coconut source)
    def __new__(cls, subs: T.Mapping[Name, T.List[Subdiagram]]=frozendict()):  #140 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (subs,))  #140 (line in Coconut source)
    if not TYPE_CHECKING:  #140 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #140 (line in Coconut source)
        _field_defaults = {"subs": __new__.__defaults__[0]}  #140 (line in Coconut source)

    if TYPE_CHECKING:  #145 (line in Coconut source)
        def __mappend__(self, other: SubMap) -> SubMap:  #145 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #145 (line in Coconut source)
                if _coconut.isinstance(self, _coconut.unhandled_data_type(SubMap, 1)[0] or SubMap):  #145 (line in Coconut source)
                    if _coconut.isinstance(other, _coconut.unhandled_data_type(SubMap, 1)[0] or SubMap):  #145 (line in Coconut source)
                        pass  #145 (line in Coconut source)
                    else:  #145 (line in Coconut source)
                        _coconut.match_must_be_total(other)  #145 (line in Coconut source)
                else:  #145 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #145 (line in Coconut source)
            _coconut_case_fields_0 = _coconut_match_fields(None, SubMap, 'SubMap', 1)  # type: _coconut_matched_fields  #147 (line in Coconut source)
            _coconut_case_fields_1 = _coconut_match_fields(None, SubMap, 'SubMap', 1)  # type: _coconut_matched_fields  #148 (line in Coconut source)
            _coconut_case_fields_2 = _coconut_match_fields(None, SubMap, 'SubMap', 1)  # type: _coconut_matched_fields  #149 (line in Coconut source)
            if _coconut.isinstance(other, SubMap):  #147 (line in Coconut source)
                _coconut_case_ys_0 = _coconut.fields_of(SubMap)(other)[0]  #147 (line in Coconut source)
                if not _coconut_case_ys_0:  #147 (line in Coconut source)
                    return self  #147 (line in Coconut source)
            if _coconut.isinstance(self, SubMap):  #148 (line in Coconut source)
                _coconut_case_xs_0 = _coconut.fields_of(SubMap)(self)[0]  #148 (line in Coconut source)
                if not _coconut_case_xs_0:  #148 (line in Coconut source)
                    return other  #148 (line in Coconut source)
            if _coconut.isinstance(self, SubMap) and _coconut.isinstance(other, SubMap):  #149 (line in Coconut source)
                _coconut_case_xs_1 = _coconut_case_ys_1 = _coconut_sentinel  #149 (line in Coconut source)
                return SubMap(frozendict({**_coconut_case_xs_1, **{name: _coconut_case_xs_1.get(name, []) + subs for name, subs in _coconut_case_ys_1.items()}}))  #150 (line in Coconut source)

            raise _coconut.NotImplementedError  #145 (line in Coconut source)
    else:  #145 (line in Coconut source)
        @_coconut_match_params('0 self, other', {"other": 'SubMap', "return": 'SubMap'}, classdict=_coconut.locals())  #145 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #145 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #145 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #145 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #145 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #145 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #145 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #145 (line in Coconut source)
            if not _coconut_match_check_0:  #147 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #147 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #147 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #147 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, SubMap):  #147 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, SubMap, 'SubMap', 1)  # type: _coconut_matched_fields  #147 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #147 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut_match_temp_1[0]  #147 (line in Coconut source)
                            if not _coconut_match_kwargs:  #147 (line in Coconut source)
                                _coconut_match_check_0 = True  #147 (line in Coconut source)
                if _coconut_match_check_0:  #147 (line in Coconut source)
                    self = _coconut_match_set_name_self  #147 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #147 (line in Coconut source)
                    if not ys:  #147 (line in Coconut source)

                        return self  #147 (line in Coconut source)
                    else:  #147 (line in Coconut source)
                        _coconut_match_check_0 = False  #147 (line in Coconut source)

            if not _coconut_match_check_0:  #148 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #148 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #148 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #148 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #148 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, SubMap):  #148 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_2, SubMap, 'SubMap', 1)  # type: _coconut_matched_fields  #148 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_3  #148 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #148 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_4[0]  #148 (line in Coconut source)
                            if not _coconut_match_kwargs:  #148 (line in Coconut source)
                                _coconut_match_check_0 = True  #148 (line in Coconut source)
                if _coconut_match_check_0:  #148 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #148 (line in Coconut source)
                    other = _coconut_match_set_name_other  #148 (line in Coconut source)
                    if not xs:  #148 (line in Coconut source)

                        return other  #148 (line in Coconut source)
                    else:  #148 (line in Coconut source)
                        _coconut_match_check_0 = False  #148 (line in Coconut source)

            if not _coconut_match_check_0:  #149 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #149 (line in Coconut source)
                if _coconut_match_args_len == 2:  #149 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #149 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #149 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_5, SubMap)) and (_coconut.isinstance(_coconut_match_temp_6, SubMap)):  #149 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_5, SubMap, 'SubMap', 1)  # type: _coconut_matched_fields  #149 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, SubMap, 'SubMap', 1)  # type: _coconut_matched_fields  #149 (line in Coconut source)
                        if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_8 is not None):  #149 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_7[0]  #149 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut_match_temp_8[0]  #149 (line in Coconut source)
                            if not _coconut_match_kwargs:  #149 (line in Coconut source)
                                _coconut_match_check_0 = True  #149 (line in Coconut source)
                if _coconut_match_check_0:  #149 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #149 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #149 (line in Coconut source)

                    return SubMap(frozendict({**xs, **{name: xs.get(name, []) + subs for name, subs in ys.items()}}))  #150 (line in Coconut source)


            if _coconut_match_check_0 is False:  #145 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__:', _coconut_match_args, _coconut_match_kwargs)  #145 (line in Coconut source)




    @staticmethod  #152 (line in Coconut source)
    def __mempty__() -> SubMap:  #153 (line in Coconut source)
        return SubMap()  #153 (line in Coconut source)


    def __transform__(self, t: Transformation) -> SubMap:  #155 (line in Coconut source)
        return SubMap(frozendict({name: [sub.__transform__(t) for sub in subs] for name, subs in self.subs.items()}))  #156 (line in Coconut source)


    def __qualify__(self, name: Name) -> SubMap:  #158 (line in Coconut source)
        return SubMap(frozendict({name.__mappend__(inner): subs for inner, subs in self.subs.items()}))  #159 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> SubMap:  #161 (line in Coconut source)
        return SubMap(frozendict({name: [sub.__fmap__(func) for sub in subs] for name, subs in self.subs.items()}))  #162 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('subs',))  #162 (line in Coconut source)

def fromNames(subs: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, Subdiagram])]) -> SubMap:  #165 (line in Coconut source)
    """
    fromNames :: IsName a => [(a, Subdiagram b v n m)] -> SubMap b v n m
    """  #168 (line in Coconut source)
    return SubMap(frozendict(collectby(_coconut.operator.itemgetter((0)), ((toName(name), sub) for name, sub in subs), value_func=_coconut.operator.itemgetter((1)))))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromNames)  #165 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def rememberAs(name: T.Any, d: QDiagram, subs: SubMap) -> SubMap:  #172 (line in Coconut source)
    """
    rememberAs :: IsName a => a -> QDiagram b v n m -> SubMap b v n m -> SubMap b v n m
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(fromNames([(name, mkSubdiagram(d)),]).__mappend__)(subs)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rememberAs)  #172 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def lookupSub(name: T.Any, subs: SubMap) -> Maybe[T.List[Subdiagram]]:  #179 (line in Coconut source)
    """
    lookupSub :: IsName nm => nm -> SubMap b v n m -> Maybe [Subdiagram b v n m]
    -- those with that name, or if there are none, with one that ends with it
    """  #183 (line in Coconut source)
    parts = toName(name).parts  #184 (line in Coconut source)
    found = ([  #185 (line in Coconut source)
        sub for (inner,), found in subs.subs.items() if inner[len(inner) - len(parts):] == parts for sub in found] if  #186 (line in Coconut source)
        (__coconut_none_coalesce_0__ := subs.subs.get(Name(parts))) is None else __coconut_none_coalesce_0__)  #185 (line in Coconut source)
    if found:  #188 (line in Coconut source)
        return _coconut_tail_call_of(Just)(found)  #188 (line in Coconut source)
    return nothing  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupSub)  #179 (line in Coconut source)


class UpAnnots(_coconut.typing.NamedTuple("UpAnnots", [("envelope", 'Deletable[Envelope]'), ("trace", 'Deletable[Trace]'), ("names", 'Deletable[T.Any]'), ("query", 'Query[T.Any]')])):  #191 (line in Coconut source)
    """
    type UpAnnots b v n m
    -- what's known about a whole diagram
    """  #200 (line in Coconut source)

    __slots__ = ()  #191 (line in Coconut source)
    _coconut_is_data = True  #191 (line in Coconut source)
    __match_args__ = ('envelope', 'trace', 'names', 'query')  #191 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #191 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #191 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #191 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #191 (line in Coconut source)
    def __eq__(self, other):  #191 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #191 (line in Coconut source)
    def __hash__(self):  #191 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #191 (line in Coconut source)
    if not TYPE_CHECKING:  #191 (line in Coconut source)
        envelope: Deletable[Envelope]  #191 (line in Coconut source)
        trace: Deletable[Trace]  #191 (line in Coconut source)
        names: Deletable[T.Any]  #191 (line in Coconut source)
        query: Query[T.Any]  #191 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #191 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #191 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #191 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #191 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #191 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (envelope, trace, names, query,) = _coconut.data_field_getters(4)  #191 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #191 (line in Coconut source)
    def __new__(cls,  #191 (line in Coconut source)
        envelope: Deletable[Envelope]=Deletable(0, emptyEnvelope, 0),  #192 (line in Coconut source)
        trace: Deletable[Trace]=Deletable(0, emptyTrace, 0),  #193 (line in Coconut source)
        names: Deletable[T.Any]=Deletable(0, SubMap(), 0),  #194 (line in Coconut source)
        query: Query[T.Any]=Query.__mempty__()):  #195 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (envelope, trace, names, query))  #191 (line in Coconut source)
    if not TYPE_CHECKING:  #191 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #191 (line in Coconut source)
        _field_defaults = {"envelope": __new__.__defaults__[0], "trace": __new__.__defaults__[1], "names": __new__.__defaults__[2], "query": __new__.__defaults__[3]}  #191 (line in Coconut source)

    def __mappend__(self, other: UpAnnots) -> UpAnnots:  #202 (line in Coconut source)
        return UpAnnots(  #202 (line in Coconut source)
            self.envelope.__mappend__(other.envelope),  #203 (line in Coconut source)
            self.trace.__mappend__(other.trace),  #204 (line in Coconut source)
            self.names.__mappend__(other.names),  #205 (line in Coconut source)
            self.query.__mappend__(other.query))  #206 (line in Coconut source)


# diagrams:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('envelope', 'trace', 'names', 'query'))  #202 (line in Coconut source)

class DelayedLeaf(_coconut.typing.NamedTuple("DelayedLeaf", [("make", '_coconut.typing.Callable[[DownAnnots, float, float], QDiagram]')])):  #213 (line in Coconut source)
    """
    data QDiaLeaf b v n m = PrimLeaf (Prim b v n) | DelayedLeaf (DownAnnots v n -> n -> n -> QDiagram b v n m)
    -- a leaf that's only made when the diagram is drawn, from what's been done
    --  to it, and the sizes of a global and a normalized unit. What it makes
    --  should already be transformed. (Any other leaf is a primitive.)
    """  #219 (line in Coconut source)


    __slots__ = ()  #213 (line in Coconut source)
    _coconut_is_data = True  #213 (line in Coconut source)
    __match_args__ = ('make',)  #213 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #213 (line in Coconut source)
    def __eq__(self, other):  #213 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #213 (line in Coconut source)
    def __hash__(self):  #213 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #213 (line in Coconut source)
    if not TYPE_CHECKING:  #213 (line in Coconut source)
        make: _coconut.typing.Callable[[DownAnnots, float, float], QDiagram]  #213 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #213 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #213 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #213 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #213 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #213 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (make,) = _coconut.data_field_getters(1)  #213 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #213 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('make',))  #213 (line in Coconut source)

class QDiagram(_coconut.typing.NamedTuple("QDiagram", [("tree", 'DUALTree[DownAnnots, UpAnnots, Annotation, T.Any]')])):  #222 (line in Coconut source)
    """
    newtype QDiagram b v n m = QD (DUALTree (DownAnnots v n) (UpAnnots b v n m) Annotation (QDiaLeaf b v n m))
    """  #225 (line in Coconut source)

    __slots__ = ()  #222 (line in Coconut source)
    _coconut_is_data = True  #222 (line in Coconut source)
    __match_args__ = ('tree',)  #222 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #222 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #222 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #222 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #222 (line in Coconut source)
    def __eq__(self, other):  #222 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #222 (line in Coconut source)
    def __hash__(self):  #222 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #222 (line in Coconut source)
    if not TYPE_CHECKING:  #222 (line in Coconut source)
        tree: DUALTree[DownAnnots, UpAnnots, Annotation, T.Any]  #222 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #222 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #222 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #222 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #222 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tree,) = _coconut.data_field_getters(1)  #222 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #222 (line in Coconut source)

    def __mappend__(self, other: QDiagram) -> QDiagram:  #227 (line in Coconut source)
        return QDiagram(other.tree.__mappend__(self.tree))  #227 (line in Coconut source)


    @staticmethod  #229 (line in Coconut source)
    def __mempty__() -> QDiagram:  #230 (line in Coconut source)
        return QDiagram(empty)  #230 (line in Coconut source)


    if TYPE_CHECKING:  #232 (line in Coconut source)
        def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> QDiagram:  #232 (line in Coconut source)

            @_coconut_tco  #233 (line in Coconut source)
            def _coconut_lambda_0(ups: UpAnnots):  #233 (line in Coconut source)
                return _coconut_tail_call_of(ups._replace)(names=_changed(lambda m: m.__fmap__(func), ups.names), query=ups.query.__fmap__(func))  #233 (line in Coconut source)
            if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"UpAnnots": lambda: UpAnnots})  #236 (line in Coconut source)



            _coconut_where_change_ups_0 = _coconut_lambda_0  #236 (line in Coconut source)
            _coconut_where_change_leaf_0 = lambda x: (  #239 (line in Coconut source)
                DelayedLeaf(lambda done, g, n: x.make(done, g, n).__fmap__(func)) if (isinstance)(x, DelayedLeaf) else x)  #240 (line in Coconut source)

            return QDiagram(mapU(_coconut_where_change_ups_0, self.tree).__fmap__(_coconut_where_change_leaf_0))  #235 (line in Coconut source)

    else:  #232 (line in Coconut source)
        @_coconut_match_params('0 self, func', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'QDiagram'}, classdict=_coconut.locals())  #232 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #232 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #232 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #232 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #232 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #232 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #232 (line in Coconut source)
            if not _coconut_match_check_1:  #234 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #234 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #234 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #234 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_9  #234 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_10  #234 (line in Coconut source)
                    if not _coconut_match_kwargs:  #234 (line in Coconut source)
                        _coconut_match_check_1 = True  #234 (line in Coconut source)
                if _coconut_match_check_1:  #234 (line in Coconut source)
                    self = _coconut_match_set_name_self  #234 (line in Coconut source)
                    func = _coconut_match_set_name_func  #234 (line in Coconut source)

                    @_coconut_tco  #235 (line in Coconut source)
                    def _coconut_lambda_0(ups: UpAnnots):  #235 (line in Coconut source)
                        return _coconut_tail_call_of(ups._replace)(names=_changed(lambda m: m.__fmap__(func), ups.names), query=ups.query.__fmap__(func))  #235 (line in Coconut source)
                    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"UpAnnots": lambda: UpAnnots})  #236 (line in Coconut source)



                    _coconut_where_change_ups_0 = _coconut_lambda_0  #236 (line in Coconut source)
                    _coconut_where_change_leaf_0 = lambda x: (  #239 (line in Coconut source)
                        DelayedLeaf(lambda done, g, n: x.make(done, g, n).__fmap__(func)) if (isinstance)(x, DelayedLeaf) else x)  #240 (line in Coconut source)

                    return QDiagram(mapU(_coconut_where_change_ups_0, self.tree).__fmap__(_coconut_where_change_leaf_0))  #235 (line in Coconut source)


            if _coconut_match_check_1 is False:  #232 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__:', _coconut_match_args, _coconut_match_kwargs)  #232 (line in Coconut source)




    def __transform__(self, t: Transformation) -> QDiagram:  #235 (line in Coconut source)
        return QDiagram(applyD(DownAnnots(t), self.tree))  #243 (line in Coconut source)


    def __applyStyle__(self, style: Style) -> QDiagram:  #245 (line in Coconut source)
        return QDiagram(applyD(DownAnnots(style=style), self.tree))  #245 (line in Coconut source)


    def __qualify__(self, name: Name) -> QDiagram:  #247 (line in Coconut source)
        return QDiagram(applyD(DownAnnots(name=name), self.tree))  #247 (line in Coconut source)


    @_coconut_tco  #249 (line in Coconut source)
    def __getEnvelope__(self) -> Envelope:  #249 (line in Coconut source)
        return _coconut_tail_call_of(unDelete)(_ups(self).envelope)  #249 (line in Coconut source)


    @_coconut_tco  #251 (line in Coconut source)
    def __getTrace__(self) -> Trace:  #251 (line in Coconut source)
        return _coconut_tail_call_of(unDelete)(_ups(self).trace)  #251 (line in Coconut source)


    def __repr__(self) -> str:  #253 (line in Coconut source)
        return "<diagram>"  #253 (line in Coconut source)


#: type Diagram b = QDiagram b (V b) (N b) Any

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tree',))  #253 (line in Coconut source)

if TYPE_CHECKING:  #257 (line in Coconut source)
    Diagram = _coconut.TypeAliasType("Diagram", 'QDiagram')  # type: _coconut.typing.TypeAlias  #257 (line in Coconut source)
else:  #257 (line in Coconut source)
    Diagram = _coconut_type_alias('Diagram', 'QDiagram', _coconut.globals())  #257 (line in Coconut source)



_no_ups = UpAnnots()  #260 (line in Coconut source)


def _ups(d: QDiagram) -> UpAnnots:  #263 (line in Coconut source)
    _coconut_case_match_to_0 = getU(d.tree)  #264 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #265 (line in Coconut source)
    if TYPE_CHECKING:  #265 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #265 (line in Coconut source)
        _coconut_match_set_name_ups = _coconut_sentinel  #265 (line in Coconut source)
        ups = _coconut_sentinel  #265 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #265 (line in Coconut source)
        _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #265 (line in Coconut source)
        if _coconut_match_temp_11 is not None:  #265 (line in Coconut source)
            _coconut_match_set_name_ups = _coconut_match_temp_11[0]  #265 (line in Coconut source)
            _coconut_case_match_check_0 = True  #265 (line in Coconut source)
    if _coconut_case_match_check_0:  #265 (line in Coconut source)
        ups = _coconut_match_set_name_ups  #265 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #265 (line in Coconut source)
        return ups  #266 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #267 (line in Coconut source)
        if TYPE_CHECKING:  #267 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #267 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #267 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #267 (line in Coconut source)
            if _coconut_match_temp_12 is not None:  #267 (line in Coconut source)
                _coconut_case_match_check_0 = True  #267 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #267 (line in Coconut source)
            return _no_ups  #268 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #264 (line in Coconut source)
        if TYPE_CHECKING:  #264 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #264 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #264 (line in Coconut source)
                _coconut.match_already_handled()  #264 (line in Coconut source)
            else:  #264 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #264 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #264 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ups)  #263 (line in Coconut source)


def _with_ups(ups: UpAnnots, d: QDiagram) -> QDiagram:  #271 (line in Coconut source)
    return QDiagram(applyUpre(ups, d.tree))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_ups)  #271 (line in Coconut source)


def mkQD(  #274 (line in Coconut source)
    prim: T.Any,  #275 (line in Coconut source)
    e: Envelope,  #276 (line in Coconut source)
    t: Trace=emptyTrace,  #277 (line in Coconut source)
    subs: SubMap=SubMap(),  #278 (line in Coconut source)
    q: Query[T.Any]=Query.__mempty__(),  #279 (line in Coconut source)
    ) -> QDiagram:  #280 (line in Coconut source)
    """
    mkQD :: Prim b v n -> Envelope v n -> Trace v n -> SubMap b v n m -> Query v n m -> QDiagram b v n m
    -- a diagram that's one primitive (or a DelayedLeaf)
    """  #284 (line in Coconut source)
    return QDiagram(leaf(UpAnnots(toDeletable(e), toDeletable(t), toDeletable(subs), q), prim))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkQD)  #274 (line in Coconut source)


def pointDiagram(p: Point) -> QDiagram:  #288 (line in Coconut source)
    """
    pointDiagram :: Point v n -> QDiagram b v n m
    -- an empty one, whose envelope is a point
    """  #292 (line in Coconut source)
    return QDiagram(leafU(UpAnnots(toDeletable(pointEnvelope(p)))))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pointDiagram)  #288 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def atop(x: QDiagram, y: QDiagram) -> QDiagram:  #296 (line in Coconut source)
    """
    atop :: QDiagram b v n m -> QDiagram b v n m -> QDiagram b v n m
    -- x on top of y
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(x.__mappend__)(y)  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atop)  #296 (line in Coconut source)


def applyAnnotation(annotation: Annotation, d: QDiagram) -> QDiagram:  #304 (line in Coconut source)
    """
    applyAnnotation :: Annotation -> QDiagram b v n m -> QDiagram b v n m
    """  #307 (line in Coconut source)
    return QDiagram(annot(annotation, d.tree))  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyAnnotation)  #304 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def href(url: str, d: QDiagram) -> QDiagram:  #311 (line in Coconut source)
    """
    href :: String -> QDiagram b v n m -> QDiagram b v n m
    -- makes a diagram a link
    """  #315 (line in Coconut source)
    return _coconut_tail_call_of(applyAnnotation)(Href(url), d)  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(href)  #311 (line in Coconut source)


@_coconut_tco  #319 (line in Coconut source)
def opacityGroup(opacity: float, d: QDiagram) -> QDiagram:  #319 (line in Coconut source)
    """
    opacityGroup :: Double -> QDiagram b v n m -> QDiagram b v n m
    -- makes a whole diagram transparent, so that its parts can't be seen
    --  through each other
    """  #324 (line in Coconut source)
    return _coconut_tail_call_of(applyAnnotation)(OpacityGroup(opacity), d)  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(opacityGroup)  #319 (line in Coconut source)


groupOpacity = opacityGroup  #328 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def keyVal(pair: (_coconut.typing.Tuple[str, str]), d: QDiagram) -> QDiagram:  #331 (line in Coconut source)
    """
    keyVal :: (String, String) -> QDiagram b v n m -> QDiagram b v n m
    -- for a backend that knows what to do with it: SVG's makes it an attribute
    --  of a group
    """  #336 (line in Coconut source)
    return _coconut_tail_call_of(applyAnnotation)(KeyVal(*pair), d)  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyVal)  #331 (line in Coconut source)


def setEnvelope(e: Envelope, d: QDiagram) -> QDiagram:  #340 (line in Coconut source)
    """
    setEnvelope :: Envelope v n -> QDiagram b v n m -> QDiagram b v n m
    """  #343 (line in Coconut source)
    return QDiagram(  #344 (line in Coconut source)
        (applyUpre)(UpAnnots(toDeletable(e)),  #348 (line in Coconut source)
        (applyUpre)(UpAnnots(deleteL),  #347 (line in Coconut source)
        (applyUpost)(UpAnnots(deleteR),  #346 (line in Coconut source)
        d.tree))))  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setEnvelope)  #340 (line in Coconut source)


def setTrace(t: Trace, d: QDiagram) -> QDiagram:  #352 (line in Coconut source)
    """
    setTrace :: Trace v n -> QDiagram b v n m -> QDiagram b v n m
    """  #355 (line in Coconut source)
    return QDiagram(  #356 (line in Coconut source)
        (applyUpre)(UpAnnots(trace=toDeletable(t)),  #360 (line in Coconut source)
        (applyUpre)(UpAnnots(trace=deleteL),  #359 (line in Coconut source)
        (applyUpost)(UpAnnots(trace=deleteR),  #358 (line in Coconut source)
        d.tree))))  #357 (line in Coconut source)


#: envelope :: Lens' (QDiagram b v n m) (Envelope v n)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(setTrace)  #352 (line in Coconut source)


envelope = lens(lambda d: d.__getEnvelope__(), lambda d, e: setEnvelope(e, d))  #365 (line in Coconut source)


#: trace :: Lens' (QDiagram b v n m) (Trace v n)
trace = lens(lambda d: d.__getTrace__(), lambda d, t: setTrace(t, d))  #369 (line in Coconut source)


def _sub_map(d: QDiagram) -> SubMap:  #372 (line in Coconut source)
# (deleteL and deleteR hold a mempty whose type isn't known yet)
    subs = unDelete(_ups(d).names)  #374 (line in Coconut source)
    return subs if (isinstance)(subs, SubMap) else SubMap()  #375 (line in Coconut source)


#: subMap :: Lens' (QDiagram b v n m) (SubMap b v n m)
#: -- setting it adds to the names that there are
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sub_map)  #372 (line in Coconut source)


subMap = lens(_sub_map, lambda d, subs: _with_ups(UpAnnots(names=toDeletable(subs)), d))  #380 (line in Coconut source)


def names(d: QDiagram) -> T.List[(_coconut.typing.Tuple[Name, T.List[Point]])]:  #383 (line in Coconut source)
    """
    names :: QDiagram b v n m -> [(Name, [Point v n])]
    -- and where they are
    """  #387 (line in Coconut source)
    return [(name, [location(sub) for sub in subs]) for name, subs in _sub_map(d).subs.items()]  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(names)  #383 (line in Coconut source)


@_coconut_tco  #391 (line in Coconut source)
def nameSub(func: _coconut.typing.Callable[[QDiagram], Subdiagram], name: T.Any, d: QDiagram) -> QDiagram:  #391 (line in Coconut source)
    """
    nameSub :: IsName nm => (QDiagram b v n m -> Subdiagram b v n m) -> nm -> QDiagram b v n m -> QDiagram b v n m
    -- names what func makes of a diagram
    """  #395 (line in Coconut source)
    return _coconut_tail_call_of(_with_ups)(UpAnnots(names=toDeletable(fromNames([(name, func(d)),]))), d)  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nameSub)  #391 (line in Coconut source)


@_coconut_tco  #399 (line in Coconut source)
def lookupName(name: T.Any, d: QDiagram) -> Maybe[Subdiagram]:  #399 (line in Coconut source)
    """
    lookupName :: IsName nm => nm -> QDiagram b v n m -> Maybe (Subdiagram b v n m)
    """  #402 (line in Coconut source)
    return _coconut_tail_call_of(lookupSub(name, _sub_map(d)).__bind__)(listToMaybe)  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupName)  #399 (line in Coconut source)


@_coconut_tco  #406 (line in Coconut source)
def withName(name: T.Any, func: _coconut.typing.Callable[[Subdiagram, QDiagram], QDiagram], d: QDiagram) -> QDiagram:  #406 (line in Coconut source)
    """
    withName
        :: IsName nm
        => nm -> (Subdiagram b v n m -> QDiagram b v n m -> QDiagram b v n m) -> QDiagram b v n m -> QDiagram b v n m
    -- does something with a subdiagram that has a name, if there is one
    """  #412 (line in Coconut source)
    _coconut_case_match_to_1 = lookupName(name, d)  #413 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #414 (line in Coconut source)
    if TYPE_CHECKING:  #414 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #414 (line in Coconut source)
        _coconut_match_set_name_sub = _coconut_sentinel  #414 (line in Coconut source)
        sub = _coconut_sentinel  #414 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #414 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #414 (line in Coconut source)
        if _coconut_match_temp_13 is not None:  #414 (line in Coconut source)
            _coconut_match_set_name_sub = _coconut_match_temp_13[0]  #414 (line in Coconut source)
            _coconut_case_match_check_1 = True  #414 (line in Coconut source)
    if _coconut_case_match_check_1:  #414 (line in Coconut source)
        sub = _coconut_match_set_name_sub  #414 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #414 (line in Coconut source)
        return _coconut_tail_call_of(func)(sub, d)  #415 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #416 (line in Coconut source)
        if TYPE_CHECKING:  #416 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #416 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #416 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #416 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #416 (line in Coconut source)
                _coconut_case_match_check_1 = True  #416 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #416 (line in Coconut source)
            return d  #417 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #413 (line in Coconut source)
        if TYPE_CHECKING:  #413 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #413 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #413 (line in Coconut source)
                _coconut.match_already_handled()  #413 (line in Coconut source)
            else:  #413 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #413 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #413 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(withName)  #406 (line in Coconut source)


@_coconut_tco  #420 (line in Coconut source)
def withNameAll(name: T.Any, func: _coconut.typing.Callable[[T.List[Subdiagram], QDiagram], QDiagram], d: QDiagram) -> QDiagram:  #420 (line in Coconut source)
    """
    withNameAll
        :: IsName nm
        => nm -> ([Subdiagram b v n m] -> QDiagram b v n m -> QDiagram b v n m) -> QDiagram b v n m -> QDiagram b v n m
    """  #425 (line in Coconut source)
    _coconut_case_match_to_2 = lookupSub(name, _sub_map(d))  #426 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #427 (line in Coconut source)
    if TYPE_CHECKING:  #427 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #427 (line in Coconut source)
        _coconut_match_set_name_subs = _coconut_sentinel  #427 (line in Coconut source)
        subs = _coconut_sentinel  #427 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just):  #427 (line in Coconut source)
        _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #427 (line in Coconut source)
        if _coconut_match_temp_15 is not None:  #427 (line in Coconut source)
            _coconut_match_set_name_subs = _coconut_match_temp_15[0]  #427 (line in Coconut source)
            _coconut_case_match_check_2 = True  #427 (line in Coconut source)
    if _coconut_case_match_check_2:  #427 (line in Coconut source)
        subs = _coconut_match_set_name_subs  #427 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #427 (line in Coconut source)
        return _coconut_tail_call_of(func)(subs, d)  #428 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #429 (line in Coconut source)
        if TYPE_CHECKING:  #429 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #429 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing):  #429 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #429 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #429 (line in Coconut source)
                _coconut_case_match_check_2 = True  #429 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #429 (line in Coconut source)
            return _coconut_tail_call_of(func)([], d)  #430 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #426 (line in Coconut source)
        if TYPE_CHECKING:  #426 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #426 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #426 (line in Coconut source)
                _coconut.match_already_handled()  #426 (line in Coconut source)
            else:  #426 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #426 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #426 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(withNameAll)  #420 (line in Coconut source)


@_coconut_tco  #433 (line in Coconut source)
def withNames(names: _coconut.typing.Iterable[T.Any], func: _coconut.typing.Callable[[T.List[Subdiagram], QDiagram], QDiagram], d: QDiagram) -> QDiagram:  #433 (line in Coconut source)
    """
    withNames
        :: IsName nm
        => [nm] -> ([Subdiagram b v n m] -> QDiagram b v n m -> QDiagram b v n m) -> QDiagram b v n m -> QDiagram b v n m
    -- with one for each of the names, if there are
    """  #439 (line in Coconut source)
    found = [lookupName(name, d) for name in names]  #440 (line in Coconut source)
    subs = list(catMaybes(found))  #441 (line in Coconut source)
    if len(subs) == len(found):  #442 (line in Coconut source)
        return _coconut_tail_call_of(func)(subs, d)  #442 (line in Coconut source)
    return d  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withNames)  #433 (line in Coconut source)


def localize(d: QDiagram) -> QDiagram:  #445 (line in Coconut source)
    """
    localize :: QDiagram b v n m -> QDiagram b v n m
    -- hides all of its names from what it's put in
    """  #449 (line in Coconut source)
    return QDiagram(  #450 (line in Coconut source)
        (applyUpre)(UpAnnots(names=deleteL),  #453 (line in Coconut source)
        (applyUpost)(UpAnnots(names=deleteR),  #452 (line in Coconut source)
        d.tree)))  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localize)  #445 (line in Coconut source)


def query(d: QDiagram) -> Query[T.Any]:  #457 (line in Coconut source)
    """
    query :: Monoid m => QDiagram b v n m -> Query v n m
    """  #460 (line in Coconut source)
    return _ups(d).query  #461 (line in Coconut source)


# what a backend draws:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(query)  #457 (line in Coconut source)


class _coconut_union_RNode(_coconut.union_base):  #467 (line in Coconut source)
    """
    data RNode b v n a
    """  #470 (line in Coconut source)
    __slots__ = ()  #467 (line in Coconut source)
    if TYPE_CHECKING:  #467 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[RStyle], _coconut.typing.Type[RAnnot], _coconut.typing.Type[RPrim], _coconut.typing.Type[REmpty]], ...]]'  #467 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RNode]]'  #467 (line in Coconut source)
    else:  #467 (line in Coconut source)
        _coconut_union_variants = ('RStyle', 'RAnnot', 'RPrim', 'REmpty')  #467 (line in Coconut source)
_coconut.class_named(_coconut_py_str('RNode'))(_coconut_union_RNode)  #467 (line in Coconut source)
class RStyle(_coconut_union_RNode, _coconut.typing.NamedTuple("RStyle", [("style", 'Style')]), _coconut.union_variant):  #471 (line in Coconut source)
    __slots__ = ()  #471 (line in Coconut source)
    _coconut_is_data = True  #471 (line in Coconut source)
    __match_args__ = ('style',)  #471 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #471 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #471 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #471 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #471 (line in Coconut source)
    def __eq__(self, other):  #471 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #471 (line in Coconut source)
    def __hash__(self):  #471 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #471 (line in Coconut source)
    if not TYPE_CHECKING:  #471 (line in Coconut source)
        style: Style  #471 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #471 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #471 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #471 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #471 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #471 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (style,) = _coconut.data_field_getters(1)  #471 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #471 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('style',))  #471 (line in Coconut source)
class RAnnot(_coconut_union_RNode, _coconut.typing.NamedTuple("RAnnot", [("annotation", 'Annotation')]), _coconut.union_variant):  #472 (line in Coconut source)
    __slots__ = ()  #472 (line in Coconut source)
    _coconut_is_data = True  #472 (line in Coconut source)
    __match_args__ = ('annotation',)  #472 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #472 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #472 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #472 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #472 (line in Coconut source)
    def __eq__(self, other):  #472 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #472 (line in Coconut source)
    def __hash__(self):  #472 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #472 (line in Coconut source)
    if not TYPE_CHECKING:  #472 (line in Coconut source)
        annotation: Annotation  #472 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #472 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #472 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #472 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #472 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #472 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (annotation,) = _coconut.data_field_getters(1)  #472 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #472 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('annotation',))  #472 (line in Coconut source)
class RPrim(_coconut_union_RNode, _coconut.typing.NamedTuple("RPrim", [("prim", 'T.Any')]), _coconut.union_variant):  #473 (line in Coconut source)
    __slots__ = ()  #473 (line in Coconut source)
    _coconut_is_data = True  #473 (line in Coconut source)
    __match_args__ = ('prim',)  #473 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #473 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #473 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #473 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #473 (line in Coconut source)
    def __eq__(self, other):  #473 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #473 (line in Coconut source)
    def __hash__(self):  #473 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #473 (line in Coconut source)
    if not TYPE_CHECKING:  #473 (line in Coconut source)
        prim: T.Any  #473 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #473 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #473 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #473 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #473 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #473 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prim,) = _coconut.data_field_getters(1)  #473 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #473 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prim',))  #473 (line in Coconut source)
class REmpty(_coconut_union_RNode, _coconut.collections.namedtuple("REmpty", ()), _coconut.union_variant):  #474 (line in Coconut source)
    __slots__ = ()  #474 (line in Coconut source)
    _coconut_is_data = True  #474 (line in Coconut source)
    __match_args__ = ()  #474 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #474 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #474 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #474 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #474 (line in Coconut source)
    def __eq__(self, other):  #474 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #474 (line in Coconut source)
    def __hash__(self):  #474 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #474 (line in Coconut source)
    if not TYPE_CHECKING:  #474 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #474 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #474 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #474 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #474 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #474 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #474 (line in Coconut source)



if TYPE_CHECKING:  #467 (line in Coconut source)
    RNode = RStyle | RAnnot | RPrim | REmpty  #467 (line in Coconut source)
else:  #467 (line in Coconut source)
    _coconut_union_RNode.__union_variants__ = (RStyle, RAnnot, RPrim, REmpty)  #467 (line in Coconut source)
    _coconut_union_RNode.__union__ = _coconut_union_RNode  #467 (line in Coconut source)
    RNode = _coconut_union_RNode  #467 (line in Coconut source)

if TYPE_CHECKING:  #477 (line in Coconut source)
    RTree = _coconut.TypeAliasType("RTree", 'Tree[RNode]')  # type: _coconut.typing.TypeAlias  #477 (line in Coconut source)
else:  #477 (line in Coconut source)
    RTree = _coconut_type_alias('RTree', 'Tree[RNode]', _coconut.globals())  #477 (line in Coconut source)



class Backend():  #480 (line in Coconut source)
    """
    class Backend b v n
    -- with options of any type
    """  #484 (line in Coconut source)

    def __adjustDia__(self, options: T.Any, d: QDiagram) -> (_coconut.typing.Tuple[T.Any, Transformation, QDiagram]):  #486 (line in Coconut source)
        """
        adjustDia :: b -> Options b v n -> QDiagram b v n m -> (Options b v n, Transformation v n, QDiagram b v n m)
        -- what's done to a diagram before it's drawn, with how it's transformed there
        """  #490 (line in Coconut source)
        return (options, identity, d)  #491 (line in Coconut source)


    def __renderRTree__(self, options: T.Any, tree: RTree) -> T.Any:  #493 (line in Coconut source)
        """
        renderRTree :: b -> Options b v n -> RTree b v n Annotation -> Result b v n
        """  #496 (line in Coconut source)
        raise NotImplementedError  #497 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #497 (line in Coconut source)

class NullBackend(Backend):  #500 (line in Coconut source)
    """
    data NullBackend
    -- which draws nothing
    """  #504 (line in Coconut source)

    def __renderRTree__(self, options: T.Any, tree: RTree) -> (_coconut.typing.Tuple[()]):  #506 (line in Coconut source)
        return ()  #506 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #506 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #506 (line in Coconut source)

__all__ = [  #509 (line in Coconut source)
    "Annotation",  #510 (line in Coconut source)
    "Href",  #511 (line in Coconut source)
    "OpacityGroup",  #512 (line in Coconut source)
    "KeyVal",  #513 (line in Coconut source)
    "applyAnnotation",  #514 (line in Coconut source)
    "href",  #515 (line in Coconut source)
    "opacityGroup",  #516 (line in Coconut source)
    "groupOpacity",  #517 (line in Coconut source)
    "keyVal",  #518 (line in Coconut source)
    "UpAnnots",  #519 (line in Coconut source)
    "DownAnnots",  #520 (line in Coconut source)
    "DelayedLeaf",  #521 (line in Coconut source)
    "QDiagram",  #522 (line in Coconut source)
    "Diagram",  #523 (line in Coconut source)
    "mkQD",  #524 (line in Coconut source)
    "pointDiagram",  #525 (line in Coconut source)
    "envelope",  #526 (line in Coconut source)
    "setEnvelope",  #527 (line in Coconut source)
    "trace",  #528 (line in Coconut source)
    "setTrace",  #529 (line in Coconut source)
    "subMap",  #530 (line in Coconut source)
    "names",  #531 (line in Coconut source)
    "query",  #532 (line in Coconut source)
    "nameSub",  #533 (line in Coconut source)
    "lookupName",  #534 (line in Coconut source)
    "withName",  #535 (line in Coconut source)
    "withNameAll",  #536 (line in Coconut source)
    "withNames",  #537 (line in Coconut source)
    "localize",  #538 (line in Coconut source)
    "Subdiagram",  #539 (line in Coconut source)
    "mkSubdiagram",  #540 (line in Coconut source)
    "subPoint",  #541 (line in Coconut source)
    "location",  #542 (line in Coconut source)
    "getSub",  #543 (line in Coconut source)
    "rawSub",  #544 (line in Coconut source)
    "SubMap",  #545 (line in Coconut source)
    "fromNames",  #546 (line in Coconut source)
    "rememberAs",  #547 (line in Coconut source)
    "lookupSub",  #548 (line in Coconut source)
    "atop",  #549 (line in Coconut source)
    "RNode",  #550 (line in Coconut source)
    "RStyle",  #551 (line in Coconut source)
    "RAnnot",  #552 (line in Coconut source)
    "RPrim",  #553 (line in Coconut source)
    "REmpty",  #554 (line in Coconut source)
    "RTree",  #555 (line in Coconut source)
    "Backend",  #556 (line in Coconut source)
    "NullBackend"]  #557 (line in Coconut source)
