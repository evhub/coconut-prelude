#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1b9b193c

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Text/XML/Stream/Render.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.XML.Stream.Render (from the xml-conduit package): writing XML as a stream of events.

    runConduitPure(
        document(tag("a", attr("href", "/?x=1&y=2"), content("1 < 2")))
        .| renderText(RenderSettings())
        .| C.fold
    )
    # '<?xml version="1.0" encoding="UTF-8"?><a href="/?x=1&amp;y=2">1 &lt; 2</a>'
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
from functools import partial as _partial  #13 (line in Coconut source)

from prelude.base.classes import asTypeOf  #15 (line in Coconut source)
from prelude.base.classes import seqM  #15 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Unit  #16 (line in Coconut source)
from prelude.base.types import maybe  #16 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder  #17 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #17 (line in Coconut source)
from prelude.Data.Conduit import Conduit  #18 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  #18 (line in Coconut source)
from prelude.Data.Conduit import fuse  #18 (line in Coconut source)
from prelude.Data.Conduit import yield_  #18 (line in Coconut source)
import prelude.Data.Conduit.Combinators as _C  #19 (line in Coconut source)
from prelude.Data.XML.Types import Attributes as _Attributes  #20 (line in Coconut source)
from prelude.Data.XML.Types import ContentText  #20 (line in Coconut source)
from prelude.Data.XML.Types import Event  #20 (line in Coconut source)
from prelude.Data.XML.Types import EventBeginDocument  #20 (line in Coconut source)
from prelude.Data.XML.Types import EventBeginElement  #20 (line in Coconut source)
from prelude.Data.XML.Types import EventContent  #20 (line in Coconut source)
from prelude.Data.XML.Types import EventEndDocument  #20 (line in Coconut source)
from prelude.Data.XML.Types import EventEndElement  #20 (line in Coconut source)
from prelude.Data.XML.Types import Name  #20 (line in Coconut source)
from prelude.Data.XML.Types import toName  #20 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import RenderSettings  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import _AttrOrder  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import _no_rendering  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import _render  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.Text.XML.Stream.Parse import _stepping  #33 (line in Coconut source)


def orderAttrs(spec: _coconut.typing.Iterable[(_coconut.typing.Tuple[(_coconut.typing.Union[Name, str]), _coconut.typing.Sequence[(_coconut.typing.Union[Name, str])]])]) -> _AttrOrder:  #36 (line in Coconut source)
    """
    orderAttrs :: [(Name, [Name])] -> Name -> Map Name Text -> [(Name, Text)]
    -- an rsAttrOrder, from the names of elements, and of the attributes that
    --  come first in each
    """  #41 (line in Coconut source)
    return _coconut_partial(_ordered, {toName(name): list(map(toName, names)) for name, names in spec})  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orderAttrs)  #36 (line in Coconut source)


def _ordered(  #45 (line in Coconut source)
    spec: T.Mapping[Name, T.List[Name]],  #46 (line in Coconut source)
    name: Name,  #47 (line in Coconut source)
    attributes: T.Mapping[Name, str]  #48 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[Name, str])]:  #49 (line in Coconut source)
    _coconut_where_first_0 = spec.get(name, [])  #53 (line in Coconut source)


    return [*((key, attributes[key]) for key in _coconut_where_first_0 if key in attributes),  #50 (line in Coconut source)
        *(sorted(((key, value) for key, value in attributes.items() if key not in _coconut_where_first_0)))]  #51 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ordered)  #45 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def renderText(settings: RenderSettings) -> Conduit[Event, str]:  #56 (line in Coconut source)
    """
    renderText :: (PrimMonad m, MonadThrow m) => RenderSettings -> ConduitT Event Text m ()
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(_stepping(_partial(_render, settings), _no_rendering), _C.filter(bool))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderText)  #56 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def renderBytes(settings: RenderSettings) -> Conduit[Event, bytes]:  #63 (line in Coconut source)
    """
    renderBytes :: PrimMonad m => RenderSettings -> ConduitT Event ByteString m ()
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(renderText(settings), _C.map(((lambda _coconut_obj: _coconut_obj.encode()) if TYPE_CHECKING else _coconut.operator.methodcaller("encode"))))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderBytes)  #63 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def renderBuilder(settings: RenderSettings) -> Conduit[Event, Builder]:  #70 (line in Coconut source)
    """
    renderBuilder :: Monad m => RenderSettings -> ConduitT Event Builder m ()
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(renderBytes(settings), _C.map(byteString))  #74 (line in Coconut source)


# Making events:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderBuilder)  #70 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def document(inside: ConduitT[T.Any, Event, T.Any]) -> ConduitT[T.Any, Event, Unit]:  #80 (line in Coconut source)
    """
    document :: Monad m => ConduitT i Event m () -> ConduitT i Event m ()
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of((seqM))((seqM)(yield_(EventBeginDocument()), inside), yield_(EventEndDocument()))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(document)  #80 (line in Coconut source)


class Attributes(_coconut.NamedTuple("Attributes", [("attributes", '_Attributes')])):  #87 (line in Coconut source)
    """
    data Attributes
    -- some attributes, made by attr, that go together with (<>)
    """  #91 (line in Coconut source)

    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('attributes',)  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        attributes: _Attributes  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (attributes,) = _coconut.data_field_getters(1)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)

    def __mappend__(self, other: Attributes) -> Attributes:  #93 (line in Coconut source)
        return Attributes(  #93 (line in Coconut source)
            (*self.attributes, *other.attributes))  #94 (line in Coconut source)


    @staticmethod  #97 (line in Coconut source)
    def __mempty__() -> Attributes:  #98 (line in Coconut source)
        return noAttributes  #98 (line in Coconut source)


    #: mempty :: Attributes

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('attributes',))  #98 (line in Coconut source)

noAttributes: Attributes = Attributes(())  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #102 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def tag(  #105 (line in Coconut source)
    name: _coconut.typing.Union[Name, str],  #106 (line in Coconut source)
    attributes: Attributes,  #107 (line in Coconut source)
    inside: ConduitT[T.Any, Event, T.Any]  #108 (line in Coconut source)
    ) -> ConduitT[T.Any, Event, Unit]:  #109 (line in Coconut source)
    """
    tag :: Monad m => Name -> Attributes -> ConduitT i Event m () -> ConduitT i Event m ()
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(  #113 (line in Coconut source)
        (seqM)(  #119 (line in Coconut source)
        yield_(  #114 (line in Coconut source)
            EventBeginElement(  #115 (line in Coconut source)
                toName(name), ((asTypeOf)(attributes, noAttributes)).attributes)),  #116 (line in Coconut source)
        inside),  #119 (line in Coconut source)
        yield_(EventEndElement(toName(name))))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tag)  #105 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def content(text: str) -> ConduitT[T.Any, Event, Unit]:  #124 (line in Coconut source)
    """
    content :: Monad m => Text -> ConduitT i Event m ()
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(yield_)(EventContent(ContentText(text)))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(content)  #124 (line in Coconut source)


def attr(name: _coconut.typing.Union[Name, str], value: str) -> Attributes:  #131 (line in Coconut source)
    """
    attr :: Name -> Text -> Attributes
    """  #134 (line in Coconut source)
    return Attributes([(toName(name), [ContentText(value),]),])  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attr)  #131 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def optionalAttr(name: _coconut.typing.Union[Name, str], value: Maybe[str]) -> Attributes:  #138 (line in Coconut source)
    """
    optionalAttr :: Name -> Maybe Text -> Attributes
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(noAttributes, _coconut_partial(attr, name), value)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionalAttr)  #138 (line in Coconut source)


__all__ = [  #145 (line in Coconut source)
    "RenderSettings",  #146 (line in Coconut source)
    "orderAttrs",  #147 (line in Coconut source)
    "renderText",  #148 (line in Coconut source)
    "renderBytes",  #149 (line in Coconut source)
    "renderBuilder",  #150 (line in Coconut source)
    "document",  #151 (line in Coconut source)
    "Attributes",  #152 (line in Coconut source)
    "noAttributes",  #153 (line in Coconut source)
    "tag",  #154 (line in Coconut source)
    "content",  #155 (line in Coconut source)
    "attr",  #156 (line in Coconut source)
    "optionalAttr"]  #157 (line in Coconut source)
