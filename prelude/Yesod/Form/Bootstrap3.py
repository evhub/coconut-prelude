#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa3eff58e

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Yesod/Form/Bootstrap3.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Form.Bootstrap3: forms for version 3 of Bootstrap.

    form = liftA2(
        Person,
        areq(textField, bfs("Name")),
        areq(intField, withPlaceholder("42", bfs("Age"))),
    ) <* bootstrapSubmit("Register")
    (result, widget), enctype = await runFormPost(
        renderBootstrap3$(BootstrapBasicForm(), form)
    )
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.deriving import Ord  #16 (line in Coconut source)
from prelude.base.deriving import deriving  #16 (line in Coconut source)
from prelude.base.types import Unit  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import RWST  #18 (line in Coconut source)
from prelude.Data.Maybe import isJust  #19 (line in Coconut source)
from prelude.Text.Blaze.Html import Html  #20 (line in Coconut source)
from prelude.Text.Blaze.Html import toHtml  #20 (line in Coconut source)
from prelude.Text.Blaze.Html.Renderer.Text import renderHtml  #21 (line in Coconut source)
from prelude.Yesod.Core.Types import WidgetFor  #22 (line in Coconut source)
from prelude.Yesod.Core.Widget import whamlet  #23 (line in Coconut source)
from prelude.Yesod.Form.Functions import _alone  #24 (line in Coconut source)
from prelude.Yesod.Form.Functions import addClass  #24 (line in Coconut source)
from prelude.Yesod.Form.Functions import renderWith  #24 (line in Coconut source)
from prelude.Yesod.Form.Types import AForm  #25 (line in Coconut source)
from prelude.Yesod.Form.Types import FieldSettings  #25 (line in Coconut source)
from prelude.Yesod.Form.Types import FieldView  #25 (line in Coconut source)
from prelude.Yesod.Form.Types import FormResult  #25 (line in Coconut source)
from prelude.Yesod.Form.Types import FormSuccess  #25 (line in Coconut source)
from prelude.Yesod.Form.Types import MForm  #25 (line in Coconut source)


# Settings:


@_coconut_tco  #38 (line in Coconut source)
def bfs(msg: T.Any) -> FieldSettings:  #38 (line in Coconut source)
    """
    bfs :: RenderMessage site msg => msg -> FieldSettings site
    -- a field's settings from its label, with the class that Bootstrap wants
    """  #42 (line in Coconut source)
    return _coconut_tail_call_of(FieldSettings)(msg, fsAttrs=[("class", "form-control"),])  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bfs)  #38 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def _with_attr(name: str, value: str, fs: FieldSettings) -> FieldSettings:  #46 (line in Coconut source)
    return _coconut_tail_call_of(fs._replace)(fsAttrs=[(name, value), *fs.fsAttrs])  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_attr)  #46 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def withPlaceholder(placeholder: str, fs: FieldSettings) -> FieldSettings:  #50 (line in Coconut source)
    """
    withPlaceholder :: Text -> FieldSettings site -> FieldSettings site
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(_with_attr)("placeholder", placeholder, fs)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withPlaceholder)  #50 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def withAutofocus(fs: FieldSettings) -> FieldSettings:  #57 (line in Coconut source)
    """
    withAutofocus :: FieldSettings site -> FieldSettings site
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(_with_attr)("autofocus", "autofocus", fs)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withAutofocus)  #57 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def withLargeInput(fs: FieldSettings) -> FieldSettings:  #64 (line in Coconut source)
    """
    withLargeInput :: FieldSettings site -> FieldSettings site
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(fs._replace)(fsAttrs=addClass("input-lg", fs.fsAttrs))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withLargeInput)  #64 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def withSmallInput(fs: FieldSettings) -> FieldSettings:  #71 (line in Coconut source)
    """
    withSmallInput :: FieldSettings site -> FieldSettings site
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(fs._replace)(fsAttrs=addClass("input-sm", fs.fsAttrs))  #75 (line in Coconut source)


# Layouts:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSmallInput)  #71 (line in Coconut source)


@deriving(Ord)  #81 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('BootstrapGridOptions'))  #82 (line in Coconut source)
class _coconut_union_BootstrapGridOptions(_coconut.union_base):  #82 (line in Coconut source)
    """
    data BootstrapGridOptions = ColXs Int | ColSm Int | ColMd Int | ColLg Int
    -- a number of the grid's columns, on screens of a size or larger
    """  #86 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    if TYPE_CHECKING:  #82 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ColXs], _coconut.typing.Type[ColSm], _coconut.typing.Type[ColMd], _coconut.typing.Type[ColLg]], ...]]'  #82 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_BootstrapGridOptions]]'  #82 (line in Coconut source)
    else:  #82 (line in Coconut source)
        _coconut_union_variants = ('ColXs', 'ColSm', 'ColMd', 'ColLg')  #82 (line in Coconut source)
class ColXs(_coconut_union_BootstrapGridOptions, _coconut.NamedTuple("ColXs", [("columns", 'int')]), _coconut.union_variant):  #87 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('columns',)  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        columns: int  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (columns,) = _coconut.data_field_getters(1)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('columns',))  #87 (line in Coconut source)
class ColSm(_coconut_union_BootstrapGridOptions, _coconut.NamedTuple("ColSm", [("columns", 'int')]), _coconut.union_variant):  #88 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('columns',)  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        columns: int  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (columns,) = _coconut.data_field_getters(1)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('columns',))  #88 (line in Coconut source)
class ColMd(_coconut_union_BootstrapGridOptions, _coconut.NamedTuple("ColMd", [("columns", 'int')]), _coconut.union_variant):  #89 (line in Coconut source)
    __slots__ = ()  #89 (line in Coconut source)
    _coconut_is_data = True  #89 (line in Coconut source)
    __match_args__ = ('columns',)  #89 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #89 (line in Coconut source)
    def __eq__(self, other):  #89 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #89 (line in Coconut source)
    def __hash__(self):  #89 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        columns: int  #89 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #89 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #89 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #89 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #89 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #89 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (columns,) = _coconut.data_field_getters(1)  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('columns',))  #89 (line in Coconut source)
class ColLg(_coconut_union_BootstrapGridOptions, _coconut.NamedTuple("ColLg", [("columns", 'int')]), _coconut.union_variant):  #90 (line in Coconut source)
    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ('columns',)  #90 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #90 (line in Coconut source)
    def __eq__(self, other):  #90 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        columns: int  #90 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #90 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #90 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #90 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #90 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #90 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (columns,) = _coconut.data_field_getters(1)  #90 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #90 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('columns',))  #90 (line in Coconut source)


if TYPE_CHECKING:  #82 (line in Coconut source)
    BootstrapGridOptions: _coconut.typing.TypeAlias = ColXs | ColSm | ColMd | ColLg  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    _coconut_union_BootstrapGridOptions.__union_variants__ = (ColXs, ColSm, ColMd, ColLg)  #82 (line in Coconut source)
    _coconut_union_BootstrapGridOptions.__union__ = _coconut_union_BootstrapGridOptions  #82 (line in Coconut source)
    BootstrapGridOptions = _coconut_union_BootstrapGridOptions  #82 (line in Coconut source)

def _class(offset: str, option: BootstrapGridOptions) -> str:  #93 (line in Coconut source)
    """toColumn and toOffset"""  #94 (line in Coconut source)
    return (  #95 (line in Coconut source)
        f"col-{type(option).__name__[len('Col'):].lower()}-{offset}{option.columns}"  #96 (line in Coconut source)
        if option.columns  #97 (line in Coconut source)
        else "")  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_class)  #93 (line in Coconut source)


_SIZES = [ColXs, ColSm, ColMd, ColLg]  #102 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def _added(a: BootstrapGridOptions, b: BootstrapGridOptions) -> BootstrapGridOptions:  #105 (line in Coconut source)
    """addGO: both numbers of columns, on the larger of the two sizes."""  #106 (line in Coconut source)
    return _coconut_tail_call_of(_SIZES[max(_SIZES.index(type(a)), _SIZES.index(type(b)))])(a.columns + b.columns)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_added)  #105 (line in Coconut source)


class _coconut_union_BootstrapFormLayout(_coconut.union_base):  #110 (line in Coconut source)
    """
    data BootstrapFormLayout
        = BootstrapBasicForm
        | BootstrapInlineForm
        | BootstrapHorizontalForm
            { bflLabelOffset :: BootstrapGridOptions
            , bflLabelSize :: BootstrapGridOptions
            , bflInputOffset :: BootstrapGridOptions
            , bflInputSize :: BootstrapGridOptions
            }
    -- with each label above its field; all in one line, without labels, for a
    --  <form> with the class form-inline; or with the labels on the left, for
    --  one with the class form-horizontal
    """  #124 (line in Coconut source)
    __slots__ = ()  #110 (line in Coconut source)
    if TYPE_CHECKING:  #110 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[BootstrapBasicForm], _coconut.typing.Type[BootstrapInlineForm], _coconut.typing.Type[BootstrapHorizontalForm]], ...]]'  #110 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_BootstrapFormLayout]]'  #110 (line in Coconut source)
    else:  #110 (line in Coconut source)
        _coconut_union_variants = ('BootstrapBasicForm', 'BootstrapInlineForm', 'BootstrapHorizontalForm')  #110 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_BootstrapFormLayout = _coconut.class_named(_coconut_py_str('BootstrapFormLayout'))(_coconut_union_BootstrapFormLayout)  #110 (line in Coconut source)
class BootstrapBasicForm(_coconut_union_BootstrapFormLayout, _coconut.collections.namedtuple("BootstrapBasicForm", ()), _coconut.union_variant):  #125 (line in Coconut source)
    __slots__ = ()  #125 (line in Coconut source)
    _coconut_is_data = True  #125 (line in Coconut source)
    __match_args__ = ()  #125 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #125 (line in Coconut source)
    def __eq__(self, other):  #125 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #125 (line in Coconut source)
    def __hash__(self):  #125 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #125 (line in Coconut source)
    if not TYPE_CHECKING:  #125 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #125 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #125 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #125 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #125 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #125 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #125 (line in Coconut source)

class BootstrapInlineForm(_coconut_union_BootstrapFormLayout, _coconut.collections.namedtuple("BootstrapInlineForm", ()), _coconut.union_variant):  #126 (line in Coconut source)
    __slots__ = ()  #126 (line in Coconut source)
    _coconut_is_data = True  #126 (line in Coconut source)
    __match_args__ = ()  #126 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #126 (line in Coconut source)
    def __eq__(self, other):  #126 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #126 (line in Coconut source)
    def __hash__(self):  #126 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #126 (line in Coconut source)
    if not TYPE_CHECKING:  #126 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #126 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #126 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #126 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #126 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #126 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #126 (line in Coconut source)


class BootstrapHorizontalForm(_coconut_union_BootstrapFormLayout, _coconut.NamedTuple("BootstrapHorizontalForm", [("bflLabelOffset", 'BootstrapGridOptions'), ("bflLabelSize", 'BootstrapGridOptions'), ("bflInputOffset", 'BootstrapGridOptions'), ("bflInputSize", 'BootstrapGridOptions')]), _coconut.union_variant):  #128 (line in Coconut source)
    __slots__ = ()  #128 (line in Coconut source)
    _coconut_is_data = True  #128 (line in Coconut source)
    __match_args__ = ('bflLabelOffset', 'bflLabelSize', 'bflInputOffset', 'bflInputSize')  #128 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #128 (line in Coconut source)
    def __eq__(self, other):  #128 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        bflLabelOffset: BootstrapGridOptions  #128 (line in Coconut source)
        bflLabelSize: BootstrapGridOptions  #128 (line in Coconut source)
        bflInputOffset: BootstrapGridOptions  #128 (line in Coconut source)
        bflInputSize: BootstrapGridOptions  #128 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #128 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #128 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #128 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #128 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #128 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bflLabelOffset, bflLabelSize, bflInputOffset, bflInputSize,) = _coconut.data_field_getters(4)  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bflLabelOffset', 'bflLabelSize', 'bflInputOffset', 'bflInputSize'))  #128 (line in Coconut source)


if TYPE_CHECKING:  #110 (line in Coconut source)
    BootstrapFormLayout: _coconut.typing.TypeAlias = BootstrapBasicForm | BootstrapInlineForm | BootstrapHorizontalForm  #110 (line in Coconut source)
else:  #110 (line in Coconut source)
    _coconut_union_BootstrapFormLayout.__union_variants__ = (BootstrapBasicForm, BootstrapInlineForm, BootstrapHorizontalForm)  #110 (line in Coconut source)
    _coconut_union_BootstrapFormLayout.__union__ = _coconut_union_BootstrapFormLayout  #110 (line in Coconut source)
    BootstrapFormLayout = _coconut_union_BootstrapFormLayout  #110 (line in Coconut source)

_SUBMIT_ID = "b:ootstrap___unique__:::::::::::::::::submit-id"  #136 (line in Coconut source)

_BASIC = """
$newline never
#{fragment}
$forall view <- views
  <div .form-group :fvRequired view:.required :not $ fvRequired view:.optional :isJust $ fvErrors view:.has-error>
    $if hasLabel view
      <label :isInline:.sr-only :isBlank (fvLabel view):.sr-only for=#{fvId view}>#{fvLabel view}
    ^{fvInput view}
    ^{helpWidget view}
"""  #147 (line in Coconut source)

_HORIZONTAL = """
$newline never
#{fragment}
$forall view <- views
  <div .form-group :fvRequired view:.required :not $ fvRequired view:.optional :isJust $ fvErrors view:.has-error>
    $if hasLabel view
      <label :isBlank (fvLabel view):.sr-only .control-label .#{labelOffset} .#{labelSize} for=#{fvId view}>#{fvLabel view}
      <div .#{inputOffset} .#{inputSize}>
        ^{fvInput view}
        ^{helpWidget view}
    $else
      <div .#{submitOffset} .#{inputSize}>
        ^{fvInput view}
        ^{helpWidget view}
"""  #163 (line in Coconut source)

_HELP = """
$maybe tt <- fvTooltip view
  <span .help-block>#{tt}
$maybe err <- fvErrors view
  <span .help-block .error-block>#{err}
"""  #170 (line in Coconut source)

_NAMES = _coconut_frozendict({"isJust": isJust,  #172 (line in Coconut source)
    "hasLabel": lambda view: view.fvId != _SUBMIT_ID,  #174 (line in Coconut source)
    "isBlank": lambda label: not renderHtml(label),  #175 (line in Coconut source)
    "helpWidget": lambda view: whamlet(_HELP, view=view)})  #176 (line in Coconut source)


if TYPE_CHECKING:  #180 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #180 (line in Coconut source)
    @_coconut_tco  #180 (line in Coconut source)
    def renderBootstrap3(layout: BootstrapFormLayout, form: AForm[T.Any, _coconut_typevar_A_0], fragment: Html) -> MForm[T.Any, (_coconut.typing.Tuple[FormResult[_coconut_typevar_A_0], WidgetFor[T.Any, Unit]])]:  #180 (line in Coconut source)
        """
    renderBootstrap3 :: Monad m => BootstrapFormLayout -> FormRender m a
    """  #180 (line in Coconut source)

        if _coconut.isinstance(layout, BootstrapHorizontalForm):  #189 (line in Coconut source)
            l_offset = layout.bflLabelOffset  #189 (line in Coconut source)
            l_size = layout.bflLabelSize  #189 (line in Coconut source)
            i_offset = layout.bflInputOffset  #189 (line in Coconut source)
            i_size = layout.bflInputSize  #189 (line in Coconut source)
            return renderWith(_HORIZONTAL, form, fragment,  #190 (line in Coconut source)
                _coconut_frozendict({**_NAMES,  #191 (line in Coconut source)
                "labelOffset": _class("offset-", l_offset),  #192 (line in Coconut source)
                "labelSize": _class("", l_size),  #193 (line in Coconut source)
                "inputOffset": _class("offset-", i_offset),  #194 (line in Coconut source)
                "inputSize": _class("", i_size),  #195 (line in Coconut source)
                "submitOffset": _class(  #196 (line in Coconut source)
                    "offset-", _added(i_offset, _added(l_offset, l_size)))}))  #197 (line in Coconut source)
        return renderWith(_BASIC, form, fragment,  #200 (line in Coconut source)
            _coconut_frozendict({**_NAMES,  #201 (line in Coconut source)
            "isInline": layout == BootstrapInlineForm()}))  #202 (line in Coconut source)


# Buttons:


else:  #180 (line in Coconut source)
    @_coconut_tco  #180 (line in Coconut source)
    @_coconut_match_params('0 layout, form, fragment', {"layout": 'BootstrapFormLayout', "fragment": 'Html'})  #180 (line in Coconut source)
    def renderBootstrap3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #180 (line in Coconut source)
        """
    renderBootstrap3 :: Monad m => BootstrapFormLayout -> FormRender m a
    """  #180 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #180 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #180 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #180 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #180 (line in Coconut source)
        if not _coconut_match_check_0:  #189 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #189 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("form" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("fragment" in _coconut_match_kwargs)):  #189 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #189 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("form")  #189 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("fragment")  #189 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, BootstrapHorizontalForm):  #189 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is BootstrapHorizontalForm and _coconut.len(_coconut_match_temp_0) == 4 else _coconut_match_data_fields(_coconut_match_temp_0, BootstrapHorizontalForm, 'BootstrapHorizontalForm', 4)  #189 (line in Coconut source)
                    _coconut_match_set_name_form = _coconut_match_temp_1  #189 (line in Coconut source)
                    _coconut_match_set_name_fragment = _coconut_match_temp_2  #189 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #189 (line in Coconut source)
                        _coconut_match_set_name_l_offset = _coconut_match_temp_3[0]  #189 (line in Coconut source)
                        _coconut_match_set_name_l_size = _coconut_match_temp_3[1]  #189 (line in Coconut source)
                        _coconut_match_set_name_i_offset = _coconut_match_temp_3[2]  #189 (line in Coconut source)
                        _coconut_match_set_name_i_size = _coconut_match_temp_3[3]  #189 (line in Coconut source)
                        if not _coconut_match_kwargs:  #189 (line in Coconut source)
                            _coconut_match_check_0 = True  #189 (line in Coconut source)
            if _coconut_match_check_0:  #189 (line in Coconut source)
                l_offset = _coconut_match_set_name_l_offset  #189 (line in Coconut source)
                l_size = _coconut_match_set_name_l_size  #189 (line in Coconut source)
                i_offset = _coconut_match_set_name_i_offset  #189 (line in Coconut source)
                i_size = _coconut_match_set_name_i_size  #189 (line in Coconut source)
                form = _coconut_match_set_name_form  #189 (line in Coconut source)
                fragment = _coconut_match_set_name_fragment  #189 (line in Coconut source)

                return _coconut_tail_call_of(renderWith)(_HORIZONTAL, form, fragment,  #190 (line in Coconut source)
                    _coconut_frozendict({**_NAMES,  #191 (line in Coconut source)
                    "labelOffset": _class("offset-", l_offset),  #192 (line in Coconut source)
                    "labelSize": _class("", l_size),  #193 (line in Coconut source)
                    "inputOffset": _class("offset-", i_offset),  #194 (line in Coconut source)
                    "inputSize": _class("", i_size),  #195 (line in Coconut source)
                    "submitOffset": _class(  #196 (line in Coconut source)
                        "offset-", _added(i_offset, _added(l_offset, l_size)))}))  #197 (line in Coconut source)

        if not _coconut_match_check_0:  #200 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #200 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("layout" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("form" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("fragment" in _coconut_match_kwargs)):  #200 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("layout")  #200 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("form")  #200 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("fragment")  #200 (line in Coconut source)
                _coconut_match_set_name_layout = _coconut_match_temp_4  #200 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_match_temp_5  #200 (line in Coconut source)
                _coconut_match_set_name_fragment = _coconut_match_temp_6  #200 (line in Coconut source)
                if not _coconut_match_kwargs:  #200 (line in Coconut source)
                    _coconut_match_check_0 = True  #200 (line in Coconut source)
            if _coconut_match_check_0:  #200 (line in Coconut source)
                layout = _coconut_match_set_name_layout  #200 (line in Coconut source)
                form = _coconut_match_set_name_form  #200 (line in Coconut source)
                fragment = _coconut_match_set_name_fragment  #200 (line in Coconut source)

                return _coconut_tail_call_of(renderWith)(_BASIC, form, fragment,  #200 (line in Coconut source)
                    _coconut_frozendict({**_NAMES,  #201 (line in Coconut source)
                    "isInline": layout == BootstrapInlineForm()}))  #202 (line in Coconut source)






        if _coconut_match_check_0 is False:  #180 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def renderBootstrap3[A]', _coconut_match_args, _coconut_match_kwargs)  #180 (line in Coconut source)




class BootstrapSubmit(_coconut.NamedTuple("BootstrapSubmit", [("bsValue", 'T.Any'), ("bsClasses", 'str'), ("bsAttrs", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]')])):  #209 (line in Coconut source)
    """
    data BootstrapSubmit msg = BootstrapSubmit
        { bsValue :: msg
        , bsClasses :: Text
        , bsAttrs :: [(Text, Text)]
        }
    -- a button, which can be just what it says
    """  #221 (line in Coconut source)


    __slots__ = ()  #209 (line in Coconut source)
    _coconut_is_data = True  #209 (line in Coconut source)
    __match_args__ = ('bsValue', 'bsClasses', 'bsAttrs')  #209 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #209 (line in Coconut source)
    def __eq__(self, other):  #209 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #209 (line in Coconut source)
    def __hash__(self):  #209 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #209 (line in Coconut source)
    if not TYPE_CHECKING:  #209 (line in Coconut source)
        bsValue: T.Any  #209 (line in Coconut source)
        bsClasses: str  #209 (line in Coconut source)
        bsAttrs: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]  #209 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #209 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #209 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #209 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #209 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #209 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bsValue, bsClasses, bsAttrs,) = _coconut.data_field_getters(3)  #209 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #209 (line in Coconut source)
    def __new__(cls,  #209 (line in Coconut source)
        bsValue: T.Any,  #210 (line in Coconut source)
        bsClasses: str=" btn-default ",  #211 (line in Coconut source)
        bsAttrs: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]=()):  #212 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (bsValue, bsClasses, bsAttrs))  #209 (line in Coconut source)
    if not TYPE_CHECKING:  #209 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1]}  #209 (line in Coconut source)
        _field_defaults = {"bsClasses": __new__.__defaults__[0], "bsAttrs": __new__.__defaults__[1]}  #209 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bsValue', 'bsClasses', 'bsAttrs'))  #209 (line in Coconut source)

@_coconut_tco  #224 (line in Coconut source)
def bootstrapSubmit(submit: _coconut.typing.Union[BootstrapSubmit, str]) -> AForm[T.Any, Unit]:  #224 (line in Coconut source)
    """
    bootstrapSubmit :: (RenderMessage site msg, HandlerSite m ~ site, MonadHandler m) => BootstrapSubmit msg -> AForm m ()
    -- a button that sends the form
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(_alone)(mbootstrapSubmit(submit))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bootstrapSubmit)  #224 (line in Coconut source)


if TYPE_CHECKING:  #232 (line in Coconut source)
    @_coconut_tco  #232 (line in Coconut source)
    def mbootstrapSubmit(submit: _coconut.typing.Union[BootstrapSubmit, str]) -> MForm[T.Any, (_coconut.typing.Tuple[FormResult[Unit], FieldView])]:  #232 (line in Coconut source)
        """
    mbootstrapSubmit ::
        (RenderMessage site msg, HandlerSite m ~ site, MonadHandler m)
        => BootstrapSubmit msg -> MForm m (FormResult (), FieldView site)
    """  #232 (line in Coconut source)

        if _coconut.isinstance(submit, BootstrapSubmit):  #239 (line in Coconut source)
            _coconut_case_msg_0 = submit.bsValue  #239 (line in Coconut source)
            classes = submit.bsClasses  #239 (line in Coconut source)
            attrs = submit.bsAttrs  #239 (line in Coconut source)
            return RWST.__pure__((  #239 (line in Coconut source)
                FormSuccess(()),  #240 (line in Coconut source)
                FieldView(  #241 (line in Coconut source)
                    fvLabel=toHtml(""),  #242 (line in Coconut source)
                    fvTooltip=nothing,  #243 (line in Coconut source)
                    fvId=_SUBMIT_ID,  #244 (line in Coconut source)
                    fvInput=whamlet(  #245 (line in Coconut source)
                        '<button class="btn #{classes}" type=submit *{attrs}>_{msg}',  #246 (line in Coconut source)
                        classes=classes,  #247 (line in Coconut source)
                        attrs=attrs,  #248 (line in Coconut source)
                        msg=_coconut_case_msg_0),  #249 (line in Coconut source)
                    fvErrors=nothing,  #251 (line in Coconut source)
                    fvRequired=False)))  #252 (line in Coconut source)
        _coconut_case_msg_1 = submit  #255 (line in Coconut source)
        return mbootstrapSubmit(BootstrapSubmit(_coconut_case_msg_1))  #255 (line in Coconut source)


else:  #232 (line in Coconut source)
    @_coconut_tco  #232 (line in Coconut source)
    @_coconut_match_params('1 submit', {"submit": '_coconut.typing.Union[BootstrapSubmit, str]', "return": 'MForm[T.Any, (_coconut.typing.Tuple[FormResult[Unit], FieldView])]'})  #232 (line in Coconut source)
    def mbootstrapSubmit(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #232 (line in Coconut source)
        """
    mbootstrapSubmit ::
        (RenderMessage site msg, HandlerSite m ~ site, MonadHandler m)
        => BootstrapSubmit msg -> MForm m (FormResult (), FieldView site)
    """  #232 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #232 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #232 (line in Coconut source)
        while True:  #232 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #232 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #232 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #232 (line in Coconut source)
            if not _coconut_match_check_1:  #239 (line in Coconut source)
                if _coconut_match_args_len == 1:  #239 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #239 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, BootstrapSubmit):  #239 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is BootstrapSubmit and _coconut.len(_coconut_match_temp_7) == 3 else _coconut_match_data_fields(_coconut_match_temp_7, BootstrapSubmit, 'BootstrapSubmit', 3)  #239 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #239 (line in Coconut source)
                            _coconut_match_set_name_msg = _coconut_match_temp_8[0]  #239 (line in Coconut source)
                            _coconut_match_set_name_classes = _coconut_match_temp_8[1]  #239 (line in Coconut source)
                            _coconut_match_set_name_attrs = _coconut_match_temp_8[2]  #239 (line in Coconut source)
                            if not _coconut_match_kwargs:  #239 (line in Coconut source)
                                _coconut_match_check_1 = True  #239 (line in Coconut source)
                if _coconut_match_check_1:  #239 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #239 (line in Coconut source)
                    classes = _coconut_match_set_name_classes  #239 (line in Coconut source)
                    attrs = _coconut_match_set_name_attrs  #239 (line in Coconut source)

                    return _coconut_tail_call_of(RWST.__pure__)((  #239 (line in Coconut source)
                        FormSuccess(()),  #240 (line in Coconut source)
                        FieldView(  #241 (line in Coconut source)
                            fvLabel=toHtml(""),  #242 (line in Coconut source)
                            fvTooltip=nothing,  #243 (line in Coconut source)
                            fvId=_SUBMIT_ID,  #244 (line in Coconut source)
                            fvInput=whamlet(  #245 (line in Coconut source)
                                '<button class="btn #{classes}" type=submit *{attrs}>_{msg}',  #246 (line in Coconut source)
                                classes=classes,  #247 (line in Coconut source)
                                attrs=attrs,  #248 (line in Coconut source)
                                msg=msg),  #249 (line in Coconut source)
                            fvErrors=nothing,  #251 (line in Coconut source)
                            fvRequired=False)))  #252 (line in Coconut source)

            if not _coconut_match_check_1:  #255 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)):  #255 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #255 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_9  #255 (line in Coconut source)
                    if not _coconut_match_kwargs:  #255 (line in Coconut source)
                        _coconut_match_check_1 = True  #255 (line in Coconut source)
                if _coconut_match_check_1:  #255 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #255 (line in Coconut source)

                    try:  #255 (line in Coconut source)
                        _coconut_tre_check_0 = mbootstrapSubmit is _coconut_recursive_func_0  #255 (line in Coconut source)
                    except _coconut.NameError:  #255 (line in Coconut source)
                        _coconut_tre_check_0 = False  #255 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #255 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(BootstrapSubmit(msg))  #255 (line in Coconut source)
                        continue  #255 (line in Coconut source)
                    else:  #255 (line in Coconut source)
                        return _coconut_tail_call_of(mbootstrapSubmit)(BootstrapSubmit(msg))  #255 (line in Coconut source)




            if _coconut_match_check_1 is False:  #232 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def mbootstrapSubmit', _coconut_match_args, _coconut_match_kwargs)  #232 (line in Coconut source)
            return None  #232 (line in Coconut source)

    _coconut_recursive_func_0 = mbootstrapSubmit  #232 (line in Coconut source)



__all__ = [  #258 (line in Coconut source)
    "renderBootstrap3",  #259 (line in Coconut source)
    "BootstrapFormLayout",  #260 (line in Coconut source)
    "BootstrapBasicForm",  #261 (line in Coconut source)
    "BootstrapInlineForm",  #262 (line in Coconut source)
    "BootstrapHorizontalForm",  #263 (line in Coconut source)
    "BootstrapGridOptions",  #264 (line in Coconut source)
    "ColXs",  #265 (line in Coconut source)
    "ColSm",  #266 (line in Coconut source)
    "ColMd",  #267 (line in Coconut source)
    "ColLg",  #268 (line in Coconut source)
    "bfs",  #269 (line in Coconut source)
    "withPlaceholder",  #270 (line in Coconut source)
    "withAutofocus",  #271 (line in Coconut source)
    "withLargeInput",  #272 (line in Coconut source)
    "withSmallInput",  #273 (line in Coconut source)
    "bootstrapSubmit",  #274 (line in Coconut source)
    "mbootstrapSubmit",  #275 (line in Coconut source)
    "BootstrapSubmit"]  #276 (line in Coconut source)
