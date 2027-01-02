#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3d4b25a6

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Yesod/Core/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Core.Types: what Yesod.Core is made of. Most sites only need
prelude.Yesod.Core, which has the types that they use.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



from functools import wraps  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import ByType  #9 (line in Coconut source)
from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.classes import liftIO  #9 (line in Coconut source)
from prelude.base.classes import seqM  #9 (line in Coconut source)
from prelude.base.deriving import deriving  #10 (line in Coconut source)
from prelude.base.deriving import Read  #10 (line in Coconut source)
from prelude.base.instances import defines  #11 (line in Coconut source)
from prelude.base.instances import method  #11 (line in Coconut source)
from prelude.base.instances import noInstance  #11 (line in Coconut source)
from prelude.base.io import IO  #12 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.Control.Exception import throwIO  #14 (line in Coconut source)
from prelude.Control.Monad.Logger import LogFunc  #15 (line in Coconut source)
from prelude.Control.Monad.Logger import LogLevel  #15 (line in Coconut source)
from prelude.Control.Monad.Logger import LogSource  #15 (line in Coconut source)
from prelude.Control.Monad.Logger import SrcLoc  #15 (line in Coconut source)
from prelude.Control.Monad.Newtype import MonadNewtype  #16 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import InternalState  #18 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import runInternalState  #18 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder  #22 (line in Coconut source)
from prelude.Data.CaseInsensitive import CI  #23 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  #24 (line in Coconut source)
from prelude.Data.IORef import IORef  #25 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #25 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #26 (line in Coconut source)
from prelude.Network.HTTP.Types import Status  #27 (line in Coconut source)
from prelude.Network.Wai.Internal import Application  #28 (line in Coconut source)
from prelude.Network.Wai.Internal import FilePart  #28 (line in Coconut source)
from prelude.Network.Wai.Internal import Request  #28 (line in Coconut source)
from prelude.Network.Wai.Internal import RequestBodyLength  #28 (line in Coconut source)
from prelude.Network.Wai.Internal import Response  #28 (line in Coconut source)
from prelude.System.Log.FastLogger import LoggerSet  #35 (line in Coconut source)
from prelude.System.Log.FastLogger import pushLogStr  #35 (line in Coconut source)
from prelude.Text.Blaze.Html import Html  #36 (line in Coconut source)
from prelude.Text.Blaze.Html import toHtml  #36 (line in Coconut source)
from prelude.Text.Hamlet import HtmlUrl  #37 (line in Coconut source)
from prelude.Text.Hamlet import Render  #37 (line in Coconut source)
from prelude.Text.Julius import Javascript  #38 (line in Coconut source)
from prelude.Web.Cookie import SetCookie  #39 (line in Coconut source)


# Responses:


#: type ContentType = ByteString
if TYPE_CHECKING:  #46 (line in Coconut source)
    ContentType = _coconut.TypeAliasType("ContentType", 'bytes')  # type: _coconut.typing.TypeAlias  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    ContentType = _coconut_type_alias('ContentType', 'bytes', _coconut.globals())  #46 (line in Coconut source)



class _coconut_union_Content(_coconut.union_base):  #49 (line in Coconut source)
    """
    data Content
        = ContentBuilder Builder (Maybe Int)
        | ContentSource (ConduitT () (Flush Builder) (ResourceT IO) ())
        | ContentFile FilePath (Maybe FilePart)
        | ContentDontEvaluate Content
    -- a response's body: in memory (with its length, if that's known), made as
    --  it's sent, or from a file
    """  #58 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    if TYPE_CHECKING:  #49 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ContentBuilder], _coconut.typing.Type[ContentSource], _coconut.typing.Type[ContentFile], _coconut.typing.Type[ContentDontEvaluate]], ...]]'  #49 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Content]]'  #49 (line in Coconut source)
    else:  #49 (line in Coconut source)
        _coconut_union_variants = ('ContentBuilder', 'ContentSource', 'ContentFile', 'ContentDontEvaluate')  #49 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Content = _coconut.class_named(_coconut_py_str('Content'))(_coconut_union_Content)  #49 (line in Coconut source)
class ContentBuilder(_coconut_union_Content, _coconut.NamedTuple("ContentBuilder", [("builder", 'Builder'), ("length", 'Maybe[int]')]), _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('builder', 'length')  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        builder: Builder  #59 (line in Coconut source)
        length: Maybe[int]  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (builder, length,) = _coconut.data_field_getters(2)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('builder', 'length'))  #59 (line in Coconut source)
class ContentSource(_coconut_union_Content, _coconut.NamedTuple("ContentSource", [("source", 'ConduitT[T.Any, T.Any, Unit]')]), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('source',)  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        source: ConduitT[T.Any, T.Any, Unit]  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (source,) = _coconut.data_field_getters(1)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('source',))  #60 (line in Coconut source)
class ContentFile(_coconut_union_Content, _coconut.NamedTuple("ContentFile", [("path", 'str'), ("part", 'Maybe[FilePart]')]), _coconut.union_variant):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('path', 'part')  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        path: str  #61 (line in Coconut source)
        part: Maybe[FilePart]  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path, part,) = _coconut.data_field_getters(2)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path', 'part'))  #61 (line in Coconut source)
class ContentDontEvaluate(_coconut_union_Content, _coconut.NamedTuple("ContentDontEvaluate", [("content", 'Content')]), _coconut.union_variant):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('content',)  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        content: Content  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (content,) = _coconut.data_field_getters(1)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('content',))  #62 (line in Coconut source)


if TYPE_CHECKING:  #49 (line in Coconut source)
    Content: _coconut.typing.TypeAlias = ContentBuilder | ContentSource | ContentFile | ContentDontEvaluate  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    _coconut_union_Content.__union_variants__ = (ContentBuilder, ContentSource, ContentFile, ContentDontEvaluate)  #49 (line in Coconut source)
    _coconut_union_Content.__union__ = _coconut_union_Content  #49 (line in Coconut source)
    Content = _coconut_union_Content  #49 (line in Coconut source)

class TypedContent(_coconut.NamedTuple("TypedContent", [("contentType", 'ContentType'), ("content", 'Content')])):  #65 (line in Coconut source)
    """
    data TypedContent = TypedContent ContentType Content
    """  #68 (line in Coconut source)


    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('contentType', 'content')  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        contentType: ContentType  #65 (line in Coconut source)
        content: Content  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (contentType, content,) = _coconut.data_field_getters(2)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('contentType', 'content'))  #65 (line in Coconut source)

@deriving(Read)  #71 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('ErrorResponse'))  #72 (line in Coconut source)
class _coconut_union_ErrorResponse(_coconut.union_base):  #72 (line in Coconut source)
    """
    data ErrorResponse
        = NotFound
        | InternalError Text
        | InvalidArgs [Text]
        | NotAuthenticated
        | PermissionDenied Text
        | BadMethod Method
    -- what can go wrong, which a site's __errorHandler__ makes pages from
    """  #82 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    if TYPE_CHECKING:  #72 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NotFound], _coconut.typing.Type[InternalError], _coconut.typing.Type[InvalidArgs], _coconut.typing.Type[NotAuthenticated], _coconut.typing.Type[PermissionDenied], _coconut.typing.Type[BadMethod]], ...]]'  #72 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ErrorResponse]]'  #72 (line in Coconut source)
    else:  #72 (line in Coconut source)
        _coconut_union_variants = ('NotFound', 'InternalError', 'InvalidArgs', 'NotAuthenticated', 'PermissionDenied', 'BadMethod')  #72 (line in Coconut source)
class NotFound(_coconut_union_ErrorResponse, _coconut.collections.namedtuple("NotFound", ()), _coconut.union_variant):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ()  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)

class InternalError(_coconut_union_ErrorResponse, _coconut.NamedTuple("InternalError", [("message", 'str')]), _coconut.union_variant):  #84 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ('message',)  #84 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        message: str  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #84 (line in Coconut source)
class InvalidArgs(_coconut_union_ErrorResponse, _coconut.NamedTuple("InvalidArgs", [("messages", '_coconut.typing.Sequence[str]')]), _coconut.union_variant):  #85 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('messages',)  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        messages: _coconut.typing.Sequence[str]  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (messages,) = _coconut.data_field_getters(1)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('messages',))  #85 (line in Coconut source)
class NotAuthenticated(_coconut_union_ErrorResponse, _coconut.collections.namedtuple("NotAuthenticated", ()), _coconut.union_variant):  #86 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ()  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)

class PermissionDenied(_coconut_union_ErrorResponse, _coconut.NamedTuple("PermissionDenied", [("reason", 'str')]), _coconut.union_variant):  #87 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('reason',)  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        reason: str  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reason,) = _coconut.data_field_getters(1)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reason',))  #87 (line in Coconut source)
class BadMethod(_coconut_union_ErrorResponse, _coconut.NamedTuple("BadMethod", [("method", 'bytes')]), _coconut.union_variant):  #88 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('method',)  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        method: bytes  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method,) = _coconut.data_field_getters(1)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method',))  #88 (line in Coconut source)


if TYPE_CHECKING:  #72 (line in Coconut source)
    ErrorResponse: _coconut.typing.TypeAlias = NotFound | InternalError | InvalidArgs | NotAuthenticated | PermissionDenied | BadMethod  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    _coconut_union_ErrorResponse.__union_variants__ = (NotFound, InternalError, InvalidArgs, NotAuthenticated, PermissionDenied, BadMethod)  #72 (line in Coconut source)
    _coconut_union_ErrorResponse.__union__ = _coconut_union_ErrorResponse  #72 (line in Coconut source)
    ErrorResponse = _coconut_union_ErrorResponse  #72 (line in Coconut source)

class _coconut_union_HandlerContents(_coconut.union_base):  #91 (line in Coconut source)
    """
    data HandlerContents
        = HCContent Status TypedContent
        | HCError ErrorResponse
        | HCSendFile ContentType FilePath (Maybe FilePart)
        | HCRedirect Status Text
        | HCCreated Text
        | HCWai Response
        | HCWaiApp Application
    -- how a handler ended
    """  #102 (line in Coconut source)
    __slots__ = ()  #91 (line in Coconut source)
    if TYPE_CHECKING:  #91 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[HCContent], _coconut.typing.Type[HCError], _coconut.typing.Type[HCSendFile], _coconut.typing.Type[HCRedirect], _coconut.typing.Type[HCCreated], _coconut.typing.Type[HCWai], _coconut.typing.Type[HCWaiApp]], ...]]'  #91 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_HandlerContents]]'  #91 (line in Coconut source)
    else:  #91 (line in Coconut source)
        _coconut_union_variants = ('HCContent', 'HCError', 'HCSendFile', 'HCRedirect', 'HCCreated', 'HCWai', 'HCWaiApp')  #91 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_HandlerContents = _coconut.class_named(_coconut_py_str('HandlerContents'))(_coconut_union_HandlerContents)  #91 (line in Coconut source)
class HCContent(_coconut_union_HandlerContents, _coconut.NamedTuple("HCContent", [("status", 'Status'), ("content", 'TypedContent')]), _coconut.union_variant):  #103 (line in Coconut source)
    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ('status', 'content')  #103 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        status: Status  #103 (line in Coconut source)
        content: TypedContent  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (status, content,) = _coconut.data_field_getters(2)  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('status', 'content'))  #103 (line in Coconut source)
class HCError(_coconut_union_HandlerContents, _coconut.NamedTuple("HCError", [("error", 'ErrorResponse')]), _coconut.union_variant):  #104 (line in Coconut source)
    __slots__ = ()  #104 (line in Coconut source)
    _coconut_is_data = True  #104 (line in Coconut source)
    __match_args__ = ('error',)  #104 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #104 (line in Coconut source)
    def __eq__(self, other):  #104 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #104 (line in Coconut source)
    def __hash__(self):  #104 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #104 (line in Coconut source)
    if not TYPE_CHECKING:  #104 (line in Coconut source)
        error: ErrorResponse  #104 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #104 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #104 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #104 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #104 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #104 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (error,) = _coconut.data_field_getters(1)  #104 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #104 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('error',))  #104 (line in Coconut source)
class HCSendFile(_coconut_union_HandlerContents, _coconut.NamedTuple("HCSendFile", [("contentType", 'ContentType'), ("path", 'str'), ("part", 'Maybe[FilePart]')]), _coconut.union_variant):  #105 (line in Coconut source)
    __slots__ = ()  #105 (line in Coconut source)
    _coconut_is_data = True  #105 (line in Coconut source)
    __match_args__ = ('contentType', 'path', 'part')  #105 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #105 (line in Coconut source)
    def __eq__(self, other):  #105 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #105 (line in Coconut source)
    def __hash__(self):  #105 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #105 (line in Coconut source)
    if not TYPE_CHECKING:  #105 (line in Coconut source)
        contentType: ContentType  #105 (line in Coconut source)
        path: str  #105 (line in Coconut source)
        part: Maybe[FilePart]  #105 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #105 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #105 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #105 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #105 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #105 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (contentType, path, part,) = _coconut.data_field_getters(3)  #105 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #105 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('contentType', 'path', 'part'))  #105 (line in Coconut source)
class HCRedirect(_coconut_union_HandlerContents, _coconut.NamedTuple("HCRedirect", [("status", 'Status'), ("url", 'str')]), _coconut.union_variant):  #106 (line in Coconut source)
    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    __match_args__ = ('status', 'url')  #106 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        status: Status  #106 (line in Coconut source)
        url: str  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #106 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (status, url,) = _coconut.data_field_getters(2)  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('status', 'url'))  #106 (line in Coconut source)
class HCCreated(_coconut_union_HandlerContents, _coconut.NamedTuple("HCCreated", [("url", 'str')]), _coconut.union_variant):  #107 (line in Coconut source)
    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ('url',)  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        url: str  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (url,) = _coconut.data_field_getters(1)  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('url',))  #107 (line in Coconut source)
class HCWai(_coconut_union_HandlerContents, _coconut.NamedTuple("HCWai", [("response", 'Response')]), _coconut.union_variant):  #108 (line in Coconut source)
    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ('response',)  #108 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        response: Response  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (response,) = _coconut.data_field_getters(1)  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('response',))  #108 (line in Coconut source)
class HCWaiApp(_coconut_union_HandlerContents, _coconut.NamedTuple("HCWaiApp", [("application", 'Application')]), _coconut.union_variant):  #109 (line in Coconut source)
    __slots__ = ()  #109 (line in Coconut source)
    _coconut_is_data = True  #109 (line in Coconut source)
    __match_args__ = ('application',)  #109 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #109 (line in Coconut source)
    def __eq__(self, other):  #109 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #109 (line in Coconut source)
    def __hash__(self):  #109 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        application: Application  #109 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #109 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #109 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #109 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #109 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #109 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (application,) = _coconut.data_field_getters(1)  #109 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #109 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('application',))  #109 (line in Coconut source)


if TYPE_CHECKING:  #91 (line in Coconut source)
    HandlerContents: _coconut.typing.TypeAlias = HCContent | HCError | HCSendFile | HCRedirect | HCCreated | HCWai | HCWaiApp  #91 (line in Coconut source)
else:  #91 (line in Coconut source)
    _coconut_union_HandlerContents.__union_variants__ = (HCContent, HCError, HCSendFile, HCRedirect, HCCreated, HCWai, HCWaiApp)  #91 (line in Coconut source)
    _coconut_union_HandlerContents.__union__ = _coconut_union_HandlerContents  #91 (line in Coconut source)
    HandlerContents = _coconut_union_HandlerContents  #91 (line in Coconut source)

class HandlerException(Exception):  #112 (line in Coconut source)
    """
    instance Exception HandlerContents
    -- what's thrown to end a handler early, whose argument is how it ends
    """  #116 (line in Coconut source)

    @property  #118 (line in Coconut source)
    def contents(self) -> HandlerContents:  #119 (line in Coconut source)
        return self.args[0]  #119 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #119 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #119 (line in Coconut source)

@_coconut_tco  #122 (line in Coconut source)
def throwContents(contents: HandlerContents) -> IO[T.Any]:  #122 (line in Coconut source)
    """
    throwIO :: HandlerContents -> IO a
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(throwIO)(HandlerException(contents))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwContents)  #122 (line in Coconut source)


class _coconut_union_Header(_coconut.union_base):  #129 (line in Coconut source)
    """
    data Header
        = AddCookie SetCookie
        | DeleteCookie ByteString ByteString
        | Header (CI ByteString) ByteString
    """  #135 (line in Coconut source)
    __slots__ = ()  #129 (line in Coconut source)
    if TYPE_CHECKING:  #129 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AddCookie], _coconut.typing.Type[DeleteCookie], _coconut.typing.Type[Header_]], ...]]'  #129 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Header]]'  #129 (line in Coconut source)
    else:  #129 (line in Coconut source)
        _coconut_union_variants = ('AddCookie', 'DeleteCookie', 'Header_')  #129 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Header = _coconut.class_named(_coconut_py_str('Header'))(_coconut_union_Header)  #129 (line in Coconut source)
class AddCookie(_coconut_union_Header, _coconut.NamedTuple("AddCookie", [("cookie", 'SetCookie')]), _coconut.union_variant):  #136 (line in Coconut source)
    __slots__ = ()  #136 (line in Coconut source)
    _coconut_is_data = True  #136 (line in Coconut source)
    __match_args__ = ('cookie',)  #136 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #136 (line in Coconut source)
    def __eq__(self, other):  #136 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #136 (line in Coconut source)
    def __hash__(self):  #136 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #136 (line in Coconut source)
    if not TYPE_CHECKING:  #136 (line in Coconut source)
        cookie: SetCookie  #136 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #136 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #136 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #136 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #136 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #136 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cookie,) = _coconut.data_field_getters(1)  #136 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #136 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cookie',))  #136 (line in Coconut source)
class DeleteCookie(_coconut_union_Header, _coconut.NamedTuple("DeleteCookie", [("name", 'bytes'), ("path", 'bytes')]), _coconut.union_variant):  #137 (line in Coconut source)
    __slots__ = ()  #137 (line in Coconut source)
    _coconut_is_data = True  #137 (line in Coconut source)
    __match_args__ = ('name', 'path')  #137 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #137 (line in Coconut source)
    def __eq__(self, other):  #137 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #137 (line in Coconut source)
    def __hash__(self):  #137 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #137 (line in Coconut source)
    if not TYPE_CHECKING:  #137 (line in Coconut source)
        name: bytes  #137 (line in Coconut source)
        path: bytes  #137 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #137 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #137 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #137 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #137 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #137 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, path,) = _coconut.data_field_getters(2)  #137 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #137 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'path'))  #137 (line in Coconut source)
class Header_(_coconut_union_Header, _coconut.NamedTuple("Header_", [("name", 'CI[bytes]'), ("value", 'bytes')]), _coconut.union_variant):  #138 (line in Coconut source)
    __slots__ = ()  #138 (line in Coconut source)
    _coconut_is_data = True  #138 (line in Coconut source)
    __match_args__ = ('name', 'value')  #138 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #138 (line in Coconut source)
    def __eq__(self, other):  #138 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #138 (line in Coconut source)
    def __hash__(self):  #138 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #138 (line in Coconut source)
    if not TYPE_CHECKING:  #138 (line in Coconut source)
        name: CI[bytes]  #138 (line in Coconut source)
        value: bytes  #138 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #138 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #138 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #138 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #138 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #138 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, value,) = _coconut.data_field_getters(2)  #138 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #138 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'value'))  #138 (line in Coconut source)


# Sessions:


#: type SessionMap = Map Text ByteString
if TYPE_CHECKING:  #129 (line in Coconut source)
    Header: _coconut.typing.TypeAlias = AddCookie | DeleteCookie | Header_  #129 (line in Coconut source)
else:  #129 (line in Coconut source)
    _coconut_union_Header.__union_variants__ = (AddCookie, DeleteCookie, Header_)  #129 (line in Coconut source)
    _coconut_union_Header.__union__ = _coconut_union_Header  #129 (line in Coconut source)
    Header = _coconut_union_Header  #129 (line in Coconut source)

if TYPE_CHECKING:  #145 (line in Coconut source)
    SessionMap = _coconut.TypeAliasType("SessionMap", 'T.Mapping[str, bytes]')  # type: _coconut.typing.TypeAlias  #145 (line in Coconut source)
else:  #145 (line in Coconut source)
    SessionMap = _coconut_type_alias('SessionMap', 'T.Mapping[str, bytes]', _coconut.globals())  #145 (line in Coconut source)

#: type SaveSession = SessionMap -> IO [Header]
#: -- given what's in the session after a handler ran
if TYPE_CHECKING:  #148 (line in Coconut source)
    SaveSession = _coconut.TypeAliasType("SaveSession", '_coconut.typing.Callable[[SessionMap], IO[_coconut.typing.Sequence[Header]]]')  # type: _coconut.typing.TypeAlias  #148 (line in Coconut source)
else:  #148 (line in Coconut source)
    SaveSession = _coconut_type_alias('SaveSession', '_coconut.typing.Callable[[SessionMap], IO[_coconut.typing.Sequence[Header]]]', _coconut.globals())  #148 (line in Coconut source)



class SessionBackend(_coconut.NamedTuple("SessionBackend", [("sbLoadSession", '_coconut.typing.Callable[[Request], IO[(_coconut.typing.Tuple[SessionMap, SaveSession])]]')])):  #151 (line in Coconut source)
    """
    newtype SessionBackend = SessionBackend
        { sbLoadSession :: Request -> IO (SessionMap, SaveSession) }
    -- where sessions are kept: what's in a request's, and how to save it
    """  #156 (line in Coconut source)


    __slots__ = ()  #151 (line in Coconut source)
    _coconut_is_data = True  #151 (line in Coconut source)
    __match_args__ = ('sbLoadSession',)  #151 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #151 (line in Coconut source)
    def __eq__(self, other):  #151 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #151 (line in Coconut source)
    def __hash__(self):  #151 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #151 (line in Coconut source)
    if not TYPE_CHECKING:  #151 (line in Coconut source)
        sbLoadSession: _coconut.typing.Callable[[Request], IO[(_coconut.typing.Tuple[SessionMap, SaveSession])]]  #151 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #151 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #151 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #151 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #151 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #151 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sbLoadSession,) = _coconut.data_field_getters(1)  #151 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #151 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sbLoadSession',))  #151 (line in Coconut source)

class ClientSessionDateCache(_coconut.NamedTuple("ClientSessionDateCache", [("csdcNow", 'UTCTime'), ("csdcExpires", 'UTCTime'), ("csdcExpiresSerialized", 'bytes')])):  #159 (line in Coconut source)
    """
    data ClientSessionDateCache = ClientSessionDateCache
        { csdcNow :: UTCTime
        , csdcExpires :: UTCTime
        , csdcExpiresSerialized :: ByteString
        }
    """  #170 (line in Coconut source)


    # Requests:


    __slots__ = ()  #159 (line in Coconut source)
    _coconut_is_data = True  #159 (line in Coconut source)
    __match_args__ = ('csdcNow', 'csdcExpires', 'csdcExpiresSerialized')  #159 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #159 (line in Coconut source)
    def __eq__(self, other):  #159 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #159 (line in Coconut source)
    def __hash__(self):  #159 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #159 (line in Coconut source)
    if not TYPE_CHECKING:  #159 (line in Coconut source)
        csdcNow: UTCTime  #159 (line in Coconut source)
        csdcExpires: UTCTime  #159 (line in Coconut source)
        csdcExpiresSerialized: bytes  #159 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #159 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #159 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #159 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #159 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #159 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (csdcNow, csdcExpires, csdcExpiresSerialized,) = _coconut.data_field_getters(3)  #159 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #159 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('csdcNow', 'csdcExpires', 'csdcExpiresSerialized'))  #159 (line in Coconut source)

class YesodRequest(_coconut.NamedTuple("YesodRequest", [("reqGetParams", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'), ("reqCookies", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'), ("reqWaiRequest", 'Request'), ("reqLangs", '_coconut.typing.Sequence[str]'), ("reqToken", 'Maybe[str]'), ("reqSession", 'SessionMap'), ("reqAccept", '_coconut.typing.Sequence[ContentType]')])):  #176 (line in Coconut source)
    """
    data YesodRequest = YesodRequest
        { reqGetParams :: [(Text, Text)]
        , reqCookies :: [(Text, Text)]
        , reqWaiRequest :: Request
        , reqLangs :: [Text]
        , reqToken :: Maybe Text
        , reqSession :: SessionMap
        , reqAccept :: [ContentType]
        }
    -- a request, taken apart. The languages and content types are those that
    --  the client wants, with the best first.
    """  #197 (line in Coconut source)


    __slots__ = ()  #176 (line in Coconut source)
    _coconut_is_data = True  #176 (line in Coconut source)
    __match_args__ = ('reqGetParams', 'reqCookies', 'reqWaiRequest', 'reqLangs', 'reqToken', 'reqSession', 'reqAccept')  #176 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #176 (line in Coconut source)
    def __eq__(self, other):  #176 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #176 (line in Coconut source)
    def __hash__(self):  #176 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #176 (line in Coconut source)
    if not TYPE_CHECKING:  #176 (line in Coconut source)
        reqGetParams: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]  #176 (line in Coconut source)
        reqCookies: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]  #176 (line in Coconut source)
        reqWaiRequest: Request  #176 (line in Coconut source)
        reqLangs: _coconut.typing.Sequence[str]  #176 (line in Coconut source)
        reqToken: Maybe[str]  #176 (line in Coconut source)
        reqSession: SessionMap  #176 (line in Coconut source)
        reqAccept: _coconut.typing.Sequence[ContentType]  #176 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #176 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #176 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #176 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #176 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #176 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reqGetParams, reqCookies, reqWaiRequest, reqLangs, reqToken, reqSession, reqAccept,) = _coconut.data_field_getters(7)  #176 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #176 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reqGetParams', 'reqCookies', 'reqWaiRequest', 'reqLangs', 'reqToken', 'reqSession', 'reqAccept'))  #176 (line in Coconut source)

class FileInfo(_coconut.NamedTuple("FileInfo", [("fileName", 'str'), ("fileContentType", 'str'), ("fileSourceRaw", 'ConduitT[T.Any, bytes, Unit]'), ("fileMove", '_coconut.typing.Callable[[str], IO[Unit]]')])):  #200 (line in Coconut source)
    """
    data FileInfo = FileInfo
        { fileName :: Text
        , fileContentType :: Text
        , fileSourceRaw :: ConduitT () ByteString (ResourceT IO) ()
        , fileMove :: FilePath -> IO ()
        }
    -- a file that was uploaded
    """  #214 (line in Coconut source)


    #: type RequestBodyContents = ([(Text, Text)], [(Text, FileInfo)])
    #: -- a form's fields and files
    __slots__ = ()  #200 (line in Coconut source)
    _coconut_is_data = True  #200 (line in Coconut source)
    __match_args__ = ('fileName', 'fileContentType', 'fileSourceRaw', 'fileMove')  #200 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #200 (line in Coconut source)
    def __eq__(self, other):  #200 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #200 (line in Coconut source)
    def __hash__(self):  #200 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #200 (line in Coconut source)
    if not TYPE_CHECKING:  #200 (line in Coconut source)
        fileName: str  #200 (line in Coconut source)
        fileContentType: str  #200 (line in Coconut source)
        fileSourceRaw: ConduitT[T.Any, bytes, Unit]  #200 (line in Coconut source)
        fileMove: _coconut.typing.Callable[[str], IO[Unit]]  #200 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #200 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #200 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #200 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #200 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #200 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fileName, fileContentType, fileSourceRaw, fileMove,) = _coconut.data_field_getters(4)  #200 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #200 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fileName', 'fileContentType', 'fileSourceRaw', 'fileMove'))  #200 (line in Coconut source)

if TYPE_CHECKING:  #219 (line in Coconut source)
    RequestBodyContents = _coconut.TypeAliasType("RequestBodyContents", '(_coconut.typing.Tuple[_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])], _coconut.typing.Sequence[(_coconut.typing.Tuple[str, FileInfo])]])')  # type: _coconut.typing.TypeAlias  #219 (line in Coconut source)
else:  #219 (line in Coconut source)
    RequestBodyContents = _coconut_type_alias('RequestBodyContents', '(_coconut.typing.Tuple[_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])], _coconut.typing.Sequence[(_coconut.typing.Tuple[str, FileInfo])]])', _coconut.globals())  #219 (line in Coconut source)



class _coconut_union_FileUpload(_coconut.union_base):  #222 (line in Coconut source)
    """
    data FileUpload
        = FileUploadMemory (BackEnd ByteString)
        | FileUploadDisk (InternalState -> BackEnd FilePath)
        | FileUploadSource (BackEnd (ConduitT () ByteString (ResourceT IO) ()))
    -- where to put the files that are uploaded: Network.Wai.Parse has a
    --  BackEnd for each of the first two
    """  #230 (line in Coconut source)
    __slots__ = ()  #222 (line in Coconut source)
    if TYPE_CHECKING:  #222 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FileUploadMemory], _coconut.typing.Type[FileUploadDisk], _coconut.typing.Type[FileUploadSource]], ...]]'  #222 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FileUpload]]'  #222 (line in Coconut source)
    else:  #222 (line in Coconut source)
        _coconut_union_variants = ('FileUploadMemory', 'FileUploadDisk', 'FileUploadSource')  #222 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FileUpload = _coconut.class_named(_coconut_py_str('FileUpload'))(_coconut_union_FileUpload)  #222 (line in Coconut source)
class FileUploadMemory(_coconut_union_FileUpload, _coconut.NamedTuple("FileUploadMemory", [("backEnd", 'T.Any')]), _coconut.union_variant):  #231 (line in Coconut source)
    __slots__ = ()  #231 (line in Coconut source)
    _coconut_is_data = True  #231 (line in Coconut source)
    __match_args__ = ('backEnd',)  #231 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #231 (line in Coconut source)
    def __eq__(self, other):  #231 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #231 (line in Coconut source)
    def __hash__(self):  #231 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #231 (line in Coconut source)
    if not TYPE_CHECKING:  #231 (line in Coconut source)
        backEnd: T.Any  #231 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #231 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #231 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #231 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #231 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #231 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (backEnd,) = _coconut.data_field_getters(1)  #231 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #231 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('backEnd',))  #231 (line in Coconut source)
class FileUploadDisk(_coconut_union_FileUpload, _coconut.NamedTuple("FileUploadDisk", [("backEnd", 'T.Any')]), _coconut.union_variant):  #232 (line in Coconut source)
    __slots__ = ()  #232 (line in Coconut source)
    _coconut_is_data = True  #232 (line in Coconut source)
    __match_args__ = ('backEnd',)  #232 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #232 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #232 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #232 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #232 (line in Coconut source)
    def __eq__(self, other):  #232 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #232 (line in Coconut source)
    def __hash__(self):  #232 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #232 (line in Coconut source)
    if not TYPE_CHECKING:  #232 (line in Coconut source)
        backEnd: T.Any  #232 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #232 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #232 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #232 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #232 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #232 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (backEnd,) = _coconut.data_field_getters(1)  #232 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #232 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('backEnd',))  #232 (line in Coconut source)
class FileUploadSource(_coconut_union_FileUpload, _coconut.NamedTuple("FileUploadSource", [("backEnd", 'T.Any')]), _coconut.union_variant):  #233 (line in Coconut source)
    __slots__ = ()  #233 (line in Coconut source)
    _coconut_is_data = True  #233 (line in Coconut source)
    __match_args__ = ('backEnd',)  #233 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #233 (line in Coconut source)
    def __eq__(self, other):  #233 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #233 (line in Coconut source)
    def __hash__(self):  #233 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #233 (line in Coconut source)
    if not TYPE_CHECKING:  #233 (line in Coconut source)
        backEnd: T.Any  #233 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #233 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #233 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #233 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #233 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #233 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (backEnd,) = _coconut.data_field_getters(1)  #233 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #233 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('backEnd',))  #233 (line in Coconut source)


if TYPE_CHECKING:  #222 (line in Coconut source)
    FileUpload: _coconut.typing.TypeAlias = FileUploadMemory | FileUploadDisk | FileUploadSource  #222 (line in Coconut source)
else:  #222 (line in Coconut source)
    _coconut_union_FileUpload.__union_variants__ = (FileUploadMemory, FileUploadDisk, FileUploadSource)  #222 (line in Coconut source)
    _coconut_union_FileUpload.__union__ = _coconut_union_FileUpload  #222 (line in Coconut source)
    FileUpload = _coconut_union_FileUpload  #222 (line in Coconut source)

class _coconut_union_YesodResponse(_coconut.union_base):  #236 (line in Coconut source)
    """
    data YesodResponse
        = YRWai Response
        | YRWaiApp Application
        | YRPlain Status [Header] ContentType Content SessionMap
    """  #242 (line in Coconut source)
    __slots__ = ()  #236 (line in Coconut source)
    if TYPE_CHECKING:  #236 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[YRWai], _coconut.typing.Type[YRWaiApp], _coconut.typing.Type[YRPlain]], ...]]'  #236 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_YesodResponse]]'  #236 (line in Coconut source)
    else:  #236 (line in Coconut source)
        _coconut_union_variants = ('YRWai', 'YRWaiApp', 'YRPlain')  #236 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_YesodResponse = _coconut.class_named(_coconut_py_str('YesodResponse'))(_coconut_union_YesodResponse)  #236 (line in Coconut source)
class YRWai(_coconut_union_YesodResponse, _coconut.NamedTuple("YRWai", [("response", 'Response')]), _coconut.union_variant):  #243 (line in Coconut source)
    __slots__ = ()  #243 (line in Coconut source)
    _coconut_is_data = True  #243 (line in Coconut source)
    __match_args__ = ('response',)  #243 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #243 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #243 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #243 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #243 (line in Coconut source)
    def __eq__(self, other):  #243 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #243 (line in Coconut source)
    def __hash__(self):  #243 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #243 (line in Coconut source)
    if not TYPE_CHECKING:  #243 (line in Coconut source)
        response: Response  #243 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #243 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #243 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #243 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #243 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #243 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (response,) = _coconut.data_field_getters(1)  #243 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #243 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('response',))  #243 (line in Coconut source)
class YRWaiApp(_coconut_union_YesodResponse, _coconut.NamedTuple("YRWaiApp", [("application", 'Application')]), _coconut.union_variant):  #244 (line in Coconut source)
    __slots__ = ()  #244 (line in Coconut source)
    _coconut_is_data = True  #244 (line in Coconut source)
    __match_args__ = ('application',)  #244 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #244 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #244 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #244 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #244 (line in Coconut source)
    def __eq__(self, other):  #244 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #244 (line in Coconut source)
    def __hash__(self):  #244 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #244 (line in Coconut source)
    if not TYPE_CHECKING:  #244 (line in Coconut source)
        application: Application  #244 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #244 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #244 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #244 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #244 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #244 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (application,) = _coconut.data_field_getters(1)  #244 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #244 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('application',))  #244 (line in Coconut source)

class YRPlain(_coconut_union_YesodResponse, _coconut.NamedTuple("YRPlain", [("status", 'Status'), ("headers", '_coconut.typing.Sequence[Header]'), ("contentType", 'ContentType'), ("content", 'Content'), ("session", 'SessionMap')]), _coconut.union_variant):  #246 (line in Coconut source)
    __slots__ = ()  #246 (line in Coconut source)
    _coconut_is_data = True  #246 (line in Coconut source)
    __match_args__ = ('status', 'headers', 'contentType', 'content', 'session')  #246 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #246 (line in Coconut source)
    def __eq__(self, other):  #246 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #246 (line in Coconut source)
    def __hash__(self):  #246 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #246 (line in Coconut source)
    if not TYPE_CHECKING:  #246 (line in Coconut source)
        status: Status  #246 (line in Coconut source)
        headers: _coconut.typing.Sequence[Header]  #246 (line in Coconut source)
        contentType: ContentType  #246 (line in Coconut source)
        content: Content  #246 (line in Coconut source)
        session: SessionMap  #246 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #246 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #246 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #246 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #246 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #246 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (status, headers, contentType, content, session,) = _coconut.data_field_getters(5)  #246 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #246 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('status', 'headers', 'contentType', 'content', 'session'))  #246 (line in Coconut source)


# What sites decide:


if TYPE_CHECKING:  #236 (line in Coconut source)
    YesodResponse: _coconut.typing.TypeAlias = YRWai | YRWaiApp | YRPlain  #236 (line in Coconut source)
else:  #236 (line in Coconut source)
    _coconut_union_YesodResponse.__union_variants__ = (YRWai, YRWaiApp, YRPlain)  #236 (line in Coconut source)
    _coconut_union_YesodResponse.__union__ = _coconut_union_YesodResponse  #236 (line in Coconut source)
    YesodResponse = _coconut_union_YesodResponse  #236 (line in Coconut source)

_coconut_typevar_Site_0 = _coconut.typing.TypeVar("_coconut_typevar_Site_0", infer_variance=True)  #258 (line in Coconut source)
class _coconut_union_Approot(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_Site_0]):  #258 (line in Coconut source)
    """
    data Approot master
        = ApprootRelative
        | ApprootStatic Text
        | ApprootMaster (master -> Text)
        | ApprootRequest (master -> Request -> Text)
    -- what comes before a route's path in a URL, such as "https://example.com"
    """  #266 (line in Coconut source)
    __slots__ = ()  #258 (line in Coconut source)
    if TYPE_CHECKING:  #258 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Approot[_coconut.typing.Any]], ...]]'  #258 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Approot[_coconut.typing.Any]]]'  #258 (line in Coconut source)
    else:  #258 (line in Coconut source)
        _coconut_union_variants = ('ApprootRelative', 'ApprootStatic', 'ApprootMaster', 'ApprootRequest')  #258 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Approot = _coconut.class_named(_coconut_py_str('Approot'))(_coconut_union_Approot)  #258 (line in Coconut source)
class ApprootRelative(_coconut_union_Approot[_coconut_typevar_Site_0], _coconut.collections.namedtuple("ApprootRelative", ()), _coconut.union_variant):  #267 (line in Coconut source)
    __slots__ = ()  #267 (line in Coconut source)
    _coconut_is_data = True  #267 (line in Coconut source)
    __match_args__ = ()  #267 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #267 (line in Coconut source)
    def __eq__(self, other):  #267 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #267 (line in Coconut source)
    def __hash__(self):  #267 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #267 (line in Coconut source)
    if not TYPE_CHECKING:  #267 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #267 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #267 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #267 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #267 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #267 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #267 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #267 (line in Coconut source)

if TYPE_CHECKING:  #268 (line in Coconut source)
    class _coconut_data_fields_ApprootStatic(_coconut.typing.Tuple['str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Site_0]):  #268 (line in Coconut source)
        __match_args__ = ('root',)  #268 (line in Coconut source)
        def __new__(cls, root: 'str') -> 'ApprootStatic[_coconut.typing.Any]':  #268 (line in Coconut source)
            raise _coconut.NotImplementedError()  #268 (line in Coconut source)
        @_coconut.property  #268 (line in Coconut source)
        def root(self) -> 'str':  #268 (line in Coconut source)
            raise _coconut.NotImplementedError()  #268 (line in Coconut source)
else:  #268 (line in Coconut source)
    class _coconut_data_fields_ApprootStatic(_coconut.NamedTuple("ApprootStatic", [("root", 'str')]), _coconut.typing.Generic[_coconut_typevar_Site_0]):  #268 (line in Coconut source)
        __slots__ = ()  #268 (line in Coconut source)
class ApprootStatic(_coconut_union_Approot[_coconut_typevar_Site_0], _coconut_data_fields_ApprootStatic[_coconut_typevar_Site_0], _coconut.union_variant):  #268 (line in Coconut source)
    __slots__ = ()  #268 (line in Coconut source)
    _coconut_is_data = True  #268 (line in Coconut source)
    __match_args__ = ('root',)  #268 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #268 (line in Coconut source)
    def __eq__(self, other):  #268 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #268 (line in Coconut source)
    def __hash__(self):  #268 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #268 (line in Coconut source)
    if not TYPE_CHECKING:  #268 (line in Coconut source)
        root: str  #268 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #268 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #268 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #268 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #268 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #268 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #268 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (root,) = _coconut.data_field_getters(1)  #268 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #268 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('root',))  #268 (line in Coconut source)
if TYPE_CHECKING:  #269 (line in Coconut source)
    class _coconut_data_fields_ApprootMaster(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_Site_0], str]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Site_0]):  #269 (line in Coconut source)
        __match_args__ = ('func',)  #269 (line in Coconut source)
        def __new__(cls, func: '_coconut.typing.Callable[[_coconut_typevar_Site_0], str]'):  #269 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #269 (line in Coconut source)
        @_coconut.property  #269 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[_coconut_typevar_Site_0], str]':  #269 (line in Coconut source)
            raise _coconut.NotImplementedError()  #269 (line in Coconut source)
else:  #269 (line in Coconut source)
    class _coconut_data_fields_ApprootMaster(_coconut.NamedTuple("ApprootMaster", [("func", '_coconut.typing.Callable[[_coconut_typevar_Site_0], str]')]), _coconut.typing.Generic[_coconut_typevar_Site_0]):  #269 (line in Coconut source)
        __slots__ = ()  #269 (line in Coconut source)
class ApprootMaster(_coconut_union_Approot[_coconut_typevar_Site_0], _coconut_data_fields_ApprootMaster[_coconut_typevar_Site_0], _coconut.union_variant):  #269 (line in Coconut source)
    __slots__ = ()  #269 (line in Coconut source)
    _coconut_is_data = True  #269 (line in Coconut source)
    __match_args__ = ('func',)  #269 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #269 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #269 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #269 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #269 (line in Coconut source)
    def __eq__(self, other):  #269 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #269 (line in Coconut source)
    def __hash__(self):  #269 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #269 (line in Coconut source)
    if not TYPE_CHECKING:  #269 (line in Coconut source)
        func: _coconut.typing.Callable[[_coconut_typevar_Site_0], str]  #269 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #269 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #269 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #269 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #269 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #269 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #269 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #269 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #269 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #269 (line in Coconut source)
if TYPE_CHECKING:  #270 (line in Coconut source)
    class _coconut_data_fields_ApprootRequest(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_Site_0, Request], str]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Site_0]):  #270 (line in Coconut source)
        __match_args__ = ('func',)  #270 (line in Coconut source)
        def __new__(cls, func: '_coconut.typing.Callable[[_coconut_typevar_Site_0, Request], str]'):  #270 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #270 (line in Coconut source)
        @_coconut.property  #270 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[_coconut_typevar_Site_0, Request], str]':  #270 (line in Coconut source)
            raise _coconut.NotImplementedError()  #270 (line in Coconut source)
else:  #270 (line in Coconut source)
    class _coconut_data_fields_ApprootRequest(_coconut.NamedTuple("ApprootRequest", [("func", '_coconut.typing.Callable[[_coconut_typevar_Site_0, Request], str]')]), _coconut.typing.Generic[_coconut_typevar_Site_0]):  #270 (line in Coconut source)
        __slots__ = ()  #270 (line in Coconut source)
class ApprootRequest(_coconut_union_Approot[_coconut_typevar_Site_0], _coconut_data_fields_ApprootRequest[_coconut_typevar_Site_0], _coconut.union_variant):  #270 (line in Coconut source)
    __slots__ = ()  #270 (line in Coconut source)
    _coconut_is_data = True  #270 (line in Coconut source)
    __match_args__ = ('func',)  #270 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #270 (line in Coconut source)
    def __eq__(self, other):  #270 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #270 (line in Coconut source)
    def __hash__(self):  #270 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #270 (line in Coconut source)
    if not TYPE_CHECKING:  #270 (line in Coconut source)
        func: _coconut.typing.Callable[[_coconut_typevar_Site_0, Request], str]  #270 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #270 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #270 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #270 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #270 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #270 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #270 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #270 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #270 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #270 (line in Coconut source)


if TYPE_CHECKING:  #258 (line in Coconut source)
    Approot: _coconut.typing.TypeAlias = _coconut.typing.Union[ApprootRelative[_coconut_typevar_Site_0], ApprootStatic[_coconut_typevar_Site_0], ApprootMaster[_coconut_typevar_Site_0], ApprootRequest[_coconut_typevar_Site_0]]  #258 (line in Coconut source)
else:  #258 (line in Coconut source)
    _coconut_union_Approot.__union_variants__ = (ApprootRelative, ApprootStatic, ApprootMaster, ApprootRequest)  #258 (line in Coconut source)
    _coconut_union_Approot.__union__ = _coconut_union_Approot  #258 (line in Coconut source)
    Approot = _coconut_union_Approot  #258 (line in Coconut source)

@deriving(Read)  #273 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('AuthResult'))  #274 (line in Coconut source)
class _coconut_union_AuthResult(_coconut.union_base):  #274 (line in Coconut source)
    """
    data AuthResult = Authorized | AuthenticationRequired | Unauthorized Text
    """  #277 (line in Coconut source)
    __slots__ = ()  #274 (line in Coconut source)
    if TYPE_CHECKING:  #274 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Authorized], _coconut.typing.Type[AuthenticationRequired], _coconut.typing.Type[Unauthorized]], ...]]'  #274 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AuthResult]]'  #274 (line in Coconut source)
    else:  #274 (line in Coconut source)
        _coconut_union_variants = ('Authorized', 'AuthenticationRequired', 'Unauthorized')  #274 (line in Coconut source)
class Authorized(_coconut_union_AuthResult, _coconut.collections.namedtuple("Authorized", ()), _coconut.union_variant):  #278 (line in Coconut source)
    __slots__ = ()  #278 (line in Coconut source)
    _coconut_is_data = True  #278 (line in Coconut source)
    __match_args__ = ()  #278 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #278 (line in Coconut source)
    def __eq__(self, other):  #278 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #278 (line in Coconut source)
    def __hash__(self):  #278 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #278 (line in Coconut source)
    if not TYPE_CHECKING:  #278 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #278 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #278 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #278 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #278 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #278 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #278 (line in Coconut source)

class AuthenticationRequired(_coconut_union_AuthResult, _coconut.collections.namedtuple("AuthenticationRequired", ()), _coconut.union_variant):  #279 (line in Coconut source)
    __slots__ = ()  #279 (line in Coconut source)
    _coconut_is_data = True  #279 (line in Coconut source)
    __match_args__ = ()  #279 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #279 (line in Coconut source)
    def __eq__(self, other):  #279 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #279 (line in Coconut source)
    def __hash__(self):  #279 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #279 (line in Coconut source)
    if not TYPE_CHECKING:  #279 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #279 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #279 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #279 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #279 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #279 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #279 (line in Coconut source)

class Unauthorized(_coconut_union_AuthResult, _coconut.NamedTuple("Unauthorized", [("reason", 'str')]), _coconut.union_variant):  #280 (line in Coconut source)
    __slots__ = ()  #280 (line in Coconut source)
    _coconut_is_data = True  #280 (line in Coconut source)
    __match_args__ = ('reason',)  #280 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #280 (line in Coconut source)
    def __eq__(self, other):  #280 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #280 (line in Coconut source)
    def __hash__(self):  #280 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #280 (line in Coconut source)
    if not TYPE_CHECKING:  #280 (line in Coconut source)
        reason: str  #280 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #280 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #280 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #280 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #280 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #280 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reason,) = _coconut.data_field_getters(1)  #280 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #280 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reason',))  #280 (line in Coconut source)


#: type BottomOfHeadAsync master = [Text] -> Maybe (HtmlUrl (Route master)) -> HtmlUrl (Route master)
#: -- what loads scripts, given their URLs, and code to run once they're loaded
if TYPE_CHECKING:  #274 (line in Coconut source)
    AuthResult: _coconut.typing.TypeAlias = Authorized | AuthenticationRequired | Unauthorized  #274 (line in Coconut source)
else:  #274 (line in Coconut source)
    _coconut_union_AuthResult.__union_variants__ = (Authorized, AuthenticationRequired, Unauthorized)  #274 (line in Coconut source)
    _coconut_union_AuthResult.__union__ = _coconut_union_AuthResult  #274 (line in Coconut source)
    AuthResult = _coconut_union_AuthResult  #274 (line in Coconut source)

if TYPE_CHECKING:  #285 (line in Coconut source)
    BottomOfHeadAsync = _coconut.TypeAliasType("BottomOfHeadAsync", '_coconut.typing.Callable[[_coconut.typing.Sequence[str], Maybe[HtmlUrl[T.Any]]], HtmlUrl[T.Any]]')  # type: _coconut.typing.TypeAlias  #285 (line in Coconut source)
else:  #285 (line in Coconut source)
    BottomOfHeadAsync = _coconut_type_alias('BottomOfHeadAsync', '_coconut.typing.Callable[[_coconut.typing.Sequence[str], Maybe[HtmlUrl[T.Any]]], HtmlUrl[T.Any]]', _coconut.globals())  #285 (line in Coconut source)



class _coconut_union_ScriptLoadPosition(_coconut.union_base):  #288 (line in Coconut source)
    """
    data ScriptLoadPosition master
        = BottomOfBody
        | BottomOfHeadBlocking
        | BottomOfHeadAsync (BottomOfHeadAsync master)
    -- where a page's scripts go
    """  #295 (line in Coconut source)
    __slots__ = ()  #288 (line in Coconut source)
    if TYPE_CHECKING:  #288 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[BottomOfBody], _coconut.typing.Type[BottomOfHeadBlocking], _coconut.typing.Type[BottomOfHeadAsync_]], ...]]'  #288 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ScriptLoadPosition]]'  #288 (line in Coconut source)
    else:  #288 (line in Coconut source)
        _coconut_union_variants = ('BottomOfBody', 'BottomOfHeadBlocking', 'BottomOfHeadAsync_')  #288 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ScriptLoadPosition = _coconut.class_named(_coconut_py_str('ScriptLoadPosition'))(_coconut_union_ScriptLoadPosition)  #288 (line in Coconut source)
class BottomOfBody(_coconut_union_ScriptLoadPosition, _coconut.collections.namedtuple("BottomOfBody", ()), _coconut.union_variant):  #296 (line in Coconut source)
    __slots__ = ()  #296 (line in Coconut source)
    _coconut_is_data = True  #296 (line in Coconut source)
    __match_args__ = ()  #296 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #296 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #296 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #296 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #296 (line in Coconut source)
    def __eq__(self, other):  #296 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #296 (line in Coconut source)
    def __hash__(self):  #296 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #296 (line in Coconut source)
    if not TYPE_CHECKING:  #296 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #296 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #296 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #296 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #296 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #296 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #296 (line in Coconut source)

class BottomOfHeadBlocking(_coconut_union_ScriptLoadPosition, _coconut.collections.namedtuple("BottomOfHeadBlocking", ()), _coconut.union_variant):  #297 (line in Coconut source)
    __slots__ = ()  #297 (line in Coconut source)
    _coconut_is_data = True  #297 (line in Coconut source)
    __match_args__ = ()  #297 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #297 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #297 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #297 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #297 (line in Coconut source)
    def __eq__(self, other):  #297 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #297 (line in Coconut source)
    def __hash__(self):  #297 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #297 (line in Coconut source)
    if not TYPE_CHECKING:  #297 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #297 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #297 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #297 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #297 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #297 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #297 (line in Coconut source)

class BottomOfHeadAsync_(_coconut_union_ScriptLoadPosition, _coconut.NamedTuple("BottomOfHeadAsync_", [("load", 'BottomOfHeadAsync')]), _coconut.union_variant):  #298 (line in Coconut source)
    __slots__ = ()  #298 (line in Coconut source)
    _coconut_is_data = True  #298 (line in Coconut source)
    __match_args__ = ('load',)  #298 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #298 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #298 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #298 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #298 (line in Coconut source)
    def __eq__(self, other):  #298 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #298 (line in Coconut source)
    def __hash__(self):  #298 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #298 (line in Coconut source)
    if not TYPE_CHECKING:  #298 (line in Coconut source)
        load: BottomOfHeadAsync  #298 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #298 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #298 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #298 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #298 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #298 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (load,) = _coconut.data_field_getters(1)  #298 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #298 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('load',))  #298 (line in Coconut source)


if TYPE_CHECKING:  #288 (line in Coconut source)
    ScriptLoadPosition: _coconut.typing.TypeAlias = BottomOfBody | BottomOfHeadBlocking | BottomOfHeadAsync_  #288 (line in Coconut source)
else:  #288 (line in Coconut source)
    _coconut_union_ScriptLoadPosition.__union_variants__ = (BottomOfBody, BottomOfHeadBlocking, BottomOfHeadAsync_)  #288 (line in Coconut source)
    _coconut_union_ScriptLoadPosition.__union__ = _coconut_union_ScriptLoadPosition  #288 (line in Coconut source)
    ScriptLoadPosition = _coconut_union_ScriptLoadPosition  #288 (line in Coconut source)

class Logger(_coconut.NamedTuple("Logger", [("loggerSet", 'LoggerSet'), ("loggerDate", 'IO[str]')])):  #301 (line in Coconut source)
    """
    data Logger = Logger {loggerSet :: LoggerSet, loggerDate :: DateCacheGetter}
    """  #304 (line in Coconut source)


    __slots__ = ()  #301 (line in Coconut source)
    _coconut_is_data = True  #301 (line in Coconut source)
    __match_args__ = ('loggerSet', 'loggerDate')  #301 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #301 (line in Coconut source)
    def __eq__(self, other):  #301 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #301 (line in Coconut source)
    def __hash__(self):  #301 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #301 (line in Coconut source)
    if not TYPE_CHECKING:  #301 (line in Coconut source)
        loggerSet: LoggerSet  #301 (line in Coconut source)
        loggerDate: IO[str]  #301 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #301 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #301 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #301 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #301 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #301 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (loggerSet, loggerDate,) = _coconut.data_field_getters(2)  #301 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #301 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('loggerSet', 'loggerDate'))  #301 (line in Coconut source)

@_coconut_tco  #307 (line in Coconut source)
def loggerPutStr(logger: Logger, msg: T.Any) -> IO[Unit]:  #307 (line in Coconut source)
    """
    loggerPutStr :: Logger -> LogStr -> IO ()
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(pushLogStr)(logger.loggerSet, msg)  #311 (line in Coconut source)


# Running handlers:


#: type YesodApp = YesodRequest -> ResourceT IO YesodResponse
#: -- with the state of the ResourceT as its second argument instead
if not TYPE_CHECKING: _coconut_lazy_annotate_def(loggerPutStr)  #307 (line in Coconut source)


if TYPE_CHECKING:  #319 (line in Coconut source)
    YesodApp = _coconut.TypeAliasType("YesodApp", '_coconut.typing.Callable[[YesodRequest, InternalState], IO[YesodResponse]]')  # type: _coconut.typing.TypeAlias  #319 (line in Coconut source)
else:  #319 (line in Coconut source)
    YesodApp = _coconut_type_alias('YesodApp', '_coconut.typing.Callable[[YesodRequest, InternalState], IO[YesodResponse]]', _coconut.globals())  #319 (line in Coconut source)



class GHState(_coconut.NamedTuple("GHState", [("ghsSession", 'SessionMap'), ("ghsRBC", 'Maybe[RequestBodyContents]'), ("ghsIdent", 'int'), ("ghsCache", 'T.Mapping[T.Any, T.Any]'), ("ghsCacheBy", 'T.Mapping[T.Any, T.Any]'), ("ghsHeaders", '_coconut.typing.Sequence[Header]')])):  #322 (line in Coconut source)
    """
    data GHState = GHState
        { ghsSession :: SessionMap
        , ghsRBC :: Maybe RequestBodyContents
        , ghsIdent :: Int
        , ghsCache :: TypeMap
        , ghsCacheBy :: KeyedTypeMap
        , ghsHeaders :: Endo [Header]
        }
    """  #339 (line in Coconut source)


    __slots__ = ()  #322 (line in Coconut source)
    _coconut_is_data = True  #322 (line in Coconut source)
    __match_args__ = ('ghsSession', 'ghsRBC', 'ghsIdent', 'ghsCache', 'ghsCacheBy', 'ghsHeaders')  #322 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #322 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #322 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #322 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #322 (line in Coconut source)
    def __eq__(self, other):  #322 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #322 (line in Coconut source)
    def __hash__(self):  #322 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #322 (line in Coconut source)
    if not TYPE_CHECKING:  #322 (line in Coconut source)
        ghsSession: SessionMap  #322 (line in Coconut source)
        ghsRBC: Maybe[RequestBodyContents]  #322 (line in Coconut source)
        ghsIdent: int  #322 (line in Coconut source)
        ghsCache: T.Mapping[T.Any, T.Any]  #322 (line in Coconut source)
        ghsCacheBy: T.Mapping[T.Any, T.Any]  #322 (line in Coconut source)
        ghsHeaders: _coconut.typing.Sequence[Header]  #322 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #322 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #322 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #322 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #322 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #322 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ghsSession, ghsRBC, ghsIdent, ghsCache, ghsCacheBy, ghsHeaders,) = _coconut.data_field_getters(6)  #322 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #322 (line in Coconut source)
    def __new__(cls,  #322 (line in Coconut source)
        ghsSession: SessionMap,  #323 (line in Coconut source)
        ghsRBC: Maybe[RequestBodyContents]=nothing,  #324 (line in Coconut source)
        ghsIdent: int=1,  #325 (line in Coconut source)
        ghsCache: T.Mapping[T.Any, T.Any]=_coconut_frozendict(),  #326 (line in Coconut source)
        ghsCacheBy: T.Mapping[T.Any, T.Any]=_coconut_frozendict(),  #327 (line in Coconut source)
        ghsHeaders: _coconut.typing.Sequence[Header]=[]):  #328 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ghsSession, ghsRBC, ghsIdent, ghsCache, ghsCacheBy, ghsHeaders))  #322 (line in Coconut source)
    if not TYPE_CHECKING:  #322 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4]}  #322 (line in Coconut source)
        _field_defaults = {"ghsRBC": __new__.__defaults__[0], "ghsIdent": __new__.__defaults__[1], "ghsCache": __new__.__defaults__[2], "ghsCacheBy": __new__.__defaults__[3], "ghsHeaders": __new__.__defaults__[4]}  #322 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ghsSession', 'ghsRBC', 'ghsIdent', 'ghsCache', 'ghsCacheBy', 'ghsHeaders'))  #322 (line in Coconut source)

class RunHandlerEnv(_coconut.NamedTuple("RunHandlerEnv", [("rheRender", 'Render[T.Any]'), ("rheRoute", 'Maybe[T.Any]'), ("rheRouteToMaster", '_coconut.typing.Callable[[T.Any], T.Any]'), ("rheSite", 'T.Any'), ("rheChild", 'T.Any'), ("rheUpload", '_coconut.typing.Callable[[RequestBodyLength], FileUpload]'), ("rheLog", 'LogFunc'), ("rheOnError", '_coconut.typing.Callable[[ErrorResponse], YesodApp]'), ("rheMaxExpires", 'str'), ("rheCatchHandlerExceptions", '_coconut.typing.Callable[[IO[T.Any], _coconut.typing.Callable[[BaseException], IO[T.Any]]], IO[T.Any]]')])):  #342 (line in Coconut source)
    """
    data RunHandlerEnv child site = RunHandlerEnv
        { rheRender :: Route site -> [(Text, Text)] -> Text
        , rheRoute :: Maybe (Route child)
        , rheRouteToMaster :: Route child -> Route site
        , rheSite :: site
        , rheChild :: child
        , ...
        }
    """  #363 (line in Coconut source)


    __slots__ = ()  #342 (line in Coconut source)
    _coconut_is_data = True  #342 (line in Coconut source)
    __match_args__ = ('rheRender', 'rheRoute', 'rheRouteToMaster', 'rheSite', 'rheChild', 'rheUpload', 'rheLog', 'rheOnError', 'rheMaxExpires', 'rheCatchHandlerExceptions')  #342 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #342 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #342 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #342 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #342 (line in Coconut source)
    def __eq__(self, other):  #342 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #342 (line in Coconut source)
    def __hash__(self):  #342 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #342 (line in Coconut source)
    if not TYPE_CHECKING:  #342 (line in Coconut source)
        rheRender: Render[T.Any]  #342 (line in Coconut source)
        rheRoute: Maybe[T.Any]  #342 (line in Coconut source)
        rheRouteToMaster: _coconut.typing.Callable[[T.Any], T.Any]  #342 (line in Coconut source)
        rheSite: T.Any  #342 (line in Coconut source)
        rheChild: T.Any  #342 (line in Coconut source)
        rheUpload: _coconut.typing.Callable[[RequestBodyLength], FileUpload]  #342 (line in Coconut source)
        rheLog: LogFunc  #342 (line in Coconut source)
        rheOnError: _coconut.typing.Callable[[ErrorResponse], YesodApp]  #342 (line in Coconut source)
        rheMaxExpires: str  #342 (line in Coconut source)
        rheCatchHandlerExceptions: _coconut.typing.Callable[[IO[T.Any], _coconut.typing.Callable[[BaseException], IO[T.Any]]], IO[T.Any]]  #342 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #342 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #342 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #342 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #342 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #342 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rheRender, rheRoute, rheRouteToMaster, rheSite, rheChild, rheUpload, rheLog, rheOnError, rheMaxExpires, rheCatchHandlerExceptions,) = _coconut.data_field_getters(10)  #342 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #342 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rheRender', 'rheRoute', 'rheRouteToMaster', 'rheSite', 'rheChild', 'rheUpload', 'rheLog', 'rheOnError', 'rheMaxExpires', 'rheCatchHandlerExceptions'))  #342 (line in Coconut source)

class HandlerData(_coconut.NamedTuple("HandlerData", [("handlerRequest", 'YesodRequest'), ("handlerEnv", 'RunHandlerEnv'), ("handlerState", 'IORef[GHState]'), ("handlerResource", 'InternalState')])):  #366 (line in Coconut source)
    """
    data HandlerData child site = HandlerData
        { handlerRequest :: YesodRequest
        , handlerEnv :: RunHandlerEnv child site
        , handlerState :: IORef GHState
        , handlerResource :: InternalState
        }
    """  #379 (line in Coconut source)


    __slots__ = ()  #366 (line in Coconut source)
    _coconut_is_data = True  #366 (line in Coconut source)
    __match_args__ = ('handlerRequest', 'handlerEnv', 'handlerState', 'handlerResource')  #366 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #366 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #366 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #366 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #366 (line in Coconut source)
    def __eq__(self, other):  #366 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #366 (line in Coconut source)
    def __hash__(self):  #366 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #366 (line in Coconut source)
    if not TYPE_CHECKING:  #366 (line in Coconut source)
        handlerRequest: YesodRequest  #366 (line in Coconut source)
        handlerEnv: RunHandlerEnv  #366 (line in Coconut source)
        handlerState: IORef[GHState]  #366 (line in Coconut source)
        handlerResource: InternalState  #366 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #366 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #366 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #366 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #366 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #366 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handlerRequest, handlerEnv, handlerState, handlerResource,) = _coconut.data_field_getters(4)  #366 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #366 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('handlerRequest', 'handlerEnv', 'handlerState', 'handlerResource'))  #366 (line in Coconut source)

class YesodRunnerEnv(_coconut.NamedTuple("YesodRunnerEnv", [("yreLogger", 'Logger'), ("yreSite", 'T.Any'), ("yreSessionBackend", 'Maybe[SessionBackend]'), ("yreGetMaxExpires", 'IO[str]')])):  #382 (line in Coconut source)
    """
    data YesodRunnerEnv site = YesodRunnerEnv
        { yreLogger :: Logger
        , yreSite :: site
        , yreSessionBackend :: Maybe SessionBackend
        , yreGetMaxExpires :: IO Text
        }
    """  #395 (line in Coconut source)


    __slots__ = ()  #382 (line in Coconut source)
    _coconut_is_data = True  #382 (line in Coconut source)
    __match_args__ = ('yreLogger', 'yreSite', 'yreSessionBackend', 'yreGetMaxExpires')  #382 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #382 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #382 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #382 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #382 (line in Coconut source)
    def __eq__(self, other):  #382 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #382 (line in Coconut source)
    def __hash__(self):  #382 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #382 (line in Coconut source)
    if not TYPE_CHECKING:  #382 (line in Coconut source)
        yreLogger: Logger  #382 (line in Coconut source)
        yreSite: T.Any  #382 (line in Coconut source)
        yreSessionBackend: Maybe[SessionBackend]  #382 (line in Coconut source)
        yreGetMaxExpires: IO[str]  #382 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #382 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #382 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #382 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #382 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #382 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (yreLogger, yreSite, yreSessionBackend, yreGetMaxExpires,) = _coconut.data_field_getters(4)  #382 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #382 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('yreLogger', 'yreSite', 'yreSessionBackend', 'yreGetMaxExpires'))  #382 (line in Coconut source)

class YesodSubRunnerEnv(_coconut.NamedTuple("YesodSubRunnerEnv", [("ysreParentRunner", '_coconut.typing.Callable[[T.Any, YesodRunnerEnv, Maybe[T.Any]], Application]'), ("ysreSub", 'T.Any'), ("ysreToParentRoute", '_coconut.typing.Callable[[T.Any], T.Any]'), ("ysreParentEnv", 'YesodRunnerEnv')])):  #398 (line in Coconut source)
    """
    data YesodSubRunnerEnv sub parent = YesodSubRunnerEnv
        { ysreParentRunner :: HandlerFor parent TypedContent -> YesodRunnerEnv parent -> Maybe (Route parent) -> Application
        , ysreGetSub :: parent -> sub
        , ysreToParentRoute :: Route sub -> Route parent
        , ysreParentEnv :: YesodRunnerEnv parent
        }
    -- (here, with the subsite itself)
    """  #412 (line in Coconut source)


    # The monads:


    __slots__ = ()  #398 (line in Coconut source)
    _coconut_is_data = True  #398 (line in Coconut source)
    __match_args__ = ('ysreParentRunner', 'ysreSub', 'ysreToParentRoute', 'ysreParentEnv')  #398 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #398 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #398 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #398 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #398 (line in Coconut source)
    def __eq__(self, other):  #398 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #398 (line in Coconut source)
    def __hash__(self):  #398 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #398 (line in Coconut source)
    if not TYPE_CHECKING:  #398 (line in Coconut source)
        ysreParentRunner: _coconut.typing.Callable[[T.Any, YesodRunnerEnv, Maybe[T.Any]], Application]  #398 (line in Coconut source)
        ysreSub: T.Any  #398 (line in Coconut source)
        ysreToParentRoute: _coconut.typing.Callable[[T.Any], T.Any]  #398 (line in Coconut source)
        ysreParentEnv: YesodRunnerEnv  #398 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #398 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #398 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #398 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #398 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #398 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ysreParentRunner, ysreSub, ysreToParentRoute, ysreParentEnv,) = _coconut.data_field_getters(4)  #398 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #398 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ysreParentRunner', 'ysreSub', 'ysreToParentRoute', 'ysreParentEnv'))  #398 (line in Coconut source)

_coconut_typevar_Site_1 = _coconut.typing.TypeVar("_coconut_typevar_Site_1", infer_variance=True)  #418 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #418 (line in Coconut source)
if TYPE_CHECKING:  #418 (line in Coconut source)
    class _coconut_data_fields_HandlerFor(_coconut.typing.Tuple['ReaderT[HandlerData, IO, _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Site_1, _coconut_typevar_A_0]):  #418 (line in Coconut source)
        __match_args__ = ('unHandlerFor',)  #418 (line in Coconut source)
        def __new__(cls,  #418 (line in Coconut source)
            unHandlerFor: 'ReaderT[HandlerData, IO, _coconut_typevar_A_0]') -> 'HandlerFor[_coconut.typing.Any, _coconut_typevar_A_0]':  #419 (line in Coconut source)
            raise _coconut.NotImplementedError()  #418 (line in Coconut source)
        @_coconut.property  #418 (line in Coconut source)
        def unHandlerFor(self) -> 'ReaderT[HandlerData, IO, _coconut_typevar_A_0]':  #418 (line in Coconut source)
            raise _coconut.NotImplementedError()  #418 (line in Coconut source)
else:  #418 (line in Coconut source)
    class _coconut_data_fields_HandlerFor(_coconut.NamedTuple("HandlerFor", [("unHandlerFor", 'ReaderT[HandlerData, IO, _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_Site_1, _coconut_typevar_A_0]):  #418 (line in Coconut source)
        __slots__ = ()  #418 (line in Coconut source)
class HandlerFor(_coconut_data_fields_HandlerFor[_coconut_typevar_Site_1, _coconut_typevar_A_0],  #418 (line in Coconut source)
    MonadNewtype[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_Site_1, _coconut_typevar_A_0]):  #420 (line in Coconut source)
    """
    newtype HandlerFor site a = HandlerFor { unHandlerFor :: HandlerData site site -> IO a }
    -- what handles a request of a site: a Monad, MonadIO, MonadUnliftIO,
    --  MonadReader (HandlerData site site), MonadThrow, MonadResource, and
    --  MonadLogger
    """  #426 (line in Coconut source)

    __slots__ = ()  #418 (line in Coconut source)
    _coconut_is_data = True  #418 (line in Coconut source)
    __match_args__ = ('unHandlerFor',)  #418 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #418 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #418 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #418 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #418 (line in Coconut source)
    def __eq__(self, other):  #418 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #418 (line in Coconut source)
    def __hash__(self):  #418 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #418 (line in Coconut source)
    if not TYPE_CHECKING:  #418 (line in Coconut source)
        unHandlerFor: ReaderT[HandlerData, IO, _coconut_typevar_A_0]  #418 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #418 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #418 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #418 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #418 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #418 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #418 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unHandlerFor,) = _coconut.data_field_getters(1)  #418 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #418 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #418 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #418 (line in Coconut source)
        __iter_getitem__ = None  #418 (line in Coconut source)

    @staticmethod  #428 (line in Coconut source)
    @_coconut_tco  #429 (line in Coconut source)
    def __liftHandler__(m: T.Any) -> HandlerFor[T.Any, T.Any]:  #429 (line in Coconut source)
        return _coconut_tail_call_of(HandlerFor.resolve)(m)  #429 (line in Coconut source)


    @staticmethod  #431 (line in Coconut source)
    @_coconut_tco  #432 (line in Coconut source)
    def __liftSubHandler__(m: T.Any) -> HandlerFor[T.Any, T.Any]:  #432 (line in Coconut source)
        return _coconut_tail_call_of(handlerFor)(lambda hd: runSubHandlerFor(m, hd))  #433 (line in Coconut source)


    @staticmethod  #435 (line in Coconut source)
    @_coconut_tco  #436 (line in Coconut source)
    def __liftResourceT__(m: T.Any) -> HandlerFor[T.Any, T.Any]:  #436 (line in Coconut source)
        return _coconut_tail_call_of(handlerFor)(lambda hd: runInternalState(m, hd.handlerResource))  #437 (line in Coconut source)


    @staticmethod  #439 (line in Coconut source)
    @_coconut_tco  #440 (line in Coconut source)
    def __monadLoggerLog__(  #440 (line in Coconut source)
        loc: SrcLoc,  #441 (line in Coconut source)
        source: LogSource,  #442 (line in Coconut source)
        level: LogLevel,  #443 (line in Coconut source)
        msg: str  #444 (line in Coconut source)
        ) -> HandlerFor[T.Any, Unit]:  #445 (line in Coconut source)
        return _coconut_tail_call_of(handlerFor)(lambda hd: hd.handlerEnv.rheLog(loc, source, level, msg))  #446 (line in Coconut source)


    @staticmethod  #448 (line in Coconut source)
    @_coconut_tco  #449 (line in Coconut source)
    def __askLoggerIO__() -> HandlerFor[T.Any, LogFunc]:  #449 (line in Coconut source)
        return _coconut_tail_call_of(handlerFor)(lambda hd: IO.__pure__(hd.handlerEnv.rheLog))  #450 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unHandlerFor',))  #450 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #453 (line in Coconut source)

def handlerFor(func: _coconut.typing.Callable[[HandlerData], IO[_coconut_typevar_A_1]]) -> HandlerFor[T.Any, _coconut_typevar_A_1]:  #453 (line in Coconut source)
    """
    HandlerFor :: (HandlerData site site -> IO a) -> HandlerFor site a
    """  #456 (line in Coconut source)
    return T.cast(T.Any, HandlerFor)(ReaderT(func))  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handlerFor)  #453 (line in Coconut source)


@_coconut_tco  #460 (line in Coconut source)
def deferred(make: _coconut.typing.Callable[[], T.Any]) -> T.Any:  #460 (line in Coconut source)
    """
    A handler that's only made when it's run, so that whatever goes wrong in
    making it is the site's to handle. (A tuple holds it until then, for what
    an IO returns might be a pure that's still to become one.)
    """  #465 (line in Coconut source)
    return _coconut_tail_call_of((bind))(T.cast(T.Any, liftIO(IO(lambda: (make(),)))), _coconut.operator.itemgetter((0)))  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deferred)  #460 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #469 (line in Coconut source)

@_coconut_tco  #472 (line in Coconut source)
def runHandlerFor(m: HandlerFor[T.Any, _coconut_typevar_A_2], hd: HandlerData) -> IO[_coconut_typevar_A_2]:  #469 (line in Coconut source)
    """
    unHandlerFor :: HandlerFor site a -> HandlerData site site -> IO a
    """  #472 (line in Coconut source)
    return _coconut_tail_call_of(runReaderT)(HandlerFor.resolve(m).unHandlerFor, hd)  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runHandlerFor)  #469 (line in Coconut source)


_coconut_typevar_Sub_0 = _coconut.typing.TypeVar("_coconut_typevar_Sub_0", infer_variance=True)  #476 (line in Coconut source)
_coconut_typevar_Site_2 = _coconut.typing.TypeVar("_coconut_typevar_Site_2", infer_variance=True)  #476 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #476 (line in Coconut source)
if TYPE_CHECKING:  #476 (line in Coconut source)
    class _coconut_data_fields_SubHandlerFor(_coconut.typing.Tuple['ReaderT[HandlerData, IO, _coconut_typevar_A_3]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Sub_0, _coconut_typevar_Site_2, _coconut_typevar_A_3]):  #476 (line in Coconut source)
        __match_args__ = ('unSubHandlerFor',)  #476 (line in Coconut source)
        def __new__(cls,  #476 (line in Coconut source)
            unSubHandlerFor: 'ReaderT[HandlerData, IO, _coconut_typevar_A_3]') -> 'SubHandlerFor[_coconut.typing.Any, _coconut.typing.Any, _coconut_typevar_A_3]':  #477 (line in Coconut source)
            raise _coconut.NotImplementedError()  #476 (line in Coconut source)
        @_coconut.property  #476 (line in Coconut source)
        def unSubHandlerFor(self) -> 'ReaderT[HandlerData, IO, _coconut_typevar_A_3]':  #476 (line in Coconut source)
            raise _coconut.NotImplementedError()  #476 (line in Coconut source)
else:  #476 (line in Coconut source)
    class _coconut_data_fields_SubHandlerFor(_coconut.NamedTuple("SubHandlerFor", [("unSubHandlerFor", 'ReaderT[HandlerData, IO, _coconut_typevar_A_3]')]), _coconut.typing.Generic[_coconut_typevar_Sub_0, _coconut_typevar_Site_2, _coconut_typevar_A_3]):  #476 (line in Coconut source)
        __slots__ = ()  #476 (line in Coconut source)
class SubHandlerFor(_coconut_data_fields_SubHandlerFor[_coconut_typevar_Sub_0, _coconut_typevar_Site_2, _coconut_typevar_A_3],  #476 (line in Coconut source)
    MonadNewtype[_coconut_typevar_A_3], _coconut.typing.Generic[_coconut_typevar_Sub_0, _coconut_typevar_Site_2, _coconut_typevar_A_3]):  #478 (line in Coconut source)
    """
    newtype SubHandlerFor sub master a = SubHandlerFor { unSubHandlerFor :: HandlerData sub master -> IO a }
    -- what handles a request of a site inside of another one, as HandlerFor does
    """  #482 (line in Coconut source)

    __slots__ = ()  #476 (line in Coconut source)
    _coconut_is_data = True  #476 (line in Coconut source)
    __match_args__ = ('unSubHandlerFor',)  #476 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #476 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #476 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #476 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #476 (line in Coconut source)
    def __eq__(self, other):  #476 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #476 (line in Coconut source)
    def __hash__(self):  #476 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #476 (line in Coconut source)
    if not TYPE_CHECKING:  #476 (line in Coconut source)
        unSubHandlerFor: ReaderT[HandlerData, IO, _coconut_typevar_A_3]  #476 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #476 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #476 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #476 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #476 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #476 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #476 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unSubHandlerFor,) = _coconut.data_field_getters(1)  #476 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #476 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #476 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #476 (line in Coconut source)
        __iter_getitem__ = None  #476 (line in Coconut source)

    @staticmethod  #484 (line in Coconut source)
    @_coconut_tco  #485 (line in Coconut source)
    def __liftHandler__(m: T.Any) -> SubHandlerFor[T.Any, T.Any, T.Any]:  #485 (line in Coconut source)
        return _coconut_tail_call_of(subHandlerFor)(lambda hd: runHandlerFor(m, _in_master(hd)))  #486 (line in Coconut source)


    @staticmethod  #488 (line in Coconut source)
    @_coconut_tco  #489 (line in Coconut source)
    def __liftSubHandler__(m: T.Any) -> SubHandlerFor[T.Any, T.Any, T.Any]:  #489 (line in Coconut source)
        return _coconut_tail_call_of(SubHandlerFor.resolve)(m)  #490 (line in Coconut source)


    @staticmethod  #492 (line in Coconut source)
    @_coconut_tco  #493 (line in Coconut source)
    def __liftResourceT__(m: T.Any) -> SubHandlerFor[T.Any, T.Any, T.Any]:  #493 (line in Coconut source)
        return _coconut_tail_call_of(SubHandlerFor.__liftHandler__)(HandlerFor.__liftResourceT__(m))  #494 (line in Coconut source)


    @staticmethod  #496 (line in Coconut source)
    @_coconut_tco  #497 (line in Coconut source)
    def __monadLoggerLog__(  #497 (line in Coconut source)
        loc: SrcLoc,  #498 (line in Coconut source)
        source: LogSource,  #499 (line in Coconut source)
        level: LogLevel,  #500 (line in Coconut source)
        msg: str  #501 (line in Coconut source)
        ) -> SubHandlerFor[T.Any, T.Any, Unit]:  #502 (line in Coconut source)
        return _coconut_tail_call_of(SubHandlerFor.__liftHandler__)(  #503 (line in Coconut source)
            HandlerFor.__monadLoggerLog__(loc, source, level, msg))  #504 (line in Coconut source)


    @staticmethod  #507 (line in Coconut source)
    @_coconut_tco  #508 (line in Coconut source)
    def __askLoggerIO__() -> SubHandlerFor[T.Any, T.Any, LogFunc]:  #508 (line in Coconut source)
        return _coconut_tail_call_of(SubHandlerFor.__liftHandler__)(HandlerFor.__askLoggerIO__())  #509 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unSubHandlerFor',))  #509 (line in Coconut source)

_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #512 (line in Coconut source)

def subHandlerFor(func: _coconut.typing.Callable[[HandlerData], IO[_coconut_typevar_A_4]]) -> SubHandlerFor[T.Any, T.Any, _coconut_typevar_A_4]:  #512 (line in Coconut source)
    """
    SubHandlerFor :: (HandlerData sub master -> IO a) -> SubHandlerFor sub master a
    """  #515 (line in Coconut source)
    return T.cast(T.Any, SubHandlerFor)(ReaderT(func))  #516 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subHandlerFor)  #512 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #519 (line in Coconut source)

@_coconut_tco  #525 (line in Coconut source)
def runSubHandlerFor(  #519 (line in Coconut source)
    m: SubHandlerFor[T.Any, T.Any, _coconut_typevar_A_5],  #520 (line in Coconut source)
    hd: HandlerData  #521 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_5]:  #522 (line in Coconut source)
    """
    unSubHandlerFor :: SubHandlerFor sub master a -> HandlerData sub master -> IO a
    """  #525 (line in Coconut source)
    return _coconut_tail_call_of(runReaderT)(SubHandlerFor.resolve(m).unSubHandlerFor, hd)  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSubHandlerFor)  #519 (line in Coconut source)


@_coconut_tco  #529 (line in Coconut source)
def _in_master(hd: HandlerData) -> HandlerData:  #529 (line in Coconut source)
    """What a subsite's handler knows, for a handler of the site that it's in."""  #530 (line in Coconut source)
    _coconut_where_env_0 = hd.handlerEnv  #538 (line in Coconut source)


    # What a widget adds to a page:


    return _coconut_tail_call_of(hd._replace)(  #531 (line in Coconut source)
        handlerEnv=_coconut_where_env_0._replace(  #532 (line in Coconut source)
            rheRoute=_coconut_where_env_0.rheRoute.__fmap__(_coconut_where_env_0.rheRouteToMaster),  #533 (line in Coconut source)
            rheRouteToMaster=ident,  #534 (line in Coconut source)
            rheChild=_coconut_where_env_0.rheSite))  #535 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_master)  #529 (line in Coconut source)


_coconut_typevar_U_0 = _coconut.typing.TypeVar("_coconut_typevar_U_0", infer_variance=True)  #544 (line in Coconut source)
class _coconut_union_Location(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_U_0]):  #544 (line in Coconut source)
    """
    data Location url = Local url | Remote Text
    """  #547 (line in Coconut source)
    __slots__ = ()  #544 (line in Coconut source)
    if TYPE_CHECKING:  #544 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Location[_coconut.typing.Any]], ...]]'  #544 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Location[_coconut.typing.Any]]]'  #544 (line in Coconut source)
    else:  #544 (line in Coconut source)
        _coconut_union_variants = ('Local', 'Remote')  #544 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Location = _coconut.class_named(_coconut_py_str('Location'))(_coconut_union_Location)  #544 (line in Coconut source)
if TYPE_CHECKING:  #548 (line in Coconut source)
    class _coconut_data_fields_Local(_coconut.typing.Tuple['_coconut_typevar_U_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_U_0]):  #548 (line in Coconut source)
        __match_args__ = ('route',)  #548 (line in Coconut source)
        def __new__(cls, route: '_coconut_typevar_U_0'):  #548 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #548 (line in Coconut source)
        @_coconut.property  #548 (line in Coconut source)
        def route(self) -> '_coconut_typevar_U_0':  #548 (line in Coconut source)
            raise _coconut.NotImplementedError()  #548 (line in Coconut source)
else:  #548 (line in Coconut source)
    class _coconut_data_fields_Local(_coconut.NamedTuple("Local", [("route", '_coconut_typevar_U_0')]), _coconut.typing.Generic[_coconut_typevar_U_0]):  #548 (line in Coconut source)
        __slots__ = ()  #548 (line in Coconut source)
class Local(_coconut_union_Location[_coconut_typevar_U_0], _coconut_data_fields_Local[_coconut_typevar_U_0], _coconut.union_variant):  #548 (line in Coconut source)
    __slots__ = ()  #548 (line in Coconut source)
    _coconut_is_data = True  #548 (line in Coconut source)
    __match_args__ = ('route',)  #548 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #548 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #548 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #548 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #548 (line in Coconut source)
    def __eq__(self, other):  #548 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #548 (line in Coconut source)
    def __hash__(self):  #548 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #548 (line in Coconut source)
    if not TYPE_CHECKING:  #548 (line in Coconut source)
        route: _coconut_typevar_U_0  #548 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #548 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #548 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #548 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #548 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #548 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #548 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (route,) = _coconut.data_field_getters(1)  #548 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #548 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('route',))  #548 (line in Coconut source)
if TYPE_CHECKING:  #549 (line in Coconut source)
    class _coconut_data_fields_Remote(_coconut.typing.Tuple['str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_U_0]):  #549 (line in Coconut source)
        __match_args__ = ('url',)  #549 (line in Coconut source)
        def __new__(cls, url: 'str') -> 'Remote[_coconut.typing.Any]':  #549 (line in Coconut source)
            raise _coconut.NotImplementedError()  #549 (line in Coconut source)
        @_coconut.property  #549 (line in Coconut source)
        def url(self) -> 'str':  #549 (line in Coconut source)
            raise _coconut.NotImplementedError()  #549 (line in Coconut source)
else:  #549 (line in Coconut source)
    class _coconut_data_fields_Remote(_coconut.NamedTuple("Remote", [("url", 'str')]), _coconut.typing.Generic[_coconut_typevar_U_0]):  #549 (line in Coconut source)
        __slots__ = ()  #549 (line in Coconut source)
class Remote(_coconut_union_Location[_coconut_typevar_U_0], _coconut_data_fields_Remote[_coconut_typevar_U_0], _coconut.union_variant):  #549 (line in Coconut source)
    __slots__ = ()  #549 (line in Coconut source)
    _coconut_is_data = True  #549 (line in Coconut source)
    __match_args__ = ('url',)  #549 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #549 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #549 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #549 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #549 (line in Coconut source)
    def __eq__(self, other):  #549 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #549 (line in Coconut source)
    def __hash__(self):  #549 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #549 (line in Coconut source)
    if not TYPE_CHECKING:  #549 (line in Coconut source)
        url: str  #549 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #549 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #549 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #549 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #549 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #549 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #549 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (url,) = _coconut.data_field_getters(1)  #549 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #549 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('url',))  #549 (line in Coconut source)


if TYPE_CHECKING:  #544 (line in Coconut source)
    Location: _coconut.typing.TypeAlias = _coconut.typing.Union[Local[_coconut_typevar_U_0], Remote[_coconut_typevar_U_0]]  #544 (line in Coconut source)
else:  #544 (line in Coconut source)
    _coconut_union_Location.__union_variants__ = (Local, Remote)  #544 (line in Coconut source)
    _coconut_union_Location.__union__ = _coconut_union_Location  #544 (line in Coconut source)
    Location = _coconut_union_Location  #544 (line in Coconut source)

_coconut_typevar_U_1 = _coconut.typing.TypeVar("_coconut_typevar_U_1", infer_variance=True)  #552 (line in Coconut source)
if TYPE_CHECKING:  #552 (line in Coconut source)
    class _coconut_data_fields_Script(_coconut.typing.Tuple['Location[_coconut_typevar_U_1]', '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_U_1]):  #552 (line in Coconut source)
        __match_args__ = ('scriptLocation', 'scriptAttributes')  #552 (line in Coconut source)
        def __new__(cls, scriptLocation: 'Location[_coconut_typevar_U_1]', scriptAttributes: '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'):  #552 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #552 (line in Coconut source)
        @_coconut.property  #552 (line in Coconut source)
        def scriptLocation(self) -> 'Location[_coconut_typevar_U_1]':  #552 (line in Coconut source)
            raise _coconut.NotImplementedError()  #552 (line in Coconut source)
        @_coconut.property  #552 (line in Coconut source)
        def scriptAttributes(self) -> '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]':  #552 (line in Coconut source)
            raise _coconut.NotImplementedError()  #552 (line in Coconut source)
else:  #552 (line in Coconut source)
    class _coconut_data_fields_Script(_coconut.NamedTuple("Script", [("scriptLocation", 'Location[_coconut_typevar_U_1]'), ("scriptAttributes", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]')]), _coconut.typing.Generic[_coconut_typevar_U_1]):  #552 (line in Coconut source)
        __slots__ = ()  #552 (line in Coconut source)
class Script(_coconut_data_fields_Script[_coconut_typevar_U_1], _coconut.typing.Generic[_coconut_typevar_U_1]):  #552 (line in Coconut source)
    """
    data Script url = Script {scriptLocation :: Location url, scriptAttributes :: [(Text, Text)]}
    """  #555 (line in Coconut source)


    __slots__ = ()  #552 (line in Coconut source)
    _coconut_is_data = True  #552 (line in Coconut source)
    __match_args__ = ('scriptLocation', 'scriptAttributes')  #552 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #552 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #552 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #552 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #552 (line in Coconut source)
    def __eq__(self, other):  #552 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #552 (line in Coconut source)
    def __hash__(self):  #552 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #552 (line in Coconut source)
    if not TYPE_CHECKING:  #552 (line in Coconut source)
        scriptLocation: Location[_coconut_typevar_U_1]  #552 (line in Coconut source)
        scriptAttributes: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]  #552 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #552 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #552 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #552 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #552 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #552 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #552 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (scriptLocation, scriptAttributes,) = _coconut.data_field_getters(2)  #552 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #552 (line in Coconut source)
    def __new__(cls, scriptLocation: Location[_coconut_typevar_U_1], scriptAttributes: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]=()):  #552 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (scriptLocation, scriptAttributes))  #552 (line in Coconut source)
    if not TYPE_CHECKING:  #552 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #552 (line in Coconut source)
        _field_defaults = {"scriptAttributes": __new__.__defaults__[0]}  #552 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('scriptLocation', 'scriptAttributes'))  #552 (line in Coconut source)

_coconut_typevar_U_2 = _coconut.typing.TypeVar("_coconut_typevar_U_2", infer_variance=True)  #558 (line in Coconut source)
if TYPE_CHECKING:  #558 (line in Coconut source)
    class _coconut_data_fields_Stylesheet(_coconut.typing.Tuple['Location[_coconut_typevar_U_2]', '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_U_2]):  #558 (line in Coconut source)
        __match_args__ = ('styleLocation', 'styleAttributes')  #558 (line in Coconut source)
        def __new__(cls, styleLocation: 'Location[_coconut_typevar_U_2]', styleAttributes: '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'):  #558 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #558 (line in Coconut source)
        @_coconut.property  #558 (line in Coconut source)
        def styleLocation(self) -> 'Location[_coconut_typevar_U_2]':  #558 (line in Coconut source)
            raise _coconut.NotImplementedError()  #558 (line in Coconut source)
        @_coconut.property  #558 (line in Coconut source)
        def styleAttributes(self) -> '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]':  #558 (line in Coconut source)
            raise _coconut.NotImplementedError()  #558 (line in Coconut source)
else:  #558 (line in Coconut source)
    class _coconut_data_fields_Stylesheet(_coconut.NamedTuple("Stylesheet", [("styleLocation", 'Location[_coconut_typevar_U_2]'), ("styleAttributes", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]')]), _coconut.typing.Generic[_coconut_typevar_U_2]):  #558 (line in Coconut source)
        __slots__ = ()  #558 (line in Coconut source)
class Stylesheet(_coconut_data_fields_Stylesheet[_coconut_typevar_U_2], _coconut.typing.Generic[_coconut_typevar_U_2]):  #558 (line in Coconut source)
    """
    data Stylesheet url = Stylesheet {styleLocation :: Location url, styleAttributes :: [(Text, Text)]}
    """  #561 (line in Coconut source)


    __slots__ = ()  #558 (line in Coconut source)
    _coconut_is_data = True  #558 (line in Coconut source)
    __match_args__ = ('styleLocation', 'styleAttributes')  #558 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #558 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #558 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #558 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #558 (line in Coconut source)
    def __eq__(self, other):  #558 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #558 (line in Coconut source)
    def __hash__(self):  #558 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #558 (line in Coconut source)
    if not TYPE_CHECKING:  #558 (line in Coconut source)
        styleLocation: Location[_coconut_typevar_U_2]  #558 (line in Coconut source)
        styleAttributes: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]  #558 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #558 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #558 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #558 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #558 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #558 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #558 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (styleLocation, styleAttributes,) = _coconut.data_field_getters(2)  #558 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #558 (line in Coconut source)
    def __new__(cls, styleLocation: Location[_coconut_typevar_U_2], styleAttributes: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]=()):  #558 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (styleLocation, styleAttributes))  #558 (line in Coconut source)
    if not TYPE_CHECKING:  #558 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #558 (line in Coconut source)
        _field_defaults = {"styleAttributes": __new__.__defaults__[0]}  #558 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('styleLocation', 'styleAttributes'))  #558 (line in Coconut source)

class CssBuilder(_coconut.NamedTuple("CssBuilder", [("unCssBuilder", 'str')])):  #564 (line in Coconut source)
    """
    newtype CssBuilder = CssBuilder { unCssBuilder :: Builder }
    -- CSS as text
    """  #568 (line in Coconut source)


    __slots__ = ()  #564 (line in Coconut source)
    _coconut_is_data = True  #564 (line in Coconut source)
    __match_args__ = ('unCssBuilder',)  #564 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #564 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #564 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #564 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #564 (line in Coconut source)
    def __eq__(self, other):  #564 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #564 (line in Coconut source)
    def __hash__(self):  #564 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #564 (line in Coconut source)
    if not TYPE_CHECKING:  #564 (line in Coconut source)
        unCssBuilder: str  #564 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #564 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #564 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #564 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #564 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #564 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unCssBuilder,) = _coconut.data_field_getters(1)  #564 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #564 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unCssBuilder',))  #564 (line in Coconut source)

class GWData(_coconut.NamedTuple("GWData", [("gwdBody", 'Html'), ("gwdTitle", 'Maybe[Html]'), ("gwdDescription", 'Maybe[str]'), ("gwdScripts", '_coconut.typing.Sequence[Script[T.Any]]'), ("gwdStylesheets", '_coconut.typing.Sequence[Stylesheet[T.Any]]'), ("gwdCss", 'T.Mapping[Maybe[str], str]'), ("gwdJavascript", 'Maybe[Javascript]'), ("gwdHead", 'Html')])):  #571 (line in Coconut source)
    """
    data GWData a = GWData
        { gwdBody :: Body a
        , gwdTitle :: Last Title
        , gwdDescription :: Last Description
        , gwdScripts :: UniqueList (Script a)
        , gwdStylesheets :: UniqueList (Stylesheet a)
        , gwdCss :: Map (Maybe Text) (CssBuilderUrl a)
        , gwdJavascript :: Maybe (JavascriptUrl a)
        , gwdHead :: Head a
        }
    -- what widgets have added to a page so far, whose URLs are already text
    --  here (in Haskell, these are still functions). CSS is by its media type.
    """  #594 (line in Coconut source)


    __slots__ = ()  #571 (line in Coconut source)
    _coconut_is_data = True  #571 (line in Coconut source)
    __match_args__ = ('gwdBody', 'gwdTitle', 'gwdDescription', 'gwdScripts', 'gwdStylesheets', 'gwdCss', 'gwdJavascript', 'gwdHead')  #571 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #571 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #571 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #571 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #571 (line in Coconut source)
    def __eq__(self, other):  #571 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #571 (line in Coconut source)
    def __hash__(self):  #571 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #571 (line in Coconut source)
    if not TYPE_CHECKING:  #571 (line in Coconut source)
        gwdBody: Html  #571 (line in Coconut source)
        gwdTitle: Maybe[Html]  #571 (line in Coconut source)
        gwdDescription: Maybe[str]  #571 (line in Coconut source)
        gwdScripts: _coconut.typing.Sequence[Script[T.Any]]  #571 (line in Coconut source)
        gwdStylesheets: _coconut.typing.Sequence[Stylesheet[T.Any]]  #571 (line in Coconut source)
        gwdCss: T.Mapping[Maybe[str], str]  #571 (line in Coconut source)
        gwdJavascript: Maybe[Javascript]  #571 (line in Coconut source)
        gwdHead: Html  #571 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #571 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #571 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #571 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #571 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #571 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (gwdBody, gwdTitle, gwdDescription, gwdScripts, gwdStylesheets, gwdCss, gwdJavascript, gwdHead,) = _coconut.data_field_getters(8)  #571 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #571 (line in Coconut source)
    def __new__(cls,  #571 (line in Coconut source)
        gwdBody: Html=toHtml(""),  #572 (line in Coconut source)
        gwdTitle: Maybe[Html]=nothing,  #573 (line in Coconut source)
        gwdDescription: Maybe[str]=nothing,  #574 (line in Coconut source)
        gwdScripts: _coconut.typing.Sequence[Script[T.Any]]=[],  #575 (line in Coconut source)
        gwdStylesheets: _coconut.typing.Sequence[Stylesheet[T.Any]]=[],  #576 (line in Coconut source)
        gwdCss: T.Mapping[Maybe[str], str]=_coconut_frozendict(),  #577 (line in Coconut source)
        gwdJavascript: Maybe[Javascript]=nothing,  #578 (line in Coconut source)
        gwdHead: Html=toHtml("")):  #579 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (gwdBody, gwdTitle, gwdDescription, gwdScripts, gwdStylesheets, gwdCss, gwdJavascript, gwdHead))  #571 (line in Coconut source)
    if not TYPE_CHECKING:  #571 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7]}  #571 (line in Coconut source)
        _field_defaults = {"gwdBody": __new__.__defaults__[0], "gwdTitle": __new__.__defaults__[1], "gwdDescription": __new__.__defaults__[2], "gwdScripts": __new__.__defaults__[3], "gwdStylesheets": __new__.__defaults__[4], "gwdCss": __new__.__defaults__[5], "gwdJavascript": __new__.__defaults__[6], "gwdHead": __new__.__defaults__[7]}  #571 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('gwdBody', 'gwdTitle', 'gwdDescription', 'gwdScripts', 'gwdStylesheets', 'gwdCss', 'gwdJavascript', 'gwdHead'))  #571 (line in Coconut source)

@_coconut_tco  #597 (line in Coconut source)
def add_css(data_: GWData, media: Maybe[str], css: str) -> GWData:  #597 (line in Coconut source)
    """A page with some more CSS."""  #598 (line in Coconut source)
    return _coconut_tail_call_of(data_._replace)(  #599 (line in Coconut source)
        gwdCss=_coconut_frozendict({**data_.gwdCss, media: data_.gwdCss.get(media, "") + css}))  #600 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(add_css)  #597 (line in Coconut source)


_coconut_typevar_U_3 = _coconut.typing.TypeVar("_coconut_typevar_U_3", infer_variance=True)  #604 (line in Coconut source)
if TYPE_CHECKING:  #604 (line in Coconut source)
    class _coconut_data_fields_PageContent(_coconut.typing.Tuple['Html', 'Maybe[str]', 'HtmlUrl[_coconut_typevar_U_3]', 'HtmlUrl[_coconut_typevar_U_3]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_U_3]):  #604 (line in Coconut source)
        __match_args__ = ('pageTitle', 'pageDescription', 'pageHead', 'pageBody')  #604 (line in Coconut source)
        def __new__(cls,  #604 (line in Coconut source)
            pageTitle: 'Html',  #605 (line in Coconut source)
            pageDescription: 'Maybe[str]',  #606 (line in Coconut source)
            pageHead: 'HtmlUrl[_coconut_typevar_U_3]',  #607 (line in Coconut source)
            pageBody: 'HtmlUrl[_coconut_typevar_U_3]'):  #608 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #604 (line in Coconut source)
        @_coconut.property  #604 (line in Coconut source)
        def pageTitle(self) -> 'Html':  #604 (line in Coconut source)
            raise _coconut.NotImplementedError()  #604 (line in Coconut source)
        @_coconut.property  #604 (line in Coconut source)
        def pageDescription(self) -> 'Maybe[str]':  #604 (line in Coconut source)
            raise _coconut.NotImplementedError()  #604 (line in Coconut source)
        @_coconut.property  #604 (line in Coconut source)
        def pageHead(self) -> 'HtmlUrl[_coconut_typevar_U_3]':  #604 (line in Coconut source)
            raise _coconut.NotImplementedError()  #604 (line in Coconut source)
        @_coconut.property  #604 (line in Coconut source)
        def pageBody(self) -> 'HtmlUrl[_coconut_typevar_U_3]':  #604 (line in Coconut source)
            raise _coconut.NotImplementedError()  #604 (line in Coconut source)
else:  #604 (line in Coconut source)
    class _coconut_data_fields_PageContent(_coconut.NamedTuple("PageContent", [("pageTitle", 'Html'), ("pageDescription", 'Maybe[str]'), ("pageHead", 'HtmlUrl[_coconut_typevar_U_3]'), ("pageBody", 'HtmlUrl[_coconut_typevar_U_3]')]), _coconut.typing.Generic[_coconut_typevar_U_3]):  #604 (line in Coconut source)
        __slots__ = ()  #604 (line in Coconut source)
class PageContent(_coconut_data_fields_PageContent[_coconut_typevar_U_3], _coconut.typing.Generic[_coconut_typevar_U_3]):  #604 (line in Coconut source)
    """
    data PageContent url = PageContent
        { pageTitle :: Html
        , pageDescription :: Maybe Text
        , pageHead :: HtmlUrl url
        , pageBody :: HtmlUrl url
        }
    -- a whole page, for a layout to put in its template
    """  #618 (line in Coconut source)


    __slots__ = ()  #604 (line in Coconut source)
    _coconut_is_data = True  #604 (line in Coconut source)
    __match_args__ = ('pageTitle', 'pageDescription', 'pageHead', 'pageBody')  #604 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #604 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #604 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #604 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #604 (line in Coconut source)
    def __eq__(self, other):  #604 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #604 (line in Coconut source)
    def __hash__(self):  #604 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #604 (line in Coconut source)
    if not TYPE_CHECKING:  #604 (line in Coconut source)
        pageTitle: Html  #604 (line in Coconut source)
        pageDescription: Maybe[str]  #604 (line in Coconut source)
        pageHead: HtmlUrl[_coconut_typevar_U_3]  #604 (line in Coconut source)
        pageBody: HtmlUrl[_coconut_typevar_U_3]  #604 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #604 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #604 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #604 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #604 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #604 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #604 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pageTitle, pageDescription, pageHead, pageBody,) = _coconut.data_field_getters(4)  #604 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #604 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pageTitle', 'pageDescription', 'pageHead', 'pageBody'))  #604 (line in Coconut source)

class WidgetData(_coconut.NamedTuple("WidgetData", [("wdRef", 'IORef[GWData]'), ("wdHandler", 'HandlerData')])):  #621 (line in Coconut source)
    """
    data WidgetData site = WidgetData
        { wdRef :: IORef (GWData (Route site))
        , wdHandler :: HandlerData site site
        }
    """  #627 (line in Coconut source)


    __slots__ = ()  #621 (line in Coconut source)
    _coconut_is_data = True  #621 (line in Coconut source)
    __match_args__ = ('wdRef', 'wdHandler')  #621 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #621 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #621 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #621 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #621 (line in Coconut source)
    def __eq__(self, other):  #621 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #621 (line in Coconut source)
    def __hash__(self):  #621 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #621 (line in Coconut source)
    if not TYPE_CHECKING:  #621 (line in Coconut source)
        wdRef: IORef[GWData]  #621 (line in Coconut source)
        wdHandler: HandlerData  #621 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #621 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #621 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #621 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #621 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #621 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (wdRef, wdHandler,) = _coconut.data_field_getters(2)  #621 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #621 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('wdRef', 'wdHandler'))  #621 (line in Coconut source)

_coconut_typevar_Site_3 = _coconut.typing.TypeVar("_coconut_typevar_Site_3", infer_variance=True)  #630 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #630 (line in Coconut source)
if TYPE_CHECKING:  #630 (line in Coconut source)
    class _coconut_data_fields_WidgetFor(_coconut.typing.Tuple['ReaderT[WidgetData, IO, _coconut_typevar_A_6]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Site_3, _coconut_typevar_A_6]):  #630 (line in Coconut source)
        __match_args__ = ('unWidgetFor',)  #630 (line in Coconut source)
        def __new__(cls,  #630 (line in Coconut source)
            unWidgetFor: 'ReaderT[WidgetData, IO, _coconut_typevar_A_6]') -> 'WidgetFor[_coconut.typing.Any, _coconut_typevar_A_6]':  #631 (line in Coconut source)
            raise _coconut.NotImplementedError()  #630 (line in Coconut source)
        @_coconut.property  #630 (line in Coconut source)
        def unWidgetFor(self) -> 'ReaderT[WidgetData, IO, _coconut_typevar_A_6]':  #630 (line in Coconut source)
            raise _coconut.NotImplementedError()  #630 (line in Coconut source)
else:  #630 (line in Coconut source)
    class _coconut_data_fields_WidgetFor(_coconut.NamedTuple("WidgetFor", [("unWidgetFor", 'ReaderT[WidgetData, IO, _coconut_typevar_A_6]')]), _coconut.typing.Generic[_coconut_typevar_Site_3, _coconut_typevar_A_6]):  #630 (line in Coconut source)
        __slots__ = ()  #630 (line in Coconut source)
class WidgetFor(_coconut_data_fields_WidgetFor[_coconut_typevar_Site_3, _coconut_typevar_A_6],  #630 (line in Coconut source)
    MonadNewtype[_coconut_typevar_A_6], _coconut.typing.Generic[_coconut_typevar_Site_3, _coconut_typevar_A_6]):  #632 (line in Coconut source)
    """
    newtype WidgetFor site a = WidgetFor { unWidgetFor :: WidgetData site -> IO a }
    -- a part of a page, along with the styles, scripts, and so on that it
    --  needs elsewhere in it: a Monoid, and whatever HandlerFor is
    """  #637 (line in Coconut source)

    __slots__ = ()  #630 (line in Coconut source)
    _coconut_is_data = True  #630 (line in Coconut source)
    __match_args__ = ('unWidgetFor',)  #630 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #630 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #630 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #630 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #630 (line in Coconut source)
    def __eq__(self, other):  #630 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #630 (line in Coconut source)
    def __hash__(self):  #630 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #630 (line in Coconut source)
    if not TYPE_CHECKING:  #630 (line in Coconut source)
        unWidgetFor: ReaderT[WidgetData, IO, _coconut_typevar_A_6]  #630 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #630 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #630 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #630 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #630 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #630 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #630 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unWidgetFor,) = _coconut.data_field_getters(1)  #630 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #630 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #630 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #630 (line in Coconut source)
        __iter_getitem__ = None  #630 (line in Coconut source)

    def __mappend__(self, other: T.Any) -> WidgetFor[T.Any, T.Any]:  #639 (line in Coconut source)
        return T.cast(T.Any, seqM(self, other))  #640 (line in Coconut source)


    @staticmethod  #642 (line in Coconut source)
    @_coconut_tco  #643 (line in Coconut source)
    def __mempty__() -> WidgetFor[T.Any, Unit]:  #643 (line in Coconut source)
        return _coconut_tail_call_of(WidgetFor.__pure__)(())  #643 (line in Coconut source)


    @staticmethod  #645 (line in Coconut source)
    @_coconut_tco  #646 (line in Coconut source)
    def __liftWidget__(m: T.Any) -> WidgetFor[T.Any, T.Any]:  #646 (line in Coconut source)
        return _coconut_tail_call_of(WidgetFor.resolve)(m)  #646 (line in Coconut source)


    @staticmethod  #648 (line in Coconut source)
    @_coconut_tco  #649 (line in Coconut source)
    def __liftHandler__(m: T.Any) -> WidgetFor[T.Any, T.Any]:  #649 (line in Coconut source)
        return _coconut_tail_call_of(widgetFor)(lambda wd: runHandlerFor(m, wd.wdHandler))  #650 (line in Coconut source)


    @staticmethod  #652 (line in Coconut source)
    @_coconut_tco  #653 (line in Coconut source)
    def __liftSubHandler__(m: T.Any) -> WidgetFor[T.Any, T.Any]:  #653 (line in Coconut source)
        return _coconut_tail_call_of(widgetFor)(lambda wd: runSubHandlerFor(m, wd.wdHandler))  #654 (line in Coconut source)


    @staticmethod  #656 (line in Coconut source)
    @_coconut_tco  #657 (line in Coconut source)
    def __liftResourceT__(m: T.Any) -> WidgetFor[T.Any, T.Any]:  #657 (line in Coconut source)
        return _coconut_tail_call_of(WidgetFor.__liftHandler__)(HandlerFor.__liftResourceT__(m))  #658 (line in Coconut source)


    @staticmethod  #660 (line in Coconut source)
    @_coconut_tco  #661 (line in Coconut source)
    def __monadLoggerLog__(  #661 (line in Coconut source)
        loc: SrcLoc,  #662 (line in Coconut source)
        source: LogSource,  #663 (line in Coconut source)
        level: LogLevel,  #664 (line in Coconut source)
        msg: str  #665 (line in Coconut source)
        ) -> WidgetFor[T.Any, Unit]:  #666 (line in Coconut source)
        return _coconut_tail_call_of(WidgetFor.__liftHandler__)(  #667 (line in Coconut source)
            HandlerFor.__monadLoggerLog__(loc, source, level, msg))  #668 (line in Coconut source)


    @staticmethod  #671 (line in Coconut source)
    @_coconut_tco  #672 (line in Coconut source)
    def __askLoggerIO__() -> WidgetFor[T.Any, LogFunc]:  #672 (line in Coconut source)
        return _coconut_tail_call_of(WidgetFor.__liftHandler__)(HandlerFor.__askLoggerIO__())  #673 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unWidgetFor',))  #673 (line in Coconut source)

_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #676 (line in Coconut source)

def widgetFor(func: _coconut.typing.Callable[[WidgetData], IO[_coconut_typevar_A_7]]) -> WidgetFor[T.Any, _coconut_typevar_A_7]:  #676 (line in Coconut source)
    """
    WidgetFor :: (WidgetData site -> IO a) -> WidgetFor site a
    """  #679 (line in Coconut source)
    return T.cast(T.Any, WidgetFor)(ReaderT(func))  #680 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(widgetFor)  #676 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #683 (line in Coconut source)

@_coconut_tco  #686 (line in Coconut source)
def runWidgetFor(m: WidgetFor[T.Any, _coconut_typevar_A_8], wd: WidgetData) -> IO[_coconut_typevar_A_8]:  #683 (line in Coconut source)
    """
    unWidgetFor :: WidgetFor site a -> WidgetData site -> IO a
    """  #686 (line in Coconut source)
    return _coconut_tail_call_of(runReaderT)(WidgetFor.resolve(m).unWidgetFor, wd)  #687 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWidgetFor)  #683 (line in Coconut source)


@_coconut_tco  #690 (line in Coconut source)
def tellWidget(add: _coconut.typing.Callable[[GWData], GWData]) -> WidgetFor[T.Any, Unit]:  #690 (line in Coconut source)
    """
    tellWidget :: GWData (Route site) -> WidgetFor site ()
    -- (with a function that adds something to what's there)
    """  #694 (line in Coconut source)
    return _coconut_tail_call_of(widgetFor)(lambda wd: modifyIORef(wd.wdRef, add))  #695 (line in Coconut source)


# The classes of the monads that can do what these do:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tellWidget)  #690 (line in Coconut source)


if TYPE_CHECKING:  #701 (line in Coconut source)
    @_coconut_tco  #701 (line in Coconut source)
    def _lifted_at(name: str, m: T.Any, example: T.Any) -> T.Any:  #701 (line in Coconut source)

        _coconut_case_m_0 = m  #703 (line in Coconut source)
        _coconut_case_example_0 = example  #703 (line in Coconut source)
        if (defines)(_coconut_case_example_0, name):  #703 (line in Coconut source)
            return method(_coconut_case_example_0, name)(_coconut_case_m_0)  #703 (line in Coconut source)
        _coconut_case_m_1 = m  #704 (line in Coconut source)
        _coconut_case_example_1 = example  #704 (line in Coconut source)
        if (defines)(_coconut_case_example_1, "__lift__"):  #704 (line in Coconut source)
            return method(_coconut_case_example_1, "__lift__")(_lifted(name, _coconut_case_m_1))  #705 (line in Coconut source)
        _coconut_case_example_2 = _coconut_sentinel  #706 (line in Coconut source)
        return noInstance(  #706 (line in Coconut source)
            "MonadWidget" if name == "__liftWidget__" else "MonadHandler", _coconut_case_example_2)  #707 (line in Coconut source)


else:  #701 (line in Coconut source)
    @_coconut_tco  #701 (line in Coconut source)
    @_coconut_match_params('0 name, m, example', {"name": 'str', "m": 'T.Any', "example": 'T.Any', "return": 'T.Any'})  #701 (line in Coconut source)
    def _lifted_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #701 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #701 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #701 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #701 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #701 (line in Coconut source)
        if not _coconut_match_check_0:  #703 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #703 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("example" in _coconut_match_kwargs)):  #703 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #703 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #703 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("example")  #703 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_0  #703 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_1  #703 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_2  #703 (line in Coconut source)
                if not _coconut_match_kwargs:  #703 (line in Coconut source)
                    _coconut_match_check_0 = True  #703 (line in Coconut source)
            if _coconut_match_check_0:  #703 (line in Coconut source)
                name = _coconut_match_set_name_name  #703 (line in Coconut source)
                m = _coconut_match_set_name_m  #703 (line in Coconut source)
                example = _coconut_match_set_name_example  #703 (line in Coconut source)
                if (defines)(example, name):  #703 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, name))(m)  #703 (line in Coconut source)
                else:  #703 (line in Coconut source)
                    _coconut_match_check_0 = False  #703 (line in Coconut source)

        if not _coconut_match_check_0:  #704 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #704 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("example" in _coconut_match_kwargs)):  #704 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #704 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #704 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("example")  #704 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_3  #704 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_4  #704 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_5  #704 (line in Coconut source)
                if not _coconut_match_kwargs:  #704 (line in Coconut source)
                    _coconut_match_check_0 = True  #704 (line in Coconut source)
            if _coconut_match_check_0:  #704 (line in Coconut source)
                name = _coconut_match_set_name_name  #704 (line in Coconut source)
                m = _coconut_match_set_name_m  #704 (line in Coconut source)
                example = _coconut_match_set_name_example  #704 (line in Coconut source)
                if (defines)(example, "__lift__"):  #704 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__lift__"))(_lifted(name, m))  #705 (line in Coconut source)
                else:  #704 (line in Coconut source)
                    _coconut_match_check_0 = False  #704 (line in Coconut source)

        if not _coconut_match_check_0:  #706 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #706 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("name" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("example" in _coconut_match_kwargs)):  #706 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #706 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("example")  #706 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_6  #706 (line in Coconut source)
                if not _coconut_match_kwargs:  #706 (line in Coconut source)
                    _coconut_match_check_0 = True  #706 (line in Coconut source)
            if _coconut_match_check_0:  #706 (line in Coconut source)
                name = _coconut_match_set_name_name  #706 (line in Coconut source)
                example = _coconut_match_set_name_example  #706 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)(  #706 (line in Coconut source)
                    "MonadWidget" if name == "__liftWidget__" else "MonadHandler", example)  #707 (line in Coconut source)



        if _coconut_match_check_0 is False:  #701 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lifted_at', _coconut_match_args, _coconut_match_kwargs)  #701 (line in Coconut source)




@_coconut_tco  #711 (line in Coconut source)
def _lifted(name: str, m: T.Any) -> T.Any:  #711 (line in Coconut source)
    return _coconut_tail_call_of(ByType)(name.strip("_"), _coconut_partial(_lifted_at, name, m))  #712 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lifted)  #711 (line in Coconut source)


@_coconut_tco  #715 (line in Coconut source)
def liftHandler(m: HandlerFor[T.Any, T.Any]) -> T.Any:  #715 (line in Coconut source)
    """
    liftHandler :: MonadHandler m => HandlerFor (HandlerSite m) a -> m a
    -- in a handler, a widget, a subsite's handler, or any transformer over one
    """  #719 (line in Coconut source)
    return _coconut_tail_call_of(_lifted)("__liftHandler__", m)  #720 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftHandler)  #715 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #723 (line in Coconut source)

@_coconut_tco  #728 (line in Coconut source)
def liftSubHandler(  #723 (line in Coconut source)
    m: SubHandlerFor[T.Any, T.Any, _coconut_typevar_A_9]  #724 (line in Coconut source)
    ) -> SubHandlerFor[T.Any, T.Any, _coconut_typevar_A_9]:  #725 (line in Coconut source)
    """
    liftSubHandler :: MonadHandler m => SubHandlerFor (SubHandlerSite m) (HandlerSite m) a -> m a
    """  #728 (line in Coconut source)
    return _coconut_tail_call_of(_lifted)("__liftSubHandler__", m)  #729 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftSubHandler)  #723 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #732 (line in Coconut source)

@_coconut_tco  #735 (line in Coconut source)
def liftWidget(m: WidgetFor[T.Any, _coconut_typevar_A_10]) -> WidgetFor[T.Any, _coconut_typevar_A_10]:  #732 (line in Coconut source)
    """
    liftWidget :: MonadWidget m => WidgetFor (HandlerSite m) a -> m a
    """  #735 (line in Coconut source)
    return _coconut_tail_call_of(_lifted)("__liftWidget__", m)  #736 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftWidget)  #732 (line in Coconut source)


liftHandlerT = liftHandler  #739 (line in Coconut source)
liftWidgetT = liftWidget  #740 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.ParamSpec("_coconut_typevar_P_0")  #743 (line in Coconut source)
_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #743 (line in Coconut source)

def inHandler(  #743 (line in Coconut source)
    func: _coconut.typing.Callable[_coconut_typevar_P_0, HandlerFor[T.Any, _coconut_typevar_A_11]]) -> _coconut.typing.Callable[_coconut_typevar_P_0, HandlerFor[T.Any, _coconut_typevar_A_11]]:  #744 (line in Coconut source)
    """Makes a function of handlers work wherever liftHandler does."""  #746 (line in Coconut source)

    @wraps(func)  #748 (line in Coconut source)
    @_coconut_tco  #749 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"_coconut_typevar_P_0": lambda: not TYPE_CHECKING and _coconut_typevar_P_0, "HandlerFor": lambda: not TYPE_CHECKING and HandlerFor, "T": lambda: not TYPE_CHECKING and T, "_coconut_typevar_A_11": lambda: not TYPE_CHECKING and _coconut_typevar_A_11})  #749 (line in Coconut source)
    def lifted(*args: _coconut_typevar_P_0.args, **kwargs: _coconut_typevar_P_0.kwargs) -> HandlerFor[T.Any, _coconut_typevar_A_11]:  #749 (line in Coconut source)
        return _coconut_tail_call_of(liftHandler)(func(*args, **kwargs))  #750 (line in Coconut source)


    return lifted  #752 (line in Coconut source)


# Sites that are just applications:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inHandler)  #743 (line in Coconut source)


class WaiSubsite(_coconut.NamedTuple("WaiSubsite", [("runWaiSubsite", 'Application')])):  #758 (line in Coconut source)
    """
    newtype WaiSubsite = WaiSubsite { runWaiSubsite :: Application }
    -- any application, as a subsite whose routes are all WaiSubsiteRoutes
    """  #762 (line in Coconut source)


    __slots__ = ()  #758 (line in Coconut source)
    _coconut_is_data = True  #758 (line in Coconut source)
    __match_args__ = ('runWaiSubsite',)  #758 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #758 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #758 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #758 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #758 (line in Coconut source)
    def __eq__(self, other):  #758 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #758 (line in Coconut source)
    def __hash__(self):  #758 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #758 (line in Coconut source)
    if not TYPE_CHECKING:  #758 (line in Coconut source)
        runWaiSubsite: Application  #758 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #758 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #758 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #758 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #758 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #758 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runWaiSubsite,) = _coconut.data_field_getters(1)  #758 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #758 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runWaiSubsite',))  #758 (line in Coconut source)

class WaiSubsiteWithAuth(_coconut.NamedTuple("WaiSubsiteWithAuth", [("runWaiSubsiteWithAuth", 'Application')])):  #765 (line in Coconut source)
    """
    newtype WaiSubsiteWithAuth = WaiSubsiteWithAuth { runWaiSubsiteWithAuth :: Application }
    -- one that the site's own middleware runs for, which sees to who's allowed
    """  #769 (line in Coconut source)


    __slots__ = ()  #765 (line in Coconut source)
    _coconut_is_data = True  #765 (line in Coconut source)
    __match_args__ = ('runWaiSubsiteWithAuth',)  #765 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #765 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #765 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #765 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #765 (line in Coconut source)
    def __eq__(self, other):  #765 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #765 (line in Coconut source)
    def __hash__(self):  #765 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #765 (line in Coconut source)
    if not TYPE_CHECKING:  #765 (line in Coconut source)
        runWaiSubsiteWithAuth: Application  #765 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #765 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #765 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #765 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #765 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #765 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runWaiSubsiteWithAuth,) = _coconut.data_field_getters(1)  #765 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #765 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runWaiSubsiteWithAuth',))  #765 (line in Coconut source)

class WaiSubsiteRoute(_coconut.NamedTuple("WaiSubsiteRoute", [("pieces", '_coconut.typing.Sequence[str]'), ("query", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]')])):  #772 (line in Coconut source)
    """
    data Route WaiSubsite = WaiSubsiteRoute [Text] [(Text, Text)]
    """  #775 (line in Coconut source)
    __slots__ = ()  #772 (line in Coconut source)
    _coconut_is_data = True  #772 (line in Coconut source)
    __match_args__ = ('pieces', 'query')  #772 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #772 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #772 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #772 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #772 (line in Coconut source)
    def __eq__(self, other):  #772 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #772 (line in Coconut source)
    def __hash__(self):  #772 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #772 (line in Coconut source)
    if not TYPE_CHECKING:  #772 (line in Coconut source)
        pieces: _coconut.typing.Sequence[str]  #772 (line in Coconut source)
        query: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]  #772 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #772 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #772 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #772 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #772 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #772 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pieces, query,) = _coconut.data_field_getters(2)  #772 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #772 (line in Coconut source)
    def __new__(cls, pieces: _coconut.typing.Sequence[str], query: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]=()):  #772 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (pieces, query))  #772 (line in Coconut source)
    if not TYPE_CHECKING:  #772 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #772 (line in Coconut source)
        _field_defaults = {"query": __new__.__defaults__[0]}  #772 (line in Coconut source)

    def __renderRoute__(self) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[str], _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]]):  #776 (line in Coconut source)
        return (self.pieces, self.query)  #776 (line in Coconut source)


    def __routeAttrs__(self) -> T.AbstractSet[str]:  #778 (line in Coconut source)
        return frozenset()  #778 (line in Coconut source)


    @staticmethod  #780 (line in Coconut source)
    @_coconut_tco  #781 (line in Coconut source)
    def __parseRoute__(path: (_coconut.typing.Tuple[_coconut.typing.Sequence[str], _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]])) -> Maybe[WaiSubsiteRoute]:  #781 (line in Coconut source)
        return _coconut_tail_call_of(Just)(WaiSubsiteRoute(*path))  #782 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pieces', 'query'))  #782 (line in Coconut source)

WaiSubsiteWithAuthRoute = WaiSubsiteRoute  #785 (line in Coconut source)


__all__ = [  #788 (line in Coconut source)
    "add_css",  #789 (line in Coconut source)
    "AddCookie",  #790 (line in Coconut source)
    "Approot",  #791 (line in Coconut source)
    "ApprootMaster",  #792 (line in Coconut source)
    "ApprootRelative",  #793 (line in Coconut source)
    "ApprootRequest",  #794 (line in Coconut source)
    "ApprootStatic",  #795 (line in Coconut source)
    "AuthenticationRequired",  #796 (line in Coconut source)
    "Authorized",  #797 (line in Coconut source)
    "AuthResult",  #798 (line in Coconut source)
    "BadMethod",  #799 (line in Coconut source)
    "BottomOfBody",  #800 (line in Coconut source)
    "BottomOfHeadAsync",  #801 (line in Coconut source)
    "BottomOfHeadAsync_",  #802 (line in Coconut source)
    "BottomOfHeadBlocking",  #803 (line in Coconut source)
    "ClientSessionDateCache",  #804 (line in Coconut source)
    "Content",  #805 (line in Coconut source)
    "ContentBuilder",  #806 (line in Coconut source)
    "ContentDontEvaluate",  #807 (line in Coconut source)
    "ContentFile",  #808 (line in Coconut source)
    "ContentSource",  #809 (line in Coconut source)
    "ContentType",  #810 (line in Coconut source)
    "CssBuilder",  #811 (line in Coconut source)
    "DeleteCookie",  #812 (line in Coconut source)
    "deferred",  #813 (line in Coconut source)
    "ErrorResponse",  #814 (line in Coconut source)
    "FileInfo",  #815 (line in Coconut source)
    "FileUpload",  #816 (line in Coconut source)
    "FileUploadDisk",  #817 (line in Coconut source)
    "FileUploadMemory",  #818 (line in Coconut source)
    "FileUploadSource",  #819 (line in Coconut source)
    "GHState",  #820 (line in Coconut source)
    "GWData",  #821 (line in Coconut source)
    "HandlerContents",  #822 (line in Coconut source)
    "HandlerData",  #823 (line in Coconut source)
    "HandlerException",  #824 (line in Coconut source)
    "HandlerFor",  #825 (line in Coconut source)
    "handlerFor",  #826 (line in Coconut source)
    "HCContent",  #827 (line in Coconut source)
    "HCCreated",  #828 (line in Coconut source)
    "HCError",  #829 (line in Coconut source)
    "HCRedirect",  #830 (line in Coconut source)
    "HCSendFile",  #831 (line in Coconut source)
    "HCWai",  #832 (line in Coconut source)
    "HCWaiApp",  #833 (line in Coconut source)
    "Header",  #834 (line in Coconut source)
    "Header_",  #835 (line in Coconut source)
    "inHandler",  #836 (line in Coconut source)
    "InternalError",  #837 (line in Coconut source)
    "InvalidArgs",  #838 (line in Coconut source)
    "liftHandler",  #839 (line in Coconut source)
    "liftHandlerT",  #840 (line in Coconut source)
    "liftSubHandler",  #841 (line in Coconut source)
    "liftWidget",  #842 (line in Coconut source)
    "liftWidgetT",  #843 (line in Coconut source)
    "Local",  #844 (line in Coconut source)
    "Location",  #845 (line in Coconut source)
    "Logger",  #846 (line in Coconut source)
    "loggerPutStr",  #847 (line in Coconut source)
    "NotAuthenticated",  #848 (line in Coconut source)
    "NotFound",  #849 (line in Coconut source)
    "PageContent",  #850 (line in Coconut source)
    "PermissionDenied",  #851 (line in Coconut source)
    "Remote",  #852 (line in Coconut source)
    "RequestBodyContents",  #853 (line in Coconut source)
    "RunHandlerEnv",  #854 (line in Coconut source)
    "runHandlerFor",  #855 (line in Coconut source)
    "runSubHandlerFor",  #856 (line in Coconut source)
    "runWidgetFor",  #857 (line in Coconut source)
    "SaveSession",  #858 (line in Coconut source)
    "Script",  #859 (line in Coconut source)
    "ScriptLoadPosition",  #860 (line in Coconut source)
    "SessionBackend",  #861 (line in Coconut source)
    "SessionMap",  #862 (line in Coconut source)
    "Stylesheet",  #863 (line in Coconut source)
    "SubHandlerFor",  #864 (line in Coconut source)
    "subHandlerFor",  #865 (line in Coconut source)
    "tellWidget",  #866 (line in Coconut source)
    "throwContents",  #867 (line in Coconut source)
    "TypedContent",  #868 (line in Coconut source)
    "Unauthorized",  #869 (line in Coconut source)
    "WaiSubsite",  #870 (line in Coconut source)
    "WaiSubsiteRoute",  #871 (line in Coconut source)
    "WaiSubsiteWithAuth",  #872 (line in Coconut source)
    "WaiSubsiteWithAuthRoute",  #873 (line in Coconut source)
    "WidgetData",  #874 (line in Coconut source)
    "WidgetFor",  #875 (line in Coconut source)
    "widgetFor",  #876 (line in Coconut source)
    "YesodApp",  #877 (line in Coconut source)
    "YesodRequest",  #878 (line in Coconut source)
    "YesodResponse",  #879 (line in Coconut source)
    "YesodRunnerEnv",  #880 (line in Coconut source)
    "YesodSubRunnerEnv",  #881 (line in Coconut source)
    "YRPlain",  #882 (line in Coconut source)
    "YRWai",  #883 (line in Coconut source)
    "YRWaiApp"]  #884 (line in Coconut source)
