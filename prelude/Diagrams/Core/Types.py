#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa923fd4c

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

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
from prelude.Data.Tree import Tree  #25 (line in Coconut source)
from prelude.Data.Tree.DUAL import DUALTree  #26 (line in Coconut source)
from prelude.Data.Tree.DUAL import annot  #26 (line in Coconut source)
from prelude.Data.Tree.DUAL import applyD  #26 (line in Coconut source)
from prelude.Data.Tree.DUAL import applyUpost  #26 (line in Coconut source)
from prelude.Data.Tree.DUAL import applyUpre  #26 (line in Coconut source)
from prelude.Data.Tree.DUAL import empty  #26 (line in Coconut source)
from prelude.Data.Tree.DUAL import getU  #26 (line in Coconut source)
from prelude.Data.Tree.DUAL import leaf  #26 (line in Coconut source)
from prelude.Data.Tree.DUAL import leafU  #26 (line in Coconut source)
from prelude.Data.Tree.DUAL import mapU  #26 (line in Coconut source)
from prelude.Diagrams.Core.Envelope import Envelope  #38 (line in Coconut source)
from prelude.Diagrams.Core.Envelope import emptyEnvelope  #38 (line in Coconut source)
from prelude.Diagrams.Core.Envelope import pointEnvelope  #38 (line in Coconut source)
from prelude.Diagrams.Core.Names import Name  #39 (line in Coconut source)
from prelude.Diagrams.Core.Names import toName  #39 (line in Coconut source)
from prelude.Diagrams.Core.Points import origin  #40 (line in Coconut source)
from prelude.Diagrams.Core.Query import Query  #41 (line in Coconut source)
from prelude.Diagrams.Core.Style import Style  #42 (line in Coconut source)
from prelude.Diagrams.Core.Trace import Trace  #43 (line in Coconut source)
from prelude.Diagrams.Core.Trace import emptyTrace  #43 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Transformation  #44 (line in Coconut source)
from prelude.Diagrams.Core.Transform import identity  #44 (line in Coconut source)
from prelude.Diagrams.Core.Transform import papply  #44 (line in Coconut source)
from prelude.Diagrams.Core.Transform import translation  #44 (line in Coconut source)
from prelude.Linear.Affine import Point  #45 (line in Coconut source)


# annotations:


class _coconut_union_Annotation(_coconut.union_base):  #51 (line in Coconut source)
    """
    data Annotation
    -- which are for a whole diagram, rather than for what's in it, and so
    --  aren't part of its style
    """  #56 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    if TYPE_CHECKING:  #51 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Href], _coconut.typing.Type[OpacityGroup], _coconut.typing.Type[KeyVal]], ...]]'  #51 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Annotation]]'  #51 (line in Coconut source)
    else:  #51 (line in Coconut source)
        _coconut_union_variants = ('Href', 'OpacityGroup', 'KeyVal')  #51 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Annotation = _coconut.class_named(_coconut_py_str('Annotation'))(_coconut_union_Annotation)  #51 (line in Coconut source)
class Href(_coconut_union_Annotation, _coconut.NamedTuple("Href", [("url", 'str')]), _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('url',)  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        url: str  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (url,) = _coconut.data_field_getters(1)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('url',))  #57 (line in Coconut source)
class OpacityGroup(_coconut_union_Annotation, _coconut.NamedTuple("OpacityGroup", [("opacity", 'float')]), _coconut.union_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('opacity',)  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        opacity: float  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (opacity,) = _coconut.data_field_getters(1)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('opacity',))  #58 (line in Coconut source)
class KeyVal(_coconut_union_Annotation, _coconut.NamedTuple("KeyVal", [("key", 'str'), ("value", 'str')]), _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('key', 'value')  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        key: str  #59 (line in Coconut source)
        value: str  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, value,) = _coconut.data_field_getters(2)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'value'))  #59 (line in Coconut source)


if TYPE_CHECKING:  #51 (line in Coconut source)
    Annotation: _coconut.typing.TypeAlias = Href | OpacityGroup | KeyVal  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    _coconut_union_Annotation.__union_variants__ = (Href, OpacityGroup, KeyVal)  #51 (line in Coconut source)
    _coconut_union_Annotation.__union__ = _coconut_union_Annotation  #51 (line in Coconut source)
    Annotation = _coconut_union_Annotation  #51 (line in Coconut source)

@_coconut_tco  #62 (line in Coconut source)
def _changed(  #62 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #63 (line in Coconut source)
    x: Deletable[T.Any]  #64 (line in Coconut source)
    ) -> Deletable[T.Any]:  #65 (line in Coconut source)
    return _coconut_tail_call_of(x._replace)(value=func(x.value))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changed)  #62 (line in Coconut source)


class DownAnnots(_coconut.NamedTuple("DownAnnots", [("transformation", 'Transformation'), ("style", 'Style'), ("name", 'Name')])):  #68 (line in Coconut source)
    """
    type DownAnnots v n
    -- what's done to everything in a diagram: transforming it, and then
    --  applying a style to it
    """  #77 (line in Coconut source)

    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('transformation', 'style', 'name')  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        transformation: Transformation  #68 (line in Coconut source)
        style: Style  #68 (line in Coconut source)
        name: Name  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (transformation, style, name,) = _coconut.data_field_getters(3)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)
    def __new__(cls,  #68 (line in Coconut source)
        transformation: Transformation=identity,  #69 (line in Coconut source)
        style: Style=Style(),  #70 (line in Coconut source)
        name: Name=Name(())):  #71 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (transformation, style, name))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #68 (line in Coconut source)
        _field_defaults = {"transformation": __new__.__defaults__[0], "style": __new__.__defaults__[1], "name": __new__.__defaults__[2]}  #68 (line in Coconut source)

    def __mappend__(self, other: DownAnnots) -> DownAnnots:  #79 (line in Coconut source)
        return DownAnnots(  #79 (line in Coconut source)
            self.transformation.__mappend__(other.transformation),  #80 (line in Coconut source)
            self.style.__mappend__(other.style.__transform__(self.transformation)),  #81 (line in Coconut source)
            self.name.__mappend__(other.name))  #82 (line in Coconut source)


    @staticmethod  #85 (line in Coconut source)
    def __mempty__() -> DownAnnots:  #86 (line in Coconut source)
        return DownAnnots()  #86 (line in Coconut source)


    @_coconut_tco  #88 (line in Coconut source)
    def __act__(self, ups: UpAnnots) -> UpAnnots:  #88 (line in Coconut source)
        t = self.transformation  #89 (line in Coconut source)
        moved = ups if t == identity else UpAnnots(  #90 (line in Coconut source)
            _changed(lambda e: e.__transform__(t), ups.envelope),  #91 (line in Coconut source)
            _changed(lambda e: e.__transform__(t), ups.trace),  #92 (line in Coconut source)
            _changed(lambda e: e.__transform__(t), ups.names),  #93 (line in Coconut source)
            ups.query.__transform__(t))  #94 (line in Coconut source)
        if self.name.parts:  #98 (line in Coconut source)
            return _coconut_tail_call_of(moved._replace)(names=_changed(lambda m: m.__qualify__(self.name), moved.names))  #97 (line in Coconut source)
        return moved  #98 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('transformation', 'style', 'name'))  #96 (line in Coconut source)

def _down(done: T.Any) -> DownAnnots:  #103 (line in Coconut source)
    """What's gone down to somewhere in a tree, where that might be nothing."""  #104 (line in Coconut source)
    return done if (_coconut.isinstance)(done, DownAnnots) else DownAnnots()  #105 (line in Coconut source)


# subdiagrams:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_down)  #103 (line in Coconut source)


class Subdiagram(_coconut.NamedTuple("Subdiagram", [("diagram", 'QDiagram'), ("done", 'DownAnnots')])):  #111 (line in Coconut source)
    """
    data Subdiagram b v n m
    -- a diagram that's part of another one, with what's been done to it there
    """  #115 (line in Coconut source)

    __slots__ = ()  #111 (line in Coconut source)
    _coconut_is_data = True  #111 (line in Coconut source)
    __match_args__ = ('diagram', 'done')  #111 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #111 (line in Coconut source)
    def __eq__(self, other):  #111 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #111 (line in Coconut source)
    def __hash__(self):  #111 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        diagram: QDiagram  #111 (line in Coconut source)
        done: DownAnnots  #111 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #111 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #111 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #111 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #111 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (diagram, done,) = _coconut.data_field_getters(2)  #111 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #111 (line in Coconut source)
    def __new__(cls, diagram: QDiagram, done: DownAnnots=DownAnnots()):  #111 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (diagram, done))  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #111 (line in Coconut source)
        _field_defaults = {"done": __new__.__defaults__[0]}  #111 (line in Coconut source)

    @_coconut_tco  #117 (line in Coconut source)
    def __transform__(self, t: Transformation) -> Subdiagram:  #117 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(done=DownAnnots(t).__mappend__(self.done))  #118 (line in Coconut source)


    @_coconut_tco  #120 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Subdiagram:  #120 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(  #120 (line in Coconut source)
            diagram=self.diagram.__fmap__(func))  #121 (line in Coconut source)


    @_coconut_tco  #124 (line in Coconut source)
    def __getEnvelope__(self) -> Envelope:  #124 (line in Coconut source)
        return _coconut_tail_call_of(self.diagram.__getEnvelope__().__transform__)(  #124 (line in Coconut source)
            self.done.transformation)  #125 (line in Coconut source)


    @_coconut_tco  #128 (line in Coconut source)
    def __getTrace__(self) -> Trace:  #128 (line in Coconut source)
        return _coconut_tail_call_of(self.diagram.__getTrace__().__transform__)(  #128 (line in Coconut source)
            self.done.transformation)  #129 (line in Coconut source)


    def __repr__(self) -> str:  #132 (line in Coconut source)
        return f"<subdiagram at {location(self)!r}>"  #132 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('diagram', 'done'))  #132 (line in Coconut source)

def mkSubdiagram(d: QDiagram) -> Subdiagram:  #135 (line in Coconut source)
    """
    mkSubdiagram :: QDiagram b v n m -> Subdiagram b v n m
    """  #138 (line in Coconut source)
    return Subdiagram(d)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkSubdiagram)  #135 (line in Coconut source)


def subPoint(p: Point) -> Subdiagram:  #142 (line in Coconut source)
    """
    subPoint :: Point v n -> Subdiagram b v n m
    -- one that's only a point
    """  #146 (line in Coconut source)
    return Subdiagram(pointDiagram(origin), DownAnnots(translation(p.unP)))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subPoint)  #142 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def location(sub: Subdiagram) -> Point:  #150 (line in Coconut source)
    """
    location :: Subdiagram b v n m -> Point v n
    -- where its origin is
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(papply)(sub.done.transformation, origin)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(location)  #150 (line in Coconut source)


def getSub(sub: Subdiagram) -> QDiagram:  #158 (line in Coconut source)
    """
    getSub :: Subdiagram b v n m -> QDiagram b v n m
    -- as it is inside of the other diagram
    """  #162 (line in Coconut source)
    return QDiagram(applyD(sub.done, sub.diagram.tree))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSub)  #158 (line in Coconut source)


def rawSub(sub: Subdiagram) -> QDiagram:  #166 (line in Coconut source)
    """
    rawSub :: Subdiagram b v n m -> QDiagram b v n m
    -- as it was
    """  #170 (line in Coconut source)
    return sub.diagram  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rawSub)  #166 (line in Coconut source)


class SubMap(_coconut.NamedTuple("SubMap", [("subs", 'T.Mapping[Name, T.List[Subdiagram]]')])):  #174 (line in Coconut source)
    """
    newtype SubMap b v n m = SubMap (Map Name [Subdiagram b v n m])
    """  #177 (line in Coconut source)

    __slots__ = ()  #174 (line in Coconut source)
    _coconut_is_data = True  #174 (line in Coconut source)
    __match_args__ = ('subs',)  #174 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #174 (line in Coconut source)
    def __eq__(self, other):  #174 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #174 (line in Coconut source)
    def __hash__(self):  #174 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #174 (line in Coconut source)
    if not TYPE_CHECKING:  #174 (line in Coconut source)
        subs: T.Mapping[Name, T.List[Subdiagram]]  #174 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #174 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #174 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #174 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #174 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #174 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (subs,) = _coconut.data_field_getters(1)  #174 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #174 (line in Coconut source)
    def __new__(cls, subs: T.Mapping[Name, T.List[Subdiagram]]=frozendict()):  #174 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (subs,))  #174 (line in Coconut source)
    if not TYPE_CHECKING:  #174 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #174 (line in Coconut source)
        _field_defaults = {"subs": __new__.__defaults__[0]}  #174 (line in Coconut source)

    if TYPE_CHECKING:  #179 (line in Coconut source)
        def __mappend__(self, other: SubMap) -> SubMap:  #179 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #179 (line in Coconut source)
                if _coconut.isinstance(self, _coconut.unhandled_data_type(SubMap, 1)[0] or SubMap):  #179 (line in Coconut source)
                    if _coconut.isinstance(other, _coconut.unhandled_data_type(SubMap, 1)[0] or SubMap):  #179 (line in Coconut source)
                        pass  #179 (line in Coconut source)
                    else:  #179 (line in Coconut source)
                        _coconut.match_must_be_total(other)  #179 (line in Coconut source)
                else:  #179 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #179 (line in Coconut source)
            _coconut_case_fields_0 = _coconut_match_fields(None, SubMap, 'SubMap', 1)  # type: _coconut_matched_fields  #181 (line in Coconut source)
            _coconut_case_fields_1 = _coconut_match_fields(None, SubMap, 'SubMap', 1)  # type: _coconut_matched_fields  #182 (line in Coconut source)
            _coconut_case_fields_2 = _coconut_match_fields(None, SubMap, 'SubMap', 1)  # type: _coconut_matched_fields  #183 (line in Coconut source)
            if _coconut.isinstance(other, SubMap):  #181 (line in Coconut source)
                _coconut_case_ys_0 = _coconut.data_fields_tuple(_coconut.fields_of(SubMap)(other))[0]  #181 (line in Coconut source)
                if not _coconut_case_ys_0:  #181 (line in Coconut source)
                    return self  #181 (line in Coconut source)
            if _coconut.isinstance(self, SubMap):  #182 (line in Coconut source)
                _coconut_case_xs_0 = _coconut.data_fields_tuple(_coconut.fields_of(SubMap)(self))[0]  #182 (line in Coconut source)
                if not _coconut_case_xs_0:  #182 (line in Coconut source)
                    return other  #182 (line in Coconut source)
            if _coconut.isinstance(self, SubMap) and _coconut.isinstance(other, SubMap):  #183 (line in Coconut source)
                _coconut_case_xs_1 = _coconut_case_ys_1 = _coconut_sentinel  #183 (line in Coconut source)
                return SubMap(  #184 (line in Coconut source)
                    frozendict({**  #185 (line in Coconut source)
                            _coconut_case_xs_1, **{name: _coconut_case_xs_1.get(name, []) + subs for name, subs in _coconut_case_ys_1.items()}}))  #188 (line in Coconut source)

            raise _coconut.NotImplementedError  #179 (line in Coconut source)
    else:  #179 (line in Coconut source)
        @_coconut_match_params('0 self, other', {"other": 'SubMap', "return": 'SubMap'}, classdict=_coconut.locals())  #179 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #179 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #179 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #179 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #179 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #179 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #179 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #179 (line in Coconut source)
            if not TYPE_CHECKING:  #179 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_temp_1 = _coconut_sentinel  #179 (line in Coconut source)
            if not _coconut_match_check_0:  #181 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #181 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #181 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1]  #181 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, SubMap):  #181 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_2, SubMap, 'SubMap', 1)  # type: _coconut_matched_fields  #181 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #181 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut_match_temp_1[0]  #181 (line in Coconut source)
                            if not _coconut_match_kwargs:  #181 (line in Coconut source)
                                _coconut_match_check_0 = True  #181 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #181 (line in Coconut source)
                            _coconut_match_check_0 = None  #181 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_2, SubMap, 'SubMap', 1, ())  #181 (line in Coconut source)
                if _coconut_match_check_0:  #181 (line in Coconut source)
                    self = _coconut_match_set_name_self  #181 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #181 (line in Coconut source)
                    if not ys:  #181 (line in Coconut source)

                        return self  #181 (line in Coconut source)
                    else:  #181 (line in Coconut source)
                        _coconut_match_check_0 = False  #181 (line in Coconut source)

            if not _coconut_match_check_0:  #182 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #182 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #182 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #182 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, SubMap):  #182 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_3, SubMap, 'SubMap', 1)  # type: _coconut_matched_fields  #182 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_4  #182 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #182 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_0[0]  #182 (line in Coconut source)
                            if not _coconut_match_kwargs:  #182 (line in Coconut source)
                                _coconut_match_check_0 = True  #182 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #182 (line in Coconut source)
                            _coconut_match_check_0 = None  #182 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_3, SubMap, 'SubMap', 1, ())  #182 (line in Coconut source)
                if _coconut_match_check_0:  #182 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #182 (line in Coconut source)
                    other = _coconut_match_set_name_other  #182 (line in Coconut source)
                    if not xs:  #182 (line in Coconut source)

                        return other  #182 (line in Coconut source)
                    else:  #182 (line in Coconut source)
                        _coconut_match_check_0 = False  #182 (line in Coconut source)

            if not _coconut_match_check_0:  #183 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #183 (line in Coconut source)
                if _coconut_match_args_len == 2:  #183 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #183 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #183 (line in Coconut source)
                    if ((not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_match_temp_5 or _coconut.isinstance(_coconut_match_temp_5, SubMap))) and ((not TYPE_CHECKING and _coconut_match_temp_1 is _coconut_match_temp_6 or _coconut.isinstance(_coconut_match_temp_6, SubMap))):  #183 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_5, SubMap, 'SubMap', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_5 else _coconut_match_temp_5  # type: _coconut_matched_fields  #183 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, SubMap, 'SubMap', 1) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_match_temp_6 else _coconut_match_temp_6  # type: _coconut_matched_fields  #183 (line in Coconut source)
                        if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_8 is not None):  #183 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_7[0]  #183 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut_match_temp_8[0]  #183 (line in Coconut source)
                            if not _coconut_match_kwargs:  #183 (line in Coconut source)
                                _coconut_match_check_0 = True  #183 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #183 (line in Coconut source)
                            _coconut_match_check_0 = None  #183 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_5, SubMap, 'SubMap', 1, ())  #183 (line in Coconut source)
                if _coconut_match_check_0:  #183 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #183 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #183 (line in Coconut source)

                    return SubMap(  #184 (line in Coconut source)
                        frozendict({  #185 (line in Coconut source)
                                **xs,  #187 (line in Coconut source)
                                **{name: xs.get(name, []) + subs for name, subs in ys.items()}}))  #188 (line in Coconut source)


            if not _coconut_match_check_0:  #179 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #179 (line in Coconut source)




    @staticmethod  #193 (line in Coconut source)
    def __mempty__() -> SubMap:  #194 (line in Coconut source)
        return SubMap()  #194 (line in Coconut source)


    def __transform__(self, t: Transformation) -> SubMap:  #196 (line in Coconut source)
        return SubMap(  #197 (line in Coconut source)
            frozendict({  #198 (line in Coconut source)
                    name: [sub.__transform__(t) for sub in subs]  #200 (line in Coconut source)
                    for name, subs in self.subs.items()}))  #201 (line in Coconut source)


    def __qualify__(self, name: Name) -> SubMap:  #206 (line in Coconut source)
        return SubMap(  #207 (line in Coconut source)
            frozendict(  #208 (line in Coconut source)
                {name.__mappend__(inner): subs for inner, subs in self.subs.items()}))  #209 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> SubMap:  #213 (line in Coconut source)
        return SubMap(  #214 (line in Coconut source)
            frozendict({  #215 (line in Coconut source)
                    name: [sub.__fmap__(func) for sub in subs]  #217 (line in Coconut source)
                    for name, subs in self.subs.items()}))  #218 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('subs',))  #214 (line in Coconut source)

def fromNames(subs: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, Subdiagram])]) -> SubMap:  #224 (line in Coconut source)
    """
    fromNames :: IsName a => [(a, Subdiagram b v n m)] -> SubMap b v n m
    """  #227 (line in Coconut source)
    return SubMap(  #228 (line in Coconut source)
        frozendict(  #229 (line in Coconut source)
            collectby(_coconut.operator.itemgetter((0)), ((toName(name), sub) for name, sub in subs), value_func=_coconut.operator.itemgetter((1)))))  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromNames)  #224 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def rememberAs(name: T.Any, d: QDiagram, subs: SubMap) -> SubMap:  #235 (line in Coconut source)
    """
    rememberAs :: IsName a => a -> QDiagram b v n m -> SubMap b v n m -> SubMap b v n m
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(fromNames([(name, mkSubdiagram(d)),]).__mappend__)(subs)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rememberAs)  #235 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def lookupSub(name: T.Any, subs: SubMap) -> Maybe[T.List[Subdiagram]]:  #242 (line in Coconut source)
    """
    lookupSub :: IsName nm => nm -> SubMap b v n m -> Maybe [Subdiagram b v n m]
    -- those with that name, or if there are none, with one that ends with it
    """  #246 (line in Coconut source)
    parts = toName(name).parts  #247 (line in Coconut source)
    found = ([  #248 (line in Coconut source)
        sub  #249 (line in Coconut source)
        for (inner,), found in subs.subs.items()  #250 (line in Coconut source)
        if inner[len(inner) - len(parts):] == parts  #251 (line in Coconut source)
        for sub in found] if  #252 (line in Coconut source)
        (__coconut_none_coalesce_0__ := subs.subs.get(Name(parts))) is None else __coconut_none_coalesce_0__)  #248 (line in Coconut source)
    if found:  #254 (line in Coconut source)
        return _coconut_tail_call_of(Just)(found)  #254 (line in Coconut source)
    return nothing  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupSub)  #242 (line in Coconut source)


class UpAnnots(_coconut.NamedTuple("UpAnnots", [("envelope", 'Deletable[Envelope]'), ("trace", 'Deletable[Trace]'), ("names", 'Deletable[T.Any]'), ("query", 'Query[T.Any]')])):  #257 (line in Coconut source)
    """
    type UpAnnots b v n m
    -- what's known about a whole diagram
    """  #266 (line in Coconut source)

    __slots__ = ()  #257 (line in Coconut source)
    _coconut_is_data = True  #257 (line in Coconut source)
    __match_args__ = ('envelope', 'trace', 'names', 'query')  #257 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #257 (line in Coconut source)
    def __eq__(self, other):  #257 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #257 (line in Coconut source)
    def __hash__(self):  #257 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #257 (line in Coconut source)
    if not TYPE_CHECKING:  #257 (line in Coconut source)
        envelope: Deletable[Envelope]  #257 (line in Coconut source)
        trace: Deletable[Trace]  #257 (line in Coconut source)
        names: Deletable[T.Any]  #257 (line in Coconut source)
        query: Query[T.Any]  #257 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #257 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #257 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #257 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #257 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #257 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (envelope, trace, names, query,) = _coconut.data_field_getters(4)  #257 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #257 (line in Coconut source)
    def __new__(cls,  #257 (line in Coconut source)
        envelope: Deletable[Envelope]=Deletable(0, emptyEnvelope, 0),  #258 (line in Coconut source)
        trace: Deletable[Trace]=Deletable(0, emptyTrace, 0),  #259 (line in Coconut source)
        names: Deletable[T.Any]=Deletable(0, SubMap(), 0),  #260 (line in Coconut source)
        query: Query[T.Any]=Query.__mempty__()):  #261 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (envelope, trace, names, query))  #257 (line in Coconut source)
    if not TYPE_CHECKING:  #257 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #257 (line in Coconut source)
        _field_defaults = {"envelope": __new__.__defaults__[0], "trace": __new__.__defaults__[1], "names": __new__.__defaults__[2], "query": __new__.__defaults__[3]}  #257 (line in Coconut source)

    def __mappend__(self, other: UpAnnots) -> UpAnnots:  #268 (line in Coconut source)
        return UpAnnots(  #268 (line in Coconut source)
            self.envelope.__mappend__(other.envelope),  #269 (line in Coconut source)
            self.trace.__mappend__(other.trace),  #270 (line in Coconut source)
            self.names.__mappend__(other.names),  #271 (line in Coconut source)
            self.query.__mappend__(other.query))  #272 (line in Coconut source)


    # diagrams:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('envelope', 'trace', 'names', 'query'))  #268 (line in Coconut source)

class DelayedLeaf(_coconut.NamedTuple("DelayedLeaf", [("make", '_coconut.typing.Callable[[DownAnnots, float, float], QDiagram]')])):  #279 (line in Coconut source)
    """
    data QDiaLeaf b v n m = PrimLeaf (Prim b v n) | DelayedLeaf (DownAnnots v n -> n -> n -> QDiagram b v n m)
    -- a leaf that's only made when the diagram is drawn, from what's been done
    --  to it, and the sizes of a global and a normalized unit. What it makes
    --  should already be transformed. (Any other leaf is a primitive.)
    """  #285 (line in Coconut source)


    __slots__ = ()  #279 (line in Coconut source)
    _coconut_is_data = True  #279 (line in Coconut source)
    __match_args__ = ('make',)  #279 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #279 (line in Coconut source)
    def __eq__(self, other):  #279 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #279 (line in Coconut source)
    def __hash__(self):  #279 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #279 (line in Coconut source)
    if not TYPE_CHECKING:  #279 (line in Coconut source)
        make: _coconut.typing.Callable[[DownAnnots, float, float], QDiagram]  #279 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #279 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #279 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #279 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #279 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #279 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (make,) = _coconut.data_field_getters(1)  #279 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #279 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('make',))  #279 (line in Coconut source)

class QDiagram(_coconut.NamedTuple("QDiagram", [("tree", 'DUALTree[DownAnnots, UpAnnots, Annotation, T.Any]')])):  #288 (line in Coconut source)
    """
    newtype QDiagram b v n m = QD (DUALTree (DownAnnots v n) (UpAnnots b v n m) Annotation (QDiaLeaf b v n m))
    """  #291 (line in Coconut source)

    __slots__ = ()  #288 (line in Coconut source)
    _coconut_is_data = True  #288 (line in Coconut source)
    __match_args__ = ('tree',)  #288 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #288 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #288 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #288 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #288 (line in Coconut source)
    def __eq__(self, other):  #288 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #288 (line in Coconut source)
    def __hash__(self):  #288 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #288 (line in Coconut source)
    if not TYPE_CHECKING:  #288 (line in Coconut source)
        tree: DUALTree[DownAnnots, UpAnnots, Annotation, T.Any]  #288 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #288 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #288 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #288 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #288 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tree,) = _coconut.data_field_getters(1)  #288 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #288 (line in Coconut source)

    def __mappend__(self, other: QDiagram) -> QDiagram:  #293 (line in Coconut source)
        return QDiagram(  #293 (line in Coconut source)
            other.tree.__mappend__(self.tree))  #294 (line in Coconut source)


    @staticmethod  #297 (line in Coconut source)
    def __mempty__() -> QDiagram:  #298 (line in Coconut source)
        return QDiagram(empty)  #298 (line in Coconut source)


    if TYPE_CHECKING:  #300 (line in Coconut source)
        def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> QDiagram:  #300 (line in Coconut source)

            @_coconut_tco  #304 (line in Coconut source)
            def _coconut_lambda_0(ups: UpAnnots):  #304 (line in Coconut source)
                return _coconut_tail_call_of(ups._replace)(  #304 (line in Coconut source)
                    names=_changed(lambda m: m.__fmap__(func), ups.names),  #305 (line in Coconut source)
                    query=ups.query.__fmap__(func))  #306 (line in Coconut source)
            if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"UpAnnots": lambda: UpAnnots})  #304 (line in Coconut source)



            _coconut_where_change_ups_0 = _coconut_lambda_0  #304 (line in Coconut source)
            _coconut_where_change_leaf_0 = lambda x: (  #308 (line in Coconut source)
                DelayedLeaf(lambda done, g, n: x.make(done, g, n).__fmap__(func))  #309 (line in Coconut source)
                if (_coconut.isinstance)(x, DelayedLeaf)  #310 (line in Coconut source)
                else x)  #311 (line in Coconut source)

            return QDiagram(mapU(_coconut_where_change_ups_0, self.tree).__fmap__(_coconut_where_change_leaf_0))  #303 (line in Coconut source)

    else:  #300 (line in Coconut source)
        @_coconut_match_params('0 self, func', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'QDiagram'}, classdict=_coconut.locals())  #300 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #300 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #300 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #300 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #300 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #300 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #300 (line in Coconut source)
            if not _coconut_match_check_1:  #302 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #302 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #302 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #302 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_9  #302 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_10  #302 (line in Coconut source)
                    if not _coconut_match_kwargs:  #302 (line in Coconut source)
                        _coconut_match_check_1 = True  #302 (line in Coconut source)
                if _coconut_match_check_1:  #302 (line in Coconut source)
                    self = _coconut_match_set_name_self  #302 (line in Coconut source)
                    func = _coconut_match_set_name_func  #302 (line in Coconut source)

                    @_coconut_tco  #304 (line in Coconut source)
                    def _coconut_lambda_0(ups: UpAnnots):  #304 (line in Coconut source)
                        return _coconut_tail_call_of(ups._replace)(  #304 (line in Coconut source)
                            names=_changed(lambda m: m.__fmap__(func), ups.names),  #305 (line in Coconut source)
                            query=ups.query.__fmap__(func))  #306 (line in Coconut source)
                    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"UpAnnots": lambda: UpAnnots})  #304 (line in Coconut source)



                    _coconut_where_change_ups_0 = _coconut_lambda_0  #304 (line in Coconut source)
                    _coconut_where_change_leaf_0 = lambda x: (  #308 (line in Coconut source)
                        DelayedLeaf(lambda done, g, n: x.make(done, g, n).__fmap__(func))  #309 (line in Coconut source)
                        if (_coconut.isinstance)(x, DelayedLeaf)  #310 (line in Coconut source)
                        else x)  #311 (line in Coconut source)

                    return QDiagram(mapU(_coconut_where_change_ups_0, self.tree).__fmap__(_coconut_where_change_leaf_0))  #303 (line in Coconut source)


            if _coconut_match_check_1 is False:  #300 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__', _coconut_match_args, _coconut_match_kwargs)  #300 (line in Coconut source)




    def __transform__(self, t: Transformation) -> QDiagram:  #314 (line in Coconut source)
        return QDiagram(  #314 (line in Coconut source)
            applyD(DownAnnots(t), self.tree))  #315 (line in Coconut source)


    def __applyStyle__(self, style: Style) -> QDiagram:  #318 (line in Coconut source)
        return QDiagram(  #318 (line in Coconut source)
            applyD(DownAnnots(style=style), self.tree))  #319 (line in Coconut source)


    def __qualify__(self, name: Name) -> QDiagram:  #322 (line in Coconut source)
        return QDiagram(  #322 (line in Coconut source)
            applyD(DownAnnots(name=name), self.tree))  #323 (line in Coconut source)


    @_coconut_tco  #326 (line in Coconut source)
    def __getEnvelope__(self) -> Envelope:  #326 (line in Coconut source)
        return _coconut_tail_call_of(unDelete)(_ups(self).envelope)  #326 (line in Coconut source)


    @_coconut_tco  #328 (line in Coconut source)
    def __getTrace__(self) -> Trace:  #328 (line in Coconut source)
        return _coconut_tail_call_of(unDelete)(_ups(self).trace)  #328 (line in Coconut source)


    def __repr__(self) -> str:  #330 (line in Coconut source)
        return "<diagram>"  #330 (line in Coconut source)


    #: type Diagram b = QDiagram b (V b) (N b) Any

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tree',))  #330 (line in Coconut source)

if TYPE_CHECKING:  #334 (line in Coconut source)
    Diagram = _coconut.TypeAliasType("Diagram", 'QDiagram')  # type: _coconut.typing.TypeAlias  #334 (line in Coconut source)
else:  #334 (line in Coconut source)
    Diagram = _coconut_type_alias('Diagram', 'QDiagram', _coconut.globals())  #334 (line in Coconut source)



_no_ups = UpAnnots()  #337 (line in Coconut source)


def _ups(d: QDiagram) -> UpAnnots:  #340 (line in Coconut source)
    _coconut_case_match_to_0 = getU(d.tree)  #341 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #342 (line in Coconut source)
    if TYPE_CHECKING:  #342 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #342 (line in Coconut source)
        _coconut_match_set_name_ups = _coconut.unmatched  #342 (line in Coconut source)
        ups = _coconut.unmatched  #342 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #342 (line in Coconut source)
        _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #342 (line in Coconut source)
        if _coconut_match_temp_11 is not None:  #342 (line in Coconut source)
            _coconut_match_set_name_ups = _coconut_match_temp_11[0]  #342 (line in Coconut source)
            _coconut_case_match_check_0 = True  #342 (line in Coconut source)
    if _coconut_case_match_check_0:  #342 (line in Coconut source)
        ups = _coconut_match_set_name_ups  #342 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #342 (line in Coconut source)
        return ups  #343 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #344 (line in Coconut source)
        if TYPE_CHECKING:  #344 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #344 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #344 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #344 (line in Coconut source)
            if _coconut_match_temp_12 is not None:  #344 (line in Coconut source)
                _coconut_case_match_check_0 = True  #344 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #344 (line in Coconut source)
            return _no_ups  #345 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #341 (line in Coconut source)
        if TYPE_CHECKING:  #341 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #341 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #341 (line in Coconut source)
                _coconut.match_already_handled()  #341 (line in Coconut source)
            else:  #341 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #341 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #341 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ups)  #340 (line in Coconut source)


def _with_ups(ups: UpAnnots, d: QDiagram) -> QDiagram:  #348 (line in Coconut source)
    return QDiagram(applyUpre(ups, d.tree))  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_ups)  #348 (line in Coconut source)


def mkQD(  #351 (line in Coconut source)
    prim: T.Any,  #352 (line in Coconut source)
    e: Envelope,  #353 (line in Coconut source)
    t: Trace=emptyTrace,  #354 (line in Coconut source)
    subs: SubMap=SubMap(),  #355 (line in Coconut source)
    q: Query[T.Any]=Query.__mempty__()  #356 (line in Coconut source)
    ) -> QDiagram:  #357 (line in Coconut source)
    """
    mkQD :: Prim b v n -> Envelope v n -> Trace v n -> SubMap b v n m -> Query v n m -> QDiagram b v n m
    -- a diagram that's one primitive (or a DelayedLeaf)
    """  #361 (line in Coconut source)
    return QDiagram(leaf(UpAnnots(toDeletable(e), toDeletable(t), toDeletable(subs), q), prim))  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkQD)  #351 (line in Coconut source)


def pointDiagram(p: Point) -> QDiagram:  #365 (line in Coconut source)
    """
    pointDiagram :: Point v n -> QDiagram b v n m
    -- an empty one, whose envelope is a point
    """  #369 (line in Coconut source)
    return QDiagram(leafU(UpAnnots(toDeletable(pointEnvelope(p)))))  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pointDiagram)  #365 (line in Coconut source)


@_coconut_tco  #373 (line in Coconut source)
def atop(x: QDiagram, y: QDiagram) -> QDiagram:  #373 (line in Coconut source)
    """
    atop :: QDiagram b v n m -> QDiagram b v n m -> QDiagram b v n m
    -- x on top of y
    """  #377 (line in Coconut source)
    return _coconut_tail_call_of(x.__mappend__)(y)  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atop)  #373 (line in Coconut source)


def applyAnnotation(annotation: Annotation, d: QDiagram) -> QDiagram:  #381 (line in Coconut source)
    """
    applyAnnotation :: Annotation -> QDiagram b v n m -> QDiagram b v n m
    """  #384 (line in Coconut source)
    return QDiagram(annot(annotation, d.tree))  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyAnnotation)  #381 (line in Coconut source)


@_coconut_tco  #388 (line in Coconut source)
def href(url: str, d: QDiagram) -> QDiagram:  #388 (line in Coconut source)
    """
    href :: String -> QDiagram b v n m -> QDiagram b v n m
    -- makes a diagram a link
    """  #392 (line in Coconut source)
    return _coconut_tail_call_of(applyAnnotation)(Href(url), d)  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(href)  #388 (line in Coconut source)


@_coconut_tco  #396 (line in Coconut source)
def opacityGroup(opacity: float, d: QDiagram) -> QDiagram:  #396 (line in Coconut source)
    """
    opacityGroup :: Double -> QDiagram b v n m -> QDiagram b v n m
    -- makes a whole diagram transparent, so that its parts can't be seen
    --  through each other
    """  #401 (line in Coconut source)
    return _coconut_tail_call_of(applyAnnotation)(OpacityGroup(opacity), d)  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(opacityGroup)  #396 (line in Coconut source)


groupOpacity = opacityGroup  #405 (line in Coconut source)


@_coconut_tco  #408 (line in Coconut source)
def keyVal(pair: (_coconut.typing.Tuple[str, str]), d: QDiagram) -> QDiagram:  #408 (line in Coconut source)
    """
    keyVal :: (String, String) -> QDiagram b v n m -> QDiagram b v n m
    -- for a backend that knows what to do with it: SVG's makes it an attribute
    --  of a group
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of(applyAnnotation)(KeyVal(*pair), d)  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyVal)  #408 (line in Coconut source)


def setEnvelope(e: Envelope, d: QDiagram) -> QDiagram:  #417 (line in Coconut source)
    """
    setEnvelope :: Envelope v n -> QDiagram b v n m -> QDiagram b v n m
    """  #420 (line in Coconut source)
    return QDiagram(  #421 (line in Coconut source)
        (applyUpre)(UpAnnots(toDeletable(e)),  #425 (line in Coconut source)
        (applyUpre)(UpAnnots(deleteL),  #424 (line in Coconut source)
        (applyUpost)(UpAnnots(deleteR),  #423 (line in Coconut source)
        d.tree))))  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setEnvelope)  #417 (line in Coconut source)


def setTrace(t: Trace, d: QDiagram) -> QDiagram:  #429 (line in Coconut source)
    """
    setTrace :: Trace v n -> QDiagram b v n m -> QDiagram b v n m
    """  #432 (line in Coconut source)
    return QDiagram(  #433 (line in Coconut source)
        (applyUpre)(UpAnnots(trace=toDeletable(t)),  #437 (line in Coconut source)
        (applyUpre)(UpAnnots(trace=deleteL),  #436 (line in Coconut source)
        (applyUpost)(UpAnnots(trace=deleteR),  #435 (line in Coconut source)
        d.tree))))  #434 (line in Coconut source)


#: envelope :: Lens' (QDiagram b v n m) (Envelope v n)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(setTrace)  #429 (line in Coconut source)


envelope = lens(((lambda _coconut_obj: _coconut_obj.__getEnvelope__()) if TYPE_CHECKING else _coconut.operator.methodcaller("__getEnvelope__")), lambda d, e: setEnvelope(e, d))  #442 (line in Coconut source)


#: trace :: Lens' (QDiagram b v n m) (Trace v n)
trace = lens(((lambda _coconut_obj: _coconut_obj.__getTrace__()) if TYPE_CHECKING else _coconut.operator.methodcaller("__getTrace__")), lambda d, t: setTrace(t, d))  #446 (line in Coconut source)


def _sub_map(d: QDiagram) -> SubMap:  #449 (line in Coconut source)
    # (deleteL and deleteR hold a mempty whose type isn't known yet)
    subs = unDelete(_ups(d).names)  #451 (line in Coconut source)
    return subs if (_coconut.isinstance)(subs, SubMap) else SubMap()  #452 (line in Coconut source)


#: subMap :: Lens' (QDiagram b v n m) (SubMap b v n m)
#: -- setting it adds to the names that there are
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sub_map)  #449 (line in Coconut source)


subMap = lens(_sub_map, lambda d, subs: _with_ups(UpAnnots(names=toDeletable(subs)), d))  #457 (line in Coconut source)


def names(d: QDiagram) -> T.List[(_coconut.typing.Tuple[Name, T.List[Point]])]:  #460 (line in Coconut source)
    """
    names :: QDiagram b v n m -> [(Name, [Point v n])]
    -- and where they are
    """  #464 (line in Coconut source)
    return [(name, [location(sub) for sub in subs]) for name, subs in _sub_map(d).subs.items()]  #465 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(names)  #460 (line in Coconut source)


@_coconut_tco  #468 (line in Coconut source)
def nameSub(func: _coconut.typing.Callable[[QDiagram], Subdiagram], name: T.Any, d: QDiagram) -> QDiagram:  #468 (line in Coconut source)
    """
    nameSub :: IsName nm => (QDiagram b v n m -> Subdiagram b v n m) -> nm -> QDiagram b v n m -> QDiagram b v n m
    -- names what func makes of a diagram
    """  #472 (line in Coconut source)
    return _coconut_tail_call_of(_with_ups)(UpAnnots(names=toDeletable(fromNames([(name, func(d)),]))), d)  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nameSub)  #468 (line in Coconut source)


@_coconut_tco  #476 (line in Coconut source)
def lookupName(name: T.Any, d: QDiagram) -> Maybe[Subdiagram]:  #476 (line in Coconut source)
    """
    lookupName :: IsName nm => nm -> QDiagram b v n m -> Maybe (Subdiagram b v n m)
    """  #479 (line in Coconut source)
    return _coconut_tail_call_of(lookupSub(name, _sub_map(d)).__bind__)(listToMaybe)  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupName)  #476 (line in Coconut source)


@_coconut_tco  #483 (line in Coconut source)
def withName(  #483 (line in Coconut source)
    name: T.Any,  #484 (line in Coconut source)
    func: _coconut.typing.Callable[[Subdiagram, QDiagram], QDiagram],  #485 (line in Coconut source)
    d: QDiagram  #486 (line in Coconut source)
    ) -> QDiagram:  #487 (line in Coconut source)
    """
    withName
        :: IsName nm
        => nm -> (Subdiagram b v n m -> QDiagram b v n m -> QDiagram b v n m) -> QDiagram b v n m -> QDiagram b v n m
    -- does something with a subdiagram that has a name, if there is one
    """  #493 (line in Coconut source)
    _coconut_case_match_to_1 = lookupName(name, d)  #494 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #495 (line in Coconut source)
    if TYPE_CHECKING:  #495 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #495 (line in Coconut source)
        _coconut_match_set_name_sub = _coconut.unmatched  #495 (line in Coconut source)
        sub = _coconut.unmatched  #495 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #495 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #495 (line in Coconut source)
        if _coconut_match_temp_13 is not None:  #495 (line in Coconut source)
            _coconut_match_set_name_sub = _coconut_match_temp_13[0]  #495 (line in Coconut source)
            _coconut_case_match_check_1 = True  #495 (line in Coconut source)
    if _coconut_case_match_check_1:  #495 (line in Coconut source)
        sub = _coconut_match_set_name_sub  #495 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #495 (line in Coconut source)
        return _coconut_tail_call_of(func)(sub, d)  #496 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #497 (line in Coconut source)
        if TYPE_CHECKING:  #497 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #497 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #497 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #497 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #497 (line in Coconut source)
                _coconut_case_match_check_1 = True  #497 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #497 (line in Coconut source)
            return d  #498 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #494 (line in Coconut source)
        if TYPE_CHECKING:  #494 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #494 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #494 (line in Coconut source)
                _coconut.match_already_handled()  #494 (line in Coconut source)
            else:  #494 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #494 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #494 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(withName)  #483 (line in Coconut source)


@_coconut_tco  #501 (line in Coconut source)
def withNameAll(  #501 (line in Coconut source)
    name: T.Any,  #502 (line in Coconut source)
    func: _coconut.typing.Callable[[T.List[Subdiagram], QDiagram], QDiagram],  #503 (line in Coconut source)
    d: QDiagram  #504 (line in Coconut source)
    ) -> QDiagram:  #505 (line in Coconut source)
    """
    withNameAll
        :: IsName nm
        => nm -> ([Subdiagram b v n m] -> QDiagram b v n m -> QDiagram b v n m) -> QDiagram b v n m -> QDiagram b v n m
    """  #510 (line in Coconut source)
    _coconut_case_match_to_2 = lookupSub(name, _sub_map(d))  #511 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #512 (line in Coconut source)
    if TYPE_CHECKING:  #512 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #512 (line in Coconut source)
        _coconut_match_set_name_subs = _coconut.unmatched  #512 (line in Coconut source)
        subs = _coconut.unmatched  #512 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #512 (line in Coconut source)
        _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #512 (line in Coconut source)
        if _coconut_match_temp_15 is not None:  #512 (line in Coconut source)
            _coconut_match_set_name_subs = _coconut_match_temp_15[0]  #512 (line in Coconut source)
            _coconut_case_match_check_2 = True  #512 (line in Coconut source)
    if _coconut_case_match_check_2:  #512 (line in Coconut source)
        subs = _coconut_match_set_name_subs  #512 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #512 (line in Coconut source)
        return _coconut_tail_call_of(func)(subs, d)  #513 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #514 (line in Coconut source)
        if TYPE_CHECKING:  #514 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #514 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #514 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #514 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #514 (line in Coconut source)
                _coconut_case_match_check_2 = True  #514 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #514 (line in Coconut source)
            return _coconut_tail_call_of(func)([], d)  #515 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #511 (line in Coconut source)
        if TYPE_CHECKING:  #511 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #511 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #511 (line in Coconut source)
                _coconut.match_already_handled()  #511 (line in Coconut source)
            else:  #511 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #511 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #511 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(withNameAll)  #501 (line in Coconut source)


@_coconut_tco  #518 (line in Coconut source)
def withNames(  #518 (line in Coconut source)
    names: _coconut.typing.Iterable[T.Any],  #519 (line in Coconut source)
    func: _coconut.typing.Callable[[T.List[Subdiagram], QDiagram], QDiagram],  #520 (line in Coconut source)
    d: QDiagram  #521 (line in Coconut source)
    ) -> QDiagram:  #522 (line in Coconut source)
    """
    withNames
        :: IsName nm
        => [nm] -> ([Subdiagram b v n m] -> QDiagram b v n m -> QDiagram b v n m) -> QDiagram b v n m -> QDiagram b v n m
    -- with one for each of the names, if there are
    """  #528 (line in Coconut source)
    found = [lookupName(name, d) for name in names]  #529 (line in Coconut source)
    subs = list(catMaybes(found))  #530 (line in Coconut source)
    if len(subs) == len(found):  #531 (line in Coconut source)
        return _coconut_tail_call_of(func)(subs, d)  #531 (line in Coconut source)
    return d  #531 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withNames)  #518 (line in Coconut source)


def localize(d: QDiagram) -> QDiagram:  #534 (line in Coconut source)
    """
    localize :: QDiagram b v n m -> QDiagram b v n m
    -- hides all of its names from what it's put in
    """  #538 (line in Coconut source)
    return QDiagram(  #539 (line in Coconut source)
        (applyUpre)(UpAnnots(names=deleteL),  #542 (line in Coconut source)
        (applyUpost)(UpAnnots(names=deleteR),  #541 (line in Coconut source)
        d.tree)))  #540 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localize)  #534 (line in Coconut source)


def query(d: QDiagram) -> Query[T.Any]:  #546 (line in Coconut source)
    """
    query :: Monoid m => QDiagram b v n m -> Query v n m
    """  #549 (line in Coconut source)
    return _ups(d).query  #550 (line in Coconut source)


# what a backend draws:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(query)  #546 (line in Coconut source)


class _coconut_union_RNode(_coconut.union_base):  #556 (line in Coconut source)
    """
    data RNode b v n a
    """  #559 (line in Coconut source)
    __slots__ = ()  #556 (line in Coconut source)
    if TYPE_CHECKING:  #556 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[RStyle], _coconut.typing.Type[RAnnot], _coconut.typing.Type[RPrim], _coconut.typing.Type[REmpty]], ...]]'  #556 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RNode]]'  #556 (line in Coconut source)
    else:  #556 (line in Coconut source)
        _coconut_union_variants = ('RStyle', 'RAnnot', 'RPrim', 'REmpty')  #556 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_RNode = _coconut.class_named(_coconut_py_str('RNode'))(_coconut_union_RNode)  #556 (line in Coconut source)
class RStyle(_coconut_union_RNode, _coconut.NamedTuple("RStyle", [("style", 'Style')]), _coconut.union_variant):  #560 (line in Coconut source)
    __slots__ = ()  #560 (line in Coconut source)
    _coconut_is_data = True  #560 (line in Coconut source)
    __match_args__ = ('style',)  #560 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #560 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #560 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #560 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #560 (line in Coconut source)
    def __eq__(self, other):  #560 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #560 (line in Coconut source)
    def __hash__(self):  #560 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #560 (line in Coconut source)
    if not TYPE_CHECKING:  #560 (line in Coconut source)
        style: Style  #560 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #560 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #560 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #560 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #560 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #560 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (style,) = _coconut.data_field_getters(1)  #560 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #560 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('style',))  #560 (line in Coconut source)
class RAnnot(_coconut_union_RNode, _coconut.NamedTuple("RAnnot", [("annotation", 'Annotation')]), _coconut.union_variant):  #561 (line in Coconut source)
    __slots__ = ()  #561 (line in Coconut source)
    _coconut_is_data = True  #561 (line in Coconut source)
    __match_args__ = ('annotation',)  #561 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #561 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #561 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #561 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #561 (line in Coconut source)
    def __eq__(self, other):  #561 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #561 (line in Coconut source)
    def __hash__(self):  #561 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #561 (line in Coconut source)
    if not TYPE_CHECKING:  #561 (line in Coconut source)
        annotation: Annotation  #561 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #561 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #561 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #561 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #561 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #561 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (annotation,) = _coconut.data_field_getters(1)  #561 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #561 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('annotation',))  #561 (line in Coconut source)
class RPrim(_coconut_union_RNode, _coconut.NamedTuple("RPrim", [("prim", 'T.Any')]), _coconut.union_variant):  #562 (line in Coconut source)
    __slots__ = ()  #562 (line in Coconut source)
    _coconut_is_data = True  #562 (line in Coconut source)
    __match_args__ = ('prim',)  #562 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #562 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #562 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #562 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #562 (line in Coconut source)
    def __eq__(self, other):  #562 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #562 (line in Coconut source)
    def __hash__(self):  #562 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #562 (line in Coconut source)
    if not TYPE_CHECKING:  #562 (line in Coconut source)
        prim: T.Any  #562 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #562 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #562 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #562 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #562 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #562 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prim,) = _coconut.data_field_getters(1)  #562 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #562 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prim',))  #562 (line in Coconut source)
class REmpty(_coconut_union_RNode, _coconut.collections.namedtuple("REmpty", ()), _coconut.union_variant):  #563 (line in Coconut source)
    __slots__ = ()  #563 (line in Coconut source)
    _coconut_is_data = True  #563 (line in Coconut source)
    __match_args__ = ()  #563 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #563 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #563 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #563 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #563 (line in Coconut source)
    def __eq__(self, other):  #563 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #563 (line in Coconut source)
    def __hash__(self):  #563 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #563 (line in Coconut source)
    if not TYPE_CHECKING:  #563 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #563 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #563 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #563 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #563 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #563 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #563 (line in Coconut source)



if TYPE_CHECKING:  #556 (line in Coconut source)
    RNode: _coconut.typing.TypeAlias = RStyle | RAnnot | RPrim | REmpty  #556 (line in Coconut source)
else:  #556 (line in Coconut source)
    _coconut_union_RNode.__union_variants__ = (RStyle, RAnnot, RPrim, REmpty)  #556 (line in Coconut source)
    _coconut_union_RNode.__union__ = _coconut_union_RNode  #556 (line in Coconut source)
    RNode = _coconut_union_RNode  #556 (line in Coconut source)

if TYPE_CHECKING:  #566 (line in Coconut source)
    RTree = _coconut.TypeAliasType("RTree", 'Tree[RNode]')  # type: _coconut.typing.TypeAlias  #566 (line in Coconut source)
else:  #566 (line in Coconut source)
    RTree = _coconut_type_alias('RTree', 'Tree[RNode]', _coconut.globals())  #566 (line in Coconut source)



class Backend():  #569 (line in Coconut source)
    """
    class Backend b v n
    -- with options of any type
    """  #573 (line in Coconut source)

    def __adjustDia__(  #575 (line in Coconut source)
        self,  #576 (line in Coconut source)
        options: T.Any,  #577 (line in Coconut source)
        d: QDiagram) -> (  #578 (line in Coconut source)
        _coconut.typing.Tuple[T.Any, Transformation, QDiagram]):  #579 (line in Coconut source)
        """
        adjustDia :: b -> Options b v n -> QDiagram b v n m -> (Options b v n, Transformation v n, QDiagram b v n m)
        -- what's done to a diagram before it's drawn, with how it's transformed there
        """  #583 (line in Coconut source)
        return (options, identity, d)  #584 (line in Coconut source)


    def __renderRTree__(self, options: T.Any, tree: RTree) -> T.Any:  #586 (line in Coconut source)
        """
        renderRTree :: b -> Options b v n -> RTree b v n Annotation -> Result b v n
        """  #589 (line in Coconut source)
        raise NotImplementedError  #590 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #590 (line in Coconut source)

class NullBackend(Backend):  #593 (line in Coconut source)
    """
    data NullBackend
    -- which draws nothing
    """  #597 (line in Coconut source)

    def __renderRTree__(self, options: T.Any, tree: RTree) -> (_coconut.typing.Tuple[()]):  #599 (line in Coconut source)
        return ()  #599 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #599 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #599 (line in Coconut source)

__all__ = [  #602 (line in Coconut source)
    "Annotation",  #603 (line in Coconut source)
    "Href",  #604 (line in Coconut source)
    "OpacityGroup",  #605 (line in Coconut source)
    "KeyVal",  #606 (line in Coconut source)
    "applyAnnotation",  #607 (line in Coconut source)
    "href",  #608 (line in Coconut source)
    "opacityGroup",  #609 (line in Coconut source)
    "groupOpacity",  #610 (line in Coconut source)
    "keyVal",  #611 (line in Coconut source)
    "UpAnnots",  #612 (line in Coconut source)
    "DownAnnots",  #613 (line in Coconut source)
    "DelayedLeaf",  #614 (line in Coconut source)
    "QDiagram",  #615 (line in Coconut source)
    "Diagram",  #616 (line in Coconut source)
    "mkQD",  #617 (line in Coconut source)
    "pointDiagram",  #618 (line in Coconut source)
    "envelope",  #619 (line in Coconut source)
    "setEnvelope",  #620 (line in Coconut source)
    "trace",  #621 (line in Coconut source)
    "setTrace",  #622 (line in Coconut source)
    "subMap",  #623 (line in Coconut source)
    "names",  #624 (line in Coconut source)
    "query",  #625 (line in Coconut source)
    "nameSub",  #626 (line in Coconut source)
    "lookupName",  #627 (line in Coconut source)
    "withName",  #628 (line in Coconut source)
    "withNameAll",  #629 (line in Coconut source)
    "withNames",  #630 (line in Coconut source)
    "localize",  #631 (line in Coconut source)
    "Subdiagram",  #632 (line in Coconut source)
    "mkSubdiagram",  #633 (line in Coconut source)
    "subPoint",  #634 (line in Coconut source)
    "location",  #635 (line in Coconut source)
    "getSub",  #636 (line in Coconut source)
    "rawSub",  #637 (line in Coconut source)
    "SubMap",  #638 (line in Coconut source)
    "fromNames",  #639 (line in Coconut source)
    "rememberAs",  #640 (line in Coconut source)
    "lookupSub",  #641 (line in Coconut source)
    "atop",  #642 (line in Coconut source)
    "RNode",  #643 (line in Coconut source)
    "RStyle",  #644 (line in Coconut source)
    "RAnnot",  #645 (line in Coconut source)
    "RPrim",  #646 (line in Coconut source)
    "REmpty",  #647 (line in Coconut source)
    "RTree",  #648 (line in Coconut source)
    "Backend",  #649 (line in Coconut source)
    "NullBackend"]  #650 (line in Coconut source)
