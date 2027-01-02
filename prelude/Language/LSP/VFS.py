#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb8dacfaf

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Language/LSP/VFS.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.LSP.VFS: the documents that a client has opened, as they are in its
editor, which may not be what's in their files.

Each change is a function from a VFS to what there is to log about it, and
the VFS after it. Positions count UTF-16's units, as the protocol does;
CodePointPositions count characters.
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



import hashlib  #10 (line in Coconut source)
import os  #11 (line in Coconut source)
if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)
from pathlib import PurePath  #13 (line in Coconut source)

from prelude.base.deriving import Ord  #15 (line in Coconut source)
from prelude.base.deriving import deriving  #15 (line in Coconut source)
from prelude.base.io import IO  #16 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import maybe  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #18 (line in Coconut source)
from prelude.Data.Maybe import fromMaybeNone  #18 (line in Coconut source)
from prelude.Language.LSP.LogAction import Severity  #19 (line in Coconut source)
from prelude.Language.LSP.LogAction import WithSeverity  #19 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Edit import DocumentChange  #20 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Enumerations import LanguageKind  #21 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Location import lineOffset  #22 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Location import positionOffset  #22 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Location import utf16Column  #22 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Location import utf16Length  #22 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Structures import ApplyWorkspaceEditParams  #28 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Structures import CreateFile  #28 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Structures import DeleteFile  #28 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Structures import DidChangeTextDocumentParams  #28 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Structures import DidCloseTextDocumentParams  #28 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Structures import DidOpenTextDocumentParams  #28 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Structures import OptionalVersionedTextDocumentIdentifier  #28 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Structures import Position  #28 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Structures import Range  #28 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Structures import RenameFile  #28 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Structures import TextDocumentContentChangeEvent  #28 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Structures import TextDocumentContentChangePartial  #28 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Structures import TextDocumentEdit  #28 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Structures import VersionedTextDocumentIdentifier  #28 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Structures import WorkspaceEdit  #28 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Uri import NormalizedUri  #45 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Uri import fromNormalizedUri  #45 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Uri import toNormalizedUri  #45 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Uri import uriToFilePath  #45 (line in Coconut source)


class VirtualFile(_coconut.NamedTuple("VirtualFile", [("lsp_version", 'int'), ("file_version", 'int'), ("file_text", 'str'), ("language_id", 'Maybe[_coconut.Union[LanguageKind, str]]')])):  #53 (line in Coconut source)
    """
    data VirtualFile = VirtualFile
      { _lsp_version :: Int32, _file_version :: Int, _file_text :: Rope, _language_id :: Maybe LanguageKind }
    -- an open document: the version that the client gave it, how often it was
    --  changed since, its text, and its language
    """  #64 (line in Coconut source)


    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('lsp_version', 'file_version', 'file_text', 'language_id')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        lsp_version: int  #53 (line in Coconut source)
        file_version: int  #53 (line in Coconut source)
        file_text: str  #53 (line in Coconut source)
        language_id: Maybe[_coconut.Union[LanguageKind, str]]  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lsp_version, file_version, file_text, language_id,) = _coconut.data_field_getters(4)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    def __new__(cls,  #53 (line in Coconut source)
        lsp_version: int,  #54 (line in Coconut source)
        file_version: int,  #55 (line in Coconut source)
        file_text: str,  #56 (line in Coconut source)
        language_id: Maybe[_coconut.Union[LanguageKind, str]]=nothing):  #57 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (lsp_version, file_version, file_text, language_id))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #53 (line in Coconut source)
        _field_defaults = {"language_id": __new__.__defaults__[0]}  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lsp_version', 'file_version', 'file_text', 'language_id'))  #53 (line in Coconut source)

class ClosedVirtualFile(_coconut.NamedTuple("ClosedVirtualFile", [("language_id", 'Maybe[_coconut.Union[LanguageKind, str]]')])):  #67 (line in Coconut source)
    """
    data ClosedVirtualFile = ClosedVirtualFile { _language_id :: Maybe LanguageKind }
    """  #70 (line in Coconut source)


    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('language_id',)  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        language_id: Maybe[_coconut.Union[LanguageKind, str]]  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (language_id,) = _coconut.data_field_getters(1)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    def __new__(cls, language_id: Maybe[_coconut.Union[LanguageKind, str]]=nothing):  #67 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (language_id,))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #67 (line in Coconut source)
        _field_defaults = {"language_id": __new__.__defaults__[0]}  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('language_id',))  #67 (line in Coconut source)

if TYPE_CHECKING:  #73 (line in Coconut source)
    VirtualFileEntry = _coconut.TypeAliasType("VirtualFileEntry", '_coconut.typing.Union[VirtualFile, ClosedVirtualFile]')  # type: _coconut.typing.TypeAlias  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    VirtualFileEntry = _coconut_type_alias('VirtualFileEntry', '_coconut.typing.Union[VirtualFile, ClosedVirtualFile]', _coconut.globals())  #73 (line in Coconut source)



class VFS(_coconut.NamedTuple("VFS", [("vfsMap", 'T.Mapping[NormalizedUri, VirtualFileEntry]')])):  #76 (line in Coconut source)
    """
    data VFS = VFS { _vfsMap :: Map NormalizedUri VirtualFileEntry }
    """  #79 (line in Coconut source)


    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('vfsMap',)  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        vfsMap: T.Mapping[NormalizedUri, VirtualFileEntry]  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vfsMap,) = _coconut.data_field_getters(1)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)
    def __new__(cls, vfsMap: T.Mapping[NormalizedUri, VirtualFileEntry]=_coconut_frozendict()):  #76 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (vfsMap,))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #76 (line in Coconut source)
        _field_defaults = {"vfsMap": __new__.__defaults__[0]}  #76 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('vfsMap',))  #76 (line in Coconut source)

emptyVFS = VFS()  #82 (line in Coconut source)


class _coconut_union_VfsLog(_coconut.union_base):  #85 (line in Coconut source)
    """
    data VfsLog = ...
    -- what can be worth knowing about a change of the VFS
    """  #89 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    if TYPE_CHECKING:  #85 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SplitInsideCodePoint], _coconut.typing.Type[ApplyChangeToClosedFile], _coconut.typing.Type[URINotFound], _coconut.typing.Type[Opening], _coconut.typing.Type[Closing], _coconut.typing.Type[PersistingFile], _coconut.typing.Type[CantRecursiveDelete], _coconut.typing.Type[DeleteNonExistent]], ...]]'  #85 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_VfsLog]]'  #85 (line in Coconut source)
    else:  #85 (line in Coconut source)
        _coconut_union_variants = ('SplitInsideCodePoint', 'ApplyChangeToClosedFile', 'URINotFound', 'Opening', 'Closing', 'PersistingFile', 'CantRecursiveDelete', 'DeleteNonExistent')  #85 (line in Coconut source)

    if TYPE_CHECKING:  #100 (line in Coconut source)
        def __pretty__(self: VfsLog) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #100 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #100 (line in Coconut source)
                if _coconut.isinstance(self, SplitInsideCodePoint) or _coconut.isinstance(self, ApplyChangeToClosedFile) or _coconut.isinstance(self, URINotFound) or _coconut.isinstance(self, Opening) or _coconut.isinstance(self, Closing) or _coconut.isinstance(self, PersistingFile) or _coconut.isinstance(self, CantRecursiveDelete) or _coconut.isinstance(self, DeleteNonExistent):  #100 (line in Coconut source)
                    pass  #100 (line in Coconut source)
                else:  #100 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #100 (line in Coconut source)
            if _coconut.isinstance(self, SplitInsideCodePoint):  #102 (line in Coconut source)
                p = self.position  #102 (line in Coconut source)
                text = self.text  #102 (line in Coconut source)
                return f"VFS: asked to make change inside code point. Position {p} in {text!r}"  #103 (line in Coconut source)
            if _coconut.isinstance(self, ApplyChangeToClosedFile):  #104 (line in Coconut source)
                _coconut_case_uri_0 = self.uri  #104 (line in Coconut source)
                return f"VFS: trying to apply a change to a closed file {_name(_coconut_case_uri_0)}"  #105 (line in Coconut source)
            if _coconut.isinstance(self, URINotFound):  #106 (line in Coconut source)
                _coconut_case_uri_1 = self.uri  #106 (line in Coconut source)
                return f"VFS: don't know about URI {_name(_coconut_case_uri_1)}"  #106 (line in Coconut source)
            if _coconut.isinstance(self, Opening):  #107 (line in Coconut source)
                _coconut_case_uri_2 = self.uri  #107 (line in Coconut source)
                return f"VFS: opening {_name(_coconut_case_uri_2)}"  #107 (line in Coconut source)
            if _coconut.isinstance(self, Closing):  #108 (line in Coconut source)
                _coconut_case_uri_3 = self.uri  #108 (line in Coconut source)
                return f"VFS: closing {_name(_coconut_case_uri_3)}"  #108 (line in Coconut source)
            if _coconut.isinstance(self, PersistingFile):  #109 (line in Coconut source)
                _coconut_case_uri_4 = self.uri  #109 (line in Coconut source)
                path = self.path  #109 (line in Coconut source)
                return f"VFS: Writing virtual file for {_name(_coconut_case_uri_4)} to {path}"  #110 (line in Coconut source)
            if _coconut.isinstance(self, CantRecursiveDelete):  #111 (line in Coconut source)
                _coconut_case_uri_5 = self.uri  #111 (line in Coconut source)
                return f"VFS: can't recursively delete {_name(_coconut_case_uri_5)} because we don't track directory status"  #112 (line in Coconut source)
            if _coconut.isinstance(self, DeleteNonExistent):  #113 (line in Coconut source)
                _coconut_case_uri_6 = self.uri  #113 (line in Coconut source)
                return f"VFS: asked to delete non-existent file {_name(_coconut_case_uri_6)}"  #114 (line in Coconut source)


            raise _coconut.NotImplementedError  #100 (line in Coconut source)
    else:  #100 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'str'}, classdict=_coconut.locals())  #100 (line in Coconut source)
        def __pretty__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #100 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #100 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #100 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #100 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #100 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #100 (line in Coconut source)
            if not _coconut_match_check_0:  #102 (line in Coconut source)
                if _coconut_match_args_len == 1:  #102 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #102 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, SplitInsideCodePoint):  #102 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is SplitInsideCodePoint and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, SplitInsideCodePoint, 'SplitInsideCodePoint', 2)  #102 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #102 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_1[0]  #102 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_1[1]  #102 (line in Coconut source)
                            if not _coconut_match_kwargs:  #102 (line in Coconut source)
                                _coconut_match_check_0 = True  #102 (line in Coconut source)
                if _coconut_match_check_0:  #102 (line in Coconut source)
                    p = _coconut_match_set_name_p  #102 (line in Coconut source)
                    text = _coconut_match_set_name_text  #102 (line in Coconut source)

                    return f"VFS: asked to make change inside code point. Position {p} in {text!r}"  #103 (line in Coconut source)

            if not _coconut_match_check_0:  #104 (line in Coconut source)
                if _coconut_match_args_len == 1:  #104 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #104 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, ApplyChangeToClosedFile):  #104 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is ApplyChangeToClosedFile and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, ApplyChangeToClosedFile, 'ApplyChangeToClosedFile', 1)  #104 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #104 (line in Coconut source)
                            _coconut_match_set_name_uri = _coconut_match_temp_3[0]  #104 (line in Coconut source)
                            if not _coconut_match_kwargs:  #104 (line in Coconut source)
                                _coconut_match_check_0 = True  #104 (line in Coconut source)
                if _coconut_match_check_0:  #104 (line in Coconut source)
                    uri = _coconut_match_set_name_uri  #104 (line in Coconut source)

                    return f"VFS: trying to apply a change to a closed file {_name(uri)}"  #105 (line in Coconut source)

            if not _coconut_match_check_0:  #106 (line in Coconut source)
                if _coconut_match_args_len == 1:  #106 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #106 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, URINotFound):  #106 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is URINotFound and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, URINotFound, 'URINotFound', 1)  #106 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #106 (line in Coconut source)
                            _coconut_match_set_name_uri = _coconut_match_temp_5[0]  #106 (line in Coconut source)
                            if not _coconut_match_kwargs:  #106 (line in Coconut source)
                                _coconut_match_check_0 = True  #106 (line in Coconut source)
                if _coconut_match_check_0:  #106 (line in Coconut source)
                    uri = _coconut_match_set_name_uri  #106 (line in Coconut source)

                    return f"VFS: don't know about URI {_name(uri)}"  #106 (line in Coconut source)

            if not _coconut_match_check_0:  #107 (line in Coconut source)
                if _coconut_match_args_len == 1:  #107 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #107 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Opening):  #107 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Opening and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, Opening, 'Opening', 1)  #107 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #107 (line in Coconut source)
                            _coconut_match_set_name_uri = _coconut_match_temp_7[0]  #107 (line in Coconut source)
                            if not _coconut_match_kwargs:  #107 (line in Coconut source)
                                _coconut_match_check_0 = True  #107 (line in Coconut source)
                if _coconut_match_check_0:  #107 (line in Coconut source)
                    uri = _coconut_match_set_name_uri  #107 (line in Coconut source)

                    return f"VFS: opening {_name(uri)}"  #107 (line in Coconut source)

            if not _coconut_match_check_0:  #108 (line in Coconut source)
                if _coconut_match_args_len == 1:  #108 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #108 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Closing):  #108 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Closing and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, Closing, 'Closing', 1)  #108 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #108 (line in Coconut source)
                            _coconut_match_set_name_uri = _coconut_match_temp_9[0]  #108 (line in Coconut source)
                            if not _coconut_match_kwargs:  #108 (line in Coconut source)
                                _coconut_match_check_0 = True  #108 (line in Coconut source)
                if _coconut_match_check_0:  #108 (line in Coconut source)
                    uri = _coconut_match_set_name_uri  #108 (line in Coconut source)

                    return f"VFS: closing {_name(uri)}"  #108 (line in Coconut source)

            if not _coconut_match_check_0:  #109 (line in Coconut source)
                if _coconut_match_args_len == 1:  #109 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #109 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, PersistingFile):  #109 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is PersistingFile and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, PersistingFile, 'PersistingFile', 2)  #109 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #109 (line in Coconut source)
                            _coconut_match_set_name_uri = _coconut_match_temp_11[0]  #109 (line in Coconut source)
                            _coconut_match_set_name_path = _coconut_match_temp_11[1]  #109 (line in Coconut source)
                            if not _coconut_match_kwargs:  #109 (line in Coconut source)
                                _coconut_match_check_0 = True  #109 (line in Coconut source)
                if _coconut_match_check_0:  #109 (line in Coconut source)
                    uri = _coconut_match_set_name_uri  #109 (line in Coconut source)
                    path = _coconut_match_set_name_path  #109 (line in Coconut source)

                    return f"VFS: Writing virtual file for {_name(uri)} to {path}"  #110 (line in Coconut source)

            if not _coconut_match_check_0:  #111 (line in Coconut source)
                if _coconut_match_args_len == 1:  #111 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #111 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, CantRecursiveDelete):  #111 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is CantRecursiveDelete and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, CantRecursiveDelete, 'CantRecursiveDelete', 1)  #111 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #111 (line in Coconut source)
                            _coconut_match_set_name_uri = _coconut_match_temp_13[0]  #111 (line in Coconut source)
                            if not _coconut_match_kwargs:  #111 (line in Coconut source)
                                _coconut_match_check_0 = True  #111 (line in Coconut source)
                if _coconut_match_check_0:  #111 (line in Coconut source)
                    uri = _coconut_match_set_name_uri  #111 (line in Coconut source)

                    return f"VFS: can't recursively delete {_name(uri)} because we don't track directory status"  #112 (line in Coconut source)

            if not _coconut_match_check_0:  #113 (line in Coconut source)
                if _coconut_match_args_len == 1:  #113 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #113 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, DeleteNonExistent):  #113 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is DeleteNonExistent and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, DeleteNonExistent, 'DeleteNonExistent', 1)  #113 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #113 (line in Coconut source)
                            _coconut_match_set_name_uri = _coconut_match_temp_15[0]  #113 (line in Coconut source)
                            if not _coconut_match_kwargs:  #113 (line in Coconut source)
                                _coconut_match_check_0 = True  #113 (line in Coconut source)
                if _coconut_match_check_0:  #113 (line in Coconut source)
                    uri = _coconut_match_set_name_uri  #113 (line in Coconut source)

                    return f"VFS: asked to delete non-existent file {_name(uri)}"  #114 (line in Coconut source)



            if _coconut_match_check_0 is False:  #100 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __pretty__', _coconut_match_args, _coconut_match_kwargs)  #100 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #85 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_VfsLog = _coconut.class_named(_coconut_py_str('VfsLog'))(_coconut_union_VfsLog)  #85 (line in Coconut source)
class SplitInsideCodePoint(_coconut_union_VfsLog, _coconut.NamedTuple("SplitInsideCodePoint", [("position", 'Position'), ("text", 'str')]), _coconut.union_variant):  #90 (line in Coconut source)
    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ('position', 'text')  #90 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #90 (line in Coconut source)
    def __eq__(self, other):  #90 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        position: Position  #90 (line in Coconut source)
        text: str  #90 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #90 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #90 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #90 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #90 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #90 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (position, text,) = _coconut.data_field_getters(2)  #90 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #90 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('position', 'text'))  #90 (line in Coconut source)
class ApplyChangeToClosedFile(_coconut_union_VfsLog, _coconut.NamedTuple("ApplyChangeToClosedFile", [("uri", 'NormalizedUri')]), _coconut.union_variant):  #91 (line in Coconut source)
    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('uri',)  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        uri: NormalizedUri  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (uri,) = _coconut.data_field_getters(1)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('uri',))  #91 (line in Coconut source)
class URINotFound(_coconut_union_VfsLog, _coconut.NamedTuple("URINotFound", [("uri", 'NormalizedUri')]), _coconut.union_variant):  #92 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ('uri',)  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        uri: NormalizedUri  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (uri,) = _coconut.data_field_getters(1)  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('uri',))  #92 (line in Coconut source)
class Opening(_coconut_union_VfsLog, _coconut.NamedTuple("Opening", [("uri", 'NormalizedUri')]), _coconut.union_variant):  #93 (line in Coconut source)
    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ('uri',)  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        uri: NormalizedUri  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (uri,) = _coconut.data_field_getters(1)  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('uri',))  #93 (line in Coconut source)
class Closing(_coconut_union_VfsLog, _coconut.NamedTuple("Closing", [("uri", 'NormalizedUri')]), _coconut.union_variant):  #94 (line in Coconut source)
    __slots__ = ()  #94 (line in Coconut source)
    _coconut_is_data = True  #94 (line in Coconut source)
    __match_args__ = ('uri',)  #94 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #94 (line in Coconut source)
    def __eq__(self, other):  #94 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #94 (line in Coconut source)
    def __hash__(self):  #94 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        uri: NormalizedUri  #94 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #94 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #94 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #94 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #94 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #94 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (uri,) = _coconut.data_field_getters(1)  #94 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #94 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('uri',))  #94 (line in Coconut source)
class PersistingFile(_coconut_union_VfsLog, _coconut.NamedTuple("PersistingFile", [("uri", 'NormalizedUri'), ("path", 'str')]), _coconut.union_variant):  #95 (line in Coconut source)
    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('uri', 'path')  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        uri: NormalizedUri  #95 (line in Coconut source)
        path: str  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (uri, path,) = _coconut.data_field_getters(2)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('uri', 'path'))  #95 (line in Coconut source)
class CantRecursiveDelete(_coconut_union_VfsLog, _coconut.NamedTuple("CantRecursiveDelete", [("uri", 'NormalizedUri')]), _coconut.union_variant):  #96 (line in Coconut source)
    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('uri',)  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        uri: NormalizedUri  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (uri,) = _coconut.data_field_getters(1)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('uri',))  #96 (line in Coconut source)
class DeleteNonExistent(_coconut_union_VfsLog, _coconut.NamedTuple("DeleteNonExistent", [("uri", 'NormalizedUri')]), _coconut.union_variant):  #97 (line in Coconut source)
    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ('uri',)  #97 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        uri: NormalizedUri  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (uri,) = _coconut.data_field_getters(1)  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('uri',))  #97 (line in Coconut source)

if TYPE_CHECKING:  #85 (line in Coconut source)
    VfsLog: _coconut.typing.TypeAlias = SplitInsideCodePoint | ApplyChangeToClosedFile | URINotFound | Opening | Closing | PersistingFile | CantRecursiveDelete | DeleteNonExistent  #85 (line in Coconut source)
else:  #85 (line in Coconut source)
    _coconut_union_VfsLog.__union_variants__ = (SplitInsideCodePoint, ApplyChangeToClosedFile, URINotFound, Opening, Closing, PersistingFile, CantRecursiveDelete, DeleteNonExistent)  #85 (line in Coconut source)
    _coconut_union_VfsLog.__union__ = _coconut_union_VfsLog  #85 (line in Coconut source)
    VfsLog = _coconut_union_VfsLog  #85 (line in Coconut source)

_name = ((lambda _coconut_obj: _coconut_obj.getNormalizedUri) if TYPE_CHECKING else _coconut.operator.attrgetter("getNormalizedUri"))  #117 (line in Coconut source)

if TYPE_CHECKING:  #119 (line in Coconut source)
    Logs = _coconut.TypeAliasType("Logs", '_coconut.typing.Sequence[WithSeverity[VfsLog]]')  # type: _coconut.typing.TypeAlias  #119 (line in Coconut source)
else:  #119 (line in Coconut source)
    Logs = _coconut_type_alias('Logs', '_coconut.typing.Sequence[WithSeverity[VfsLog]]', _coconut.globals())  #119 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #120 (line in Coconut source)
if TYPE_CHECKING:  #120 (line in Coconut source)
    Changed = _coconut.TypeAliasType("Changed", '(_coconut.typing.Tuple[Logs, _coconut_typevar_A_0])', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #120 (line in Coconut source)
else:  #120 (line in Coconut source)
    Changed = _coconut_type_alias('Changed', '(_coconut.typing.Tuple[Logs, _coconut_typevar_A_0])', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #120 (line in Coconut source)



def _set(vfs: VFS, uri: NormalizedUri, entry: VirtualFileEntry) -> VFS:  #123 (line in Coconut source)
    return VFS(frozendict({**vfs.vfsMap, uri: entry}))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set)  #123 (line in Coconut source)


def _unset(vfs: VFS, uri: NormalizedUri) -> VFS:  #127 (line in Coconut source)
    return VFS(frozendict({key: entry for key, entry in vfs.vfsMap.items() if key != uri}))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unset)  #127 (line in Coconut source)


def _noting(severity: Severity, *notes: VfsLog) -> Logs:  #131 (line in Coconut source)
    return [WithSeverity(note, severity) for note in notes]  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_noting)  #131 (line in Coconut source)


_debug = _coconut_partial(_noting, Severity.Debug)  #135 (line in Coconut source)
_warning = _coconut_partial(_noting, Severity.Warning)  #136 (line in Coconut source)


def openVFS(params: DidOpenTextDocumentParams, vfs: VFS) -> Changed[VFS]:  #139 (line in Coconut source)
    """
    openVFS :: MonadState VFS m => LogAction m (WithSeverity VfsLog) -> TMessage Method_TextDocumentDidOpen -> m ()
    """  #142 (line in Coconut source)
    _coconut_where_doc_0 = params.textDocument  #147 (line in Coconut source)
    _coconut_where_uri_0 = toNormalizedUri(_coconut_where_doc_0.uri)  #148 (line in Coconut source)


    return (  #143 (line in Coconut source)
        _debug(Opening(_coconut_where_uri_0)),  #144 (line in Coconut source)
        _set(vfs, _coconut_where_uri_0, VirtualFile(_coconut_where_doc_0.version, 0, _coconut_where_doc_0.text, Just(_coconut_where_doc_0.languageId))))  #145 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(openVFS)  #139 (line in Coconut source)


def closeVFS(params: DidCloseTextDocumentParams, vfs: VFS) -> Changed[VFS]:  #151 (line in Coconut source)
    """
    closeVFS :: MonadState VFS m => LogAction m (WithSeverity VfsLog) -> TMessage Method_TextDocumentDidClose -> m ()
    """  #154 (line in Coconut source)
    _coconut_where_uri_1 = toNormalizedUri(params.textDocument.uri)  #159 (line in Coconut source)
    _coconut_where_entry_0 = vfs.vfsMap.get(_coconut_where_uri_1)  #160 (line in Coconut source)


    return (  #155 (line in Coconut source)
        _debug(Closing(_coconut_where_uri_1)),  #156 (line in Coconut source)
        vfs if _coconut_where_entry_0 is None else _set(vfs, _coconut_where_uri_1, ClosedVirtualFile(_coconut_where_entry_0.language_id)))  #157 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeVFS)  #151 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def changeFromClientVFS(  #163 (line in Coconut source)
    params: DidChangeTextDocumentParams,  #164 (line in Coconut source)
    vfs: VFS  #165 (line in Coconut source)
    ) -> Changed[VFS]:  #166 (line in Coconut source)
    """
    changeFromClientVFS :: MonadState VFS m => LogAction m (WithSeverity VfsLog) -> TMessage Method_TextDocumentDidChange -> m ()
    """  #169 (line in Coconut source)
    _coconut_where_uri_2 = toNormalizedUri(params.textDocument.uri)  #171 (line in Coconut source)
    _coconut_where_entry_1 = vfs.vfsMap.get(_coconut_where_uri_2)  #172 (line in Coconut source)


    return _coconut_tail_call_of(_change)(_coconut_where_uri_2, params.textDocument.version, params.contentChanges, vfs, _coconut_where_entry_1)  #170 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(changeFromClientVFS)  #163 (line in Coconut source)


if TYPE_CHECKING:  #175 (line in Coconut source)
    def _change(uri: NormalizedUri, version: int, changes: _coconut.typing.Sequence[TextDocumentContentChangeEvent], vfs: VFS, entry: _coconut.typing.Optional[VirtualFileEntry]) -> Changed[VFS]:  #175 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #175 (line in Coconut source)
            if entry is None or _coconut.isinstance(entry, ClosedVirtualFile) or _coconut.isinstance(entry, VirtualFile):  #175 (line in Coconut source)
                pass  #175 (line in Coconut source)
            else:  #175 (line in Coconut source)
                _coconut.match_must_be_total(entry)  #175 (line in Coconut source)
        if entry is None:  #183 (line in Coconut source)
            return (_warning(URINotFound(uri)), vfs)  #183 (line in Coconut source)
        if _coconut.isinstance(entry, ClosedVirtualFile):  #184 (line in Coconut source)
            return (_warning(ApplyChangeToClosedFile(uri)), vfs)  #185 (line in Coconut source)
        if _coconut.isinstance(entry, VirtualFile):  #186 (line in Coconut source)
            file_version = entry.file_version  #186 (line in Coconut source)
            text = entry.file_text  #186 (line in Coconut source)
            language = entry.language_id  #188 (line in Coconut source)
            _coconut_where_logs_0, _coconut_where_changed_0 = applyChanges(text, changes)  #190 (line in Coconut source)


            return (_coconut_where_logs_0, _set(vfs, uri, VirtualFile(version, file_version + 1, _coconut_where_changed_0, language)))  #188 (line in Coconut source)

        raise _coconut.NotImplementedError  #175 (line in Coconut source)
else:  #175 (line in Coconut source)
    @_coconut_match_params('5 uri, version, changes, vfs, entry', {"uri": 'NormalizedUri', "version": 'int', "changes": '_coconut.typing.Sequence[TextDocumentContentChangeEvent]', "vfs": 'VFS', "entry": '_coconut.typing.Optional[VirtualFileEntry]', "return": 'Changed[VFS]'})  #175 (line in Coconut source)
    def _change(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #175 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #175 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #175 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #175 (line in Coconut source)
        if not _coconut_match_check_1:  #183 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("uri" not in _coconut_match_kwargs) and ("vfs" not in _coconut_match_kwargs):  #183 (line in Coconut source)
                if _coconut_match_args[4] is None:  #183 (line in Coconut source)
                    _coconut_match_set_name_uri = _coconut_match_args[0]  #183 (line in Coconut source)
                    _coconut_match_set_name_vfs = _coconut_match_args[3]  #183 (line in Coconut source)
                    if not _coconut_match_kwargs:  #183 (line in Coconut source)
                        _coconut_match_check_1 = True  #183 (line in Coconut source)
            if _coconut_match_check_1:  #183 (line in Coconut source)
                uri = _coconut_match_set_name_uri  #183 (line in Coconut source)
                vfs = _coconut_match_set_name_vfs  #183 (line in Coconut source)

                return (_warning(URINotFound(uri)), vfs)  #183 (line in Coconut source)

        if not _coconut_match_check_1:  #184 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("uri" not in _coconut_match_kwargs) and ("vfs" not in _coconut_match_kwargs):  #184 (line in Coconut source)
                _coconut_match_set_name_uri = _coconut_match_args[0]  #184 (line in Coconut source)
                _coconut_match_set_name_vfs = _coconut_match_args[3]  #184 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[4]  #184 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, ClosedVirtualFile):  #184 (line in Coconut source)
                    if not _coconut_match_kwargs:  #184 (line in Coconut source)
                        _coconut_match_check_1 = True  #184 (line in Coconut source)
            if _coconut_match_check_1:  #184 (line in Coconut source)
                uri = _coconut_match_set_name_uri  #184 (line in Coconut source)
                vfs = _coconut_match_set_name_vfs  #184 (line in Coconut source)

                return (_warning(ApplyChangeToClosedFile(uri)), vfs)  #185 (line in Coconut source)

        if not _coconut_match_check_1:  #186 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("uri" not in _coconut_match_kwargs) and ("version" not in _coconut_match_kwargs) and ("changes" not in _coconut_match_kwargs) and ("vfs" not in _coconut_match_kwargs):  #186 (line in Coconut source)
                _coconut_match_set_name_uri = _coconut_match_args[0]  #186 (line in Coconut source)
                _coconut_match_set_name_version = _coconut_match_args[1]  #186 (line in Coconut source)
                _coconut_match_set_name_changes = _coconut_match_args[2]  #186 (line in Coconut source)
                _coconut_match_set_name_vfs = _coconut_match_args[3]  #186 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[4]  #186 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, VirtualFile):  #186 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is VirtualFile and _coconut.len(_coconut_match_temp_17) == 4 else _coconut_match_data_fields(_coconut_match_temp_17, VirtualFile, 'VirtualFile', 4)  #186 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #186 (line in Coconut source)
                        _coconut_match_set_name_file_version = _coconut_match_temp_18[1]  #186 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_18[2]  #186 (line in Coconut source)
                        _coconut_match_set_name_language = _coconut_match_temp_18[3]  #186 (line in Coconut source)
                        if not _coconut_match_kwargs:  #186 (line in Coconut source)
                            _coconut_match_check_1 = True  #186 (line in Coconut source)
            if _coconut_match_check_1:  #186 (line in Coconut source)
                uri = _coconut_match_set_name_uri  #186 (line in Coconut source)
                version = _coconut_match_set_name_version  #186 (line in Coconut source)
                changes = _coconut_match_set_name_changes  #186 (line in Coconut source)
                vfs = _coconut_match_set_name_vfs  #186 (line in Coconut source)
                file_version = _coconut_match_set_name_file_version  #186 (line in Coconut source)
                text = _coconut_match_set_name_text  #186 (line in Coconut source)
                language = _coconut_match_set_name_language  #186 (line in Coconut source)

                _coconut_where_logs_0, _coconut_where_changed_0 = applyChanges(text, changes)  #190 (line in Coconut source)


                return (_coconut_where_logs_0, _set(vfs, uri, VirtualFile(version, file_version + 1, _coconut_where_changed_0, language)))  #188 (line in Coconut source)


        if _coconut_match_check_1 is False:  #175 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _change', _coconut_match_args, _coconut_match_kwargs)  #175 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #193 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #193 (line in Coconut source)

def _all_of(apply: _coconut.typing.Callable[[_coconut_typevar_C_0, _coconut_typevar_A_1], Changed[_coconut_typevar_A_1]], changes: _coconut.typing.Iterable[_coconut_typevar_C_0], x: _coconut_typevar_A_1) -> Changed[_coconut_typevar_A_1]:  #193 (line in Coconut source)
    """Every change, one after another, with what there is to log about them."""  #194 (line in Coconut source)
    return reduce(_coconut_partial(_then, apply), changes, ((), x))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_of)  #193 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #198 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #198 (line in Coconut source)

def _then(  #198 (line in Coconut source)
    apply: _coconut.typing.Callable[[_coconut_typevar_C_1, _coconut_typevar_A_2], Changed[_coconut_typevar_A_2]],  #199 (line in Coconut source)
    so_far: Changed[_coconut_typevar_A_2],  #200 (line in Coconut source)
    change:  #201 (line in Coconut source)
    _coconut_typevar_C_1) -> Changed[_coconut_typevar_A_2]:  #202 (line in Coconut source)
    _coconut_where_logs_1, _coconut_where_x_0 = so_far  #204 (line in Coconut source)
    _coconut_where_more_0, _coconut_where_y_0 = apply(change, _coconut_where_x_0)  #205 (line in Coconut source)


    return ((*_coconut_where_logs_1, *_coconut_where_more_0), _coconut_where_y_0)  #203 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #198 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def applyChanges(  #208 (line in Coconut source)
    text: str,  #209 (line in Coconut source)
    changes: _coconut.typing.Iterable[TextDocumentContentChangeEvent]  #210 (line in Coconut source)
    ) -> Changed[str]:  #211 (line in Coconut source)
    """
    applyChanges :: Monad m => LogAction m (WithSeverity VfsLog) -> Rope -> [TextDocumentContentChangeEvent] -> m Rope
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(_all_of)(lambda change, old: applyChange(old, change), changes, text)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyChanges)  #208 (line in Coconut source)


if TYPE_CHECKING:  #218 (line in Coconut source)
    @_coconut_tco  #218 (line in Coconut source)
    def applyChange(text: str, change: TextDocumentContentChangeEvent) -> Changed[str]:  #218 (line in Coconut source)
        """
    applyChange :: Monad m => LogAction m (WithSeverity VfsLog) -> Rope -> TextDocumentContentChangeEvent -> m Rope
    """  #218 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, TextDocumentContentChangePartial, 'TextDocumentContentChangePartial', 3)  # type: _coconut_matched_fields  #223 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Range, 'Range', 2)  # type: _coconut_matched_fields  #223 (line in Coconut source)
        if _coconut.isinstance(change, TextDocumentContentChangePartial) and _coconut.bool():  #223 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(TextDocumentContentChangePartial)(change))[0]  #223 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Range)  #223 (line in Coconut source)
            start = _coconut.data_fields_tuple(_coconut.fields_of(Range)(_coconut_case_item_0))[0]  #223 (line in Coconut source)
            end = _coconut.data_fields_tuple(_coconut.fields_of(Range)(_coconut_case_item_0))[1]  #223 (line in Coconut source)
            new = _coconut.data_fields_tuple(_coconut.fields_of(TextDocumentContentChangePartial)(change))[1]  #223 (line in Coconut source)
            return changeChars(text, start, end, new)  #224 (line in Coconut source)
        _coconut_case_change_0 = _coconut_sentinel  #225 (line in Coconut source)
        return ((), _coconut_case_change_0.text)  #225 (line in Coconut source)


else:  #218 (line in Coconut source)
    @_coconut_tco  #218 (line in Coconut source)
    @_coconut_match_params('0 text, change', {"text": 'str', "change": 'TextDocumentContentChangeEvent', "return": 'Changed[str]'})  #218 (line in Coconut source)
    def applyChange(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #218 (line in Coconut source)
        """
    applyChange :: Monad m => LogAction m (WithSeverity VfsLog) -> Rope -> TextDocumentContentChangeEvent -> m Rope
    """  #218 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #218 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #218 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #218 (line in Coconut source)
        if not _coconut_match_check_2:  #223 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("text" not in _coconut_match_kwargs):  #223 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_args[0]  #223 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #223 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, TextDocumentContentChangePartial if TYPE_CHECKING or _coconut_type(TextDocumentContentChangePartial) is _coconut_type else _coconut_checkable(TextDocumentContentChangePartial)):  #223 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, TextDocumentContentChangePartial, 'TextDocumentContentChangePartial', 3)  # type: _coconut_matched_fields  #223 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #223 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_20[0]  #223 (line in Coconut source)
                        _coconut_match_set_name_new = _coconut_match_temp_20[1]  #223 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_21, Range if TYPE_CHECKING or _coconut_type(Range) is _coconut_type else _coconut_checkable(Range)):  #223 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Range, 'Range', 2)  # type: _coconut_matched_fields  #223 (line in Coconut source)
                            if _coconut_match_temp_22 is not None:  #223 (line in Coconut source)
                                _coconut_match_set_name_start = _coconut_match_temp_22[0]  #223 (line in Coconut source)
                                _coconut_match_set_name_end = _coconut_match_temp_22[1]  #223 (line in Coconut source)
                                if not _coconut_match_kwargs:  #223 (line in Coconut source)
                                    _coconut_match_check_2 = True  #223 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #223 (line in Coconut source)
                                _coconut_match_check_2 = None  #223 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_21, Range, 'Range', 2, ())  #223 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #223 (line in Coconut source)
                        _coconut_match_check_2 = None  #223 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_19, TextDocumentContentChangePartial, 'TextDocumentContentChangePartial', 3, ())  #223 (line in Coconut source)
            if _coconut_match_check_2:  #223 (line in Coconut source)
                text = _coconut_match_set_name_text  #223 (line in Coconut source)
                start = _coconut_match_set_name_start  #223 (line in Coconut source)
                end = _coconut_match_set_name_end  #223 (line in Coconut source)
                new = _coconut_match_set_name_new  #223 (line in Coconut source)

                return _coconut_tail_call_of(changeChars)(text, start, end, new)  #224 (line in Coconut source)

        if not _coconut_match_check_2:  #225 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("change" in _coconut_match_kwargs)):  #225 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("change")  #225 (line in Coconut source)
                _coconut_match_set_name_change = _coconut_match_temp_23  #225 (line in Coconut source)
                if not _coconut_match_kwargs:  #225 (line in Coconut source)
                    _coconut_match_check_2 = True  #225 (line in Coconut source)
            if _coconut_match_check_2:  #225 (line in Coconut source)
                change = _coconut_match_set_name_change  #225 (line in Coconut source)

                return ((), change.text)  #225 (line in Coconut source)



        if not _coconut_match_check_2:  #218 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def applyChange', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #218 (line in Coconut source)




@_coconut_tco  #228 (line in Coconut source)
def changeChars(text: str, start: Position, end: Position, new: str) -> Changed[str]:  #228 (line in Coconut source)
    """
    changeChars :: Monad m => LogAction m (WithSeverity VfsLog) -> Rope -> Position -> Position -> Text -> m Rope
    -- replaces what's between two positions, unless one of them is inside of a character
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(_replaced)(text, new, _offset_or_log(text, start), _offset_or_log(text, end))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(changeChars)  #228 (line in Coconut source)


def _offset_or_log(text: str, p: Position) -> _coconut.typing.Union[int, VfsLog]:  #236 (line in Coconut source)
    return (SplitInsideCodePoint(p, text) if (__coconut_none_coalesce_0__ := fromMaybeNone(positionOffset(text, p))) is None else __coconut_none_coalesce_0__)  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_offset_or_log)  #236 (line in Coconut source)


if TYPE_CHECKING:  #240 (line in Coconut source)
    def _replaced(text: str, new: str, start: _coconut.typing.Union[int, VfsLog], end: _coconut.typing.Union[int, VfsLog]) -> Changed[str]:  #240 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(VfsLog, _coconut.typing.cast(VfsLog, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #242 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_0):  #242 (line in Coconut source)
            _coconut_case_end_0 = end  #242 (line in Coconut source)
            return (_warning(_coconut_case_end_0), text)  #242 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(VfsLog, _coconut.typing.cast(VfsLog, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #243 (line in Coconut source)
        if _coconut.is_instance(start, _coconut_case_instance_1):  #243 (line in Coconut source)
            _coconut_case_start_0 = start  #243 (line in Coconut source)
            return (_warning(_coconut_case_start_0), text)  #243 (line in Coconut source)
        return ((), text[:min(start, end)] + new + text[end:])  #244 (line in Coconut source)


else:  #240 (line in Coconut source)
    @_coconut_match_params('0 text, new, start, end', {"text": 'str', "new": 'str', "start": '_coconut.typing.Union[int, VfsLog]', "end": '_coconut.typing.Union[int, VfsLog]', "return": 'Changed[str]'})  #240 (line in Coconut source)
    def _replaced(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #240 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #240 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #240 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #240 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #240 (line in Coconut source)
        if not _coconut_match_check_3:  #242 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #242 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("text" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("end" in _coconut_match_kwargs)):  #242 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_args[0]  #242 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("end")  #242 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_24, VfsLog):  #242 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_24  #242 (line in Coconut source)
                    if not _coconut_match_kwargs:  #242 (line in Coconut source)
                        _coconut_match_check_3 = True  #242 (line in Coconut source)
            if _coconut_match_check_3:  #242 (line in Coconut source)
                text = _coconut_match_set_name_text  #242 (line in Coconut source)
                end = _coconut_match_set_name_end  #242 (line in Coconut source)

                return (_warning(end), text)  #242 (line in Coconut source)

        if not _coconut_match_check_3:  #243 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #243 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("text" not in _coconut_match_kwargs) and ("start" not in _coconut_match_kwargs):  #243 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_args[0]  #243 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[2], VfsLog):  #243 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_args[2]  #243 (line in Coconut source)
                    if not _coconut_match_kwargs:  #243 (line in Coconut source)
                        _coconut_match_check_3 = True  #243 (line in Coconut source)
            if _coconut_match_check_3:  #243 (line in Coconut source)
                text = _coconut_match_set_name_text  #243 (line in Coconut source)
                start = _coconut_match_set_name_start  #243 (line in Coconut source)

                return (_warning(start), text)  #243 (line in Coconut source)

        if not _coconut_match_check_3:  #244 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #244 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("text" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("new" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("start" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("end" in _coconut_match_kwargs)):  #244 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("text")  #244 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("new")  #244 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("start")  #244 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("end")  #244 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_25  #244 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_match_temp_26  #244 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_27  #244 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_28  #244 (line in Coconut source)
                if not _coconut_match_kwargs:  #244 (line in Coconut source)
                    _coconut_match_check_3 = True  #244 (line in Coconut source)
            if _coconut_match_check_3:  #244 (line in Coconut source)
                text = _coconut_match_set_name_text  #244 (line in Coconut source)
                new = _coconut_match_set_name_new  #244 (line in Coconut source)
                start = _coconut_match_set_name_start  #244 (line in Coconut source)
                end = _coconut_match_set_name_end  #244 (line in Coconut source)

                return ((), text[:min(start, end)] + new + text[end:])  #244 (line in Coconut source)



        if _coconut_match_check_3 is False:  #240 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _replaced', _coconut_match_args, _coconut_match_kwargs)  #240 (line in Coconut source)




@_coconut_tco  #247 (line in Coconut source)
def changeFromServerVFS(  #247 (line in Coconut source)
    params: ApplyWorkspaceEditParams,  #248 (line in Coconut source)
    vfs: VFS  #249 (line in Coconut source)
    ) -> Changed[VFS]:  #250 (line in Coconut source)
    """
    changeFromServerVFS :: MonadState VFS m => LogAction m (WithSeverity VfsLog) -> TMessage Method_WorkspaceApplyEdit -> m ()
    -- what a client does when a server asks it to change something
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of(_all_of)(  #255 (line in Coconut source)
        _document_change,  #256 (line in Coconut source)
        sorted(documentChangesOf(params.edit), key=_version_of),  #257 (line in Coconut source)
        vfs)  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(changeFromServerVFS)  #247 (line in Coconut source)


def documentChangesOf(edit: WorkspaceEdit) -> _coconut.typing.Sequence[DocumentChange]:  #262 (line in Coconut source)
    """An edit's changes of documents, which can be written in two ways."""  #263 (line in Coconut source)
    return ([  #264 (line in Coconut source)
        TextDocumentEdit(OptionalVersionedTextDocumentIdentifier(uri, 0), edits)  #265 (line in Coconut source)
        for uri, edits in fromMaybe(_coconut_frozendict(), edit.changes).items()] if  #266 (line in Coconut source)
        (__coconut_none_coalesce_1__ := fromMaybeNone(edit.documentChanges)) is None else __coconut_none_coalesce_1__)  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(documentChangesOf)  #262 (line in Coconut source)


def _version_of(change: DocumentChange) -> int:  #270 (line in Coconut source)
    """Changes are made in the order of their versions, after those without one."""  #271 (line in Coconut source)
    return (-1 if (__coconut_none_coalesce_2__ := change.textDocument.version) is None else __coconut_none_coalesce_2__) if (isinstance)(change, TextDocumentEdit) else -1  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_version_of)  #270 (line in Coconut source)


if TYPE_CHECKING:  #275 (line in Coconut source)
    @_coconut_tco  #275 (line in Coconut source)
    def _document_change(change: DocumentChange, vfs: VFS) -> Changed[VFS]:  #275 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, TextDocumentEdit, 'TextDocumentEdit', 2)  # type: _coconut_matched_fields  #277 (line in Coconut source)
        if _coconut.isinstance(change, TextDocumentEdit):  #277 (line in Coconut source)
            doc = _coconut.data_fields_tuple(_coconut.fields_of(TextDocumentEdit)(change))[0]  #277 (line in Coconut source)
            edits = _coconut.data_fields_tuple(_coconut.fields_of(TextDocumentEdit)(change))[1]  #277 (line in Coconut source)
            return changeFromClientVFS(  #277 (line in Coconut source)
                DidChangeTextDocumentParams(  #278 (line in Coconut source)
                    VersionedTextDocumentIdentifier(doc.uri, ((__coconut_none_coalesce_3__ if (__coconut_none_coalesce_3__ := doc.version) else 0 if __coconut_none_coalesce_3__ is None else __coconut_none_coalesce_3__) if TYPE_CHECKING else 0 if (__coconut_none_coalesce_3__ := doc.version) is None else __coconut_none_coalesce_3__)), [  #279 (line in Coconut source)
                        TextDocumentContentChangePartial(edit.range_, edit.newText)  #281 (line in Coconut source)
                        for edit in sorted(edits, key=((lambda _coconut_obj: _coconut_obj.range_) if TYPE_CHECKING else _coconut.operator.attrgetter("range_")), reverse=True)]), vfs)  #282 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(CreateFile, _coconut.typing.cast(CreateFile, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #287 (line in Coconut source)
        if _coconut.is_instance(change, _coconut_case_instance_2):  #289 (line in Coconut source)
            _coconut_case_change_1 = change  #289 (line in Coconut source)
            _coconut_where_uri_3 = toNormalizedUri(_coconut_case_change_1.uri)  #293 (line in Coconut source)
            return ((), vfs  #289 (line in Coconut source)
                if _coconut_where_uri_3 in vfs.vfsMap and not _overwrites(_coconut_case_change_1.options)  #290 (line in Coconut source)
                else _set(vfs, _coconut_where_uri_3, VirtualFile(0, 0, "")))  #291 (line in Coconut source)

        _coconut_case_instance_3 = _coconut.instance_of(RenameFile, _coconut.typing.cast(RenameFile, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #294 (line in Coconut source)
        if _coconut.is_instance(change, _coconut_case_instance_3):  #296 (line in Coconut source)
            _coconut_case_change_2 = change  #296 (line in Coconut source)
            _coconut_where_old_0, _coconut_where_new_0 = toNormalizedUri(_coconut_case_change_2.oldUri), toNormalizedUri(_coconut_case_change_2.newUri)  #301 (line in Coconut source)
            _coconut_where_entry_2 = vfs.vfsMap.get(_coconut_where_old_0)  #302 (line in Coconut source)
            return ((), vfs  #296 (line in Coconut source)
                if _coconut_where_entry_2 is None  #297 (line in Coconut source)
                or _coconut_where_new_0 in vfs.vfsMap and not _overwrites(_coconut_case_change_2.options)  #298 (line in Coconut source)
                else _set(_unset(vfs, _coconut_where_old_0), _coconut_where_new_0, _coconut_where_entry_2))  #299 (line in Coconut source)

        _coconut_case_instance_4 = _coconut.instance_of(DeleteFile, _coconut.typing.cast(DeleteFile, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #303 (line in Coconut source)
        if _coconut.is_instance(change, _coconut_case_instance_4):  #303 (line in Coconut source)
            _coconut_case_change_3 = change  #303 (line in Coconut source)
            _coconut_where_uri_4 = toNormalizedUri(_coconut_case_change_3.uri)  #316 (line in Coconut source)
            _coconut_where_option_0 = _coconut_partial(_option, _coconut_case_change_3.options)  #317 (line in Coconut source)


            return ((*_warning(*([CantRecursiveDelete(_coconut_where_uri_4),] if _coconut_where_option_0("recursive") else [])),  #305 (line in Coconut source)
                    *_warning(*([]  #306 (line in Coconut source)
                            if _coconut_where_uri_4 in vfs.vfsMap or _coconut_where_option_0("ignoreIfNotExists")  #309 (line in Coconut source)
                            else [DeleteNonExistent(_coconut_where_uri_4),]))),  #310 (line in Coconut source)
                _unset(vfs, _coconut_where_uri_4))  #314 (line in Coconut source)

        raise _coconut.NotImplementedError  #275 (line in Coconut source)
else:  #275 (line in Coconut source)
    @_coconut_tco  #275 (line in Coconut source)
    @_coconut_match_params('0 change, vfs', {"change": 'DocumentChange', "vfs": 'VFS', "return": 'Changed[VFS]'})  #275 (line in Coconut source)
    def _document_change(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #275 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #275 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #275 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #275 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #275 (line in Coconut source)
        if not _coconut_match_check_4:  #277 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #277 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("vfs" in _coconut_match_kwargs)):  #277 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #277 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("vfs")  #277 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, TextDocumentEdit if TYPE_CHECKING or _coconut_type(TextDocumentEdit) is _coconut_type else _coconut_checkable(TextDocumentEdit)):  #277 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_29, TextDocumentEdit, 'TextDocumentEdit', 2)  # type: _coconut_matched_fields  #277 (line in Coconut source)
                    _coconut_match_set_name_vfs = _coconut_match_temp_30  #277 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #277 (line in Coconut source)
                        _coconut_match_set_name_doc = _coconut_match_temp_31[0]  #277 (line in Coconut source)
                        _coconut_match_set_name_edits = _coconut_match_temp_31[1]  #277 (line in Coconut source)
                        if not _coconut_match_kwargs:  #277 (line in Coconut source)
                            _coconut_match_check_4 = True  #277 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #277 (line in Coconut source)
                        _coconut_match_check_4 = None  #277 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_29, TextDocumentEdit, 'TextDocumentEdit', 2, ())  #277 (line in Coconut source)
            if _coconut_match_check_4:  #277 (line in Coconut source)
                doc = _coconut_match_set_name_doc  #277 (line in Coconut source)
                edits = _coconut_match_set_name_edits  #277 (line in Coconut source)
                vfs = _coconut_match_set_name_vfs  #277 (line in Coconut source)

                return _coconut_tail_call_of(changeFromClientVFS)(  #277 (line in Coconut source)
                    DidChangeTextDocumentParams(  #278 (line in Coconut source)
                        VersionedTextDocumentIdentifier(doc.uri, ((__coconut_none_coalesce_3__ if (__coconut_none_coalesce_3__ := doc.version) else 0 if __coconut_none_coalesce_3__ is None else __coconut_none_coalesce_3__) if TYPE_CHECKING else 0 if (__coconut_none_coalesce_3__ := doc.version) is None else __coconut_none_coalesce_3__)), [  #279 (line in Coconut source)
                            TextDocumentContentChangePartial(edit.range_, edit.newText)  #281 (line in Coconut source)
                            for edit in sorted(edits, key=((lambda _coconut_obj: _coconut_obj.range_) if TYPE_CHECKING else _coconut.operator.attrgetter("range_")), reverse=True)]), vfs)  #282 (line in Coconut source)

        if not _coconut_match_check_4:  #287 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #287 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("change" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("vfs" in _coconut_match_kwargs)):  #287 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("change")  #287 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("vfs")  #287 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_32, CreateFile):  #287 (line in Coconut source)
                    _coconut_match_set_name_change = _coconut_match_temp_32  #287 (line in Coconut source)
                    _coconut_match_set_name_vfs = _coconut_match_temp_33  #287 (line in Coconut source)
                    if not _coconut_match_kwargs:  #287 (line in Coconut source)
                        _coconut_match_check_4 = True  #287 (line in Coconut source)
            if _coconut_match_check_4:  #287 (line in Coconut source)
                change = _coconut_match_set_name_change  #287 (line in Coconut source)
                vfs = _coconut_match_set_name_vfs  #287 (line in Coconut source)

                _coconut_where_uri_3 = toNormalizedUri(change.uri)  #293 (line in Coconut source)
                return ((), vfs  #289 (line in Coconut source)
                    if _coconut_where_uri_3 in vfs.vfsMap and not _overwrites(change.options)  #290 (line in Coconut source)
                    else _set(vfs, _coconut_where_uri_3, VirtualFile(0, 0, "")))  #291 (line in Coconut source)


        if not _coconut_match_check_4:  #294 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #294 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("change" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("vfs" in _coconut_match_kwargs)):  #294 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("change")  #294 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("vfs")  #294 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_34, RenameFile):  #294 (line in Coconut source)
                    _coconut_match_set_name_change = _coconut_match_temp_34  #294 (line in Coconut source)
                    _coconut_match_set_name_vfs = _coconut_match_temp_35  #294 (line in Coconut source)
                    if not _coconut_match_kwargs:  #294 (line in Coconut source)
                        _coconut_match_check_4 = True  #294 (line in Coconut source)
            if _coconut_match_check_4:  #294 (line in Coconut source)
                change = _coconut_match_set_name_change  #294 (line in Coconut source)
                vfs = _coconut_match_set_name_vfs  #294 (line in Coconut source)

                _coconut_where_old_0, _coconut_where_new_0 = toNormalizedUri(change.oldUri), toNormalizedUri(change.newUri)  #301 (line in Coconut source)
                _coconut_where_entry_2 = vfs.vfsMap.get(_coconut_where_old_0)  #302 (line in Coconut source)
                return ((), vfs  #296 (line in Coconut source)
                    if _coconut_where_entry_2 is None  #297 (line in Coconut source)
                    or _coconut_where_new_0 in vfs.vfsMap and not _overwrites(change.options)  #298 (line in Coconut source)
                    else _set(_unset(vfs, _coconut_where_old_0), _coconut_where_new_0, _coconut_where_entry_2))  #299 (line in Coconut source)


        if not _coconut_match_check_4:  #303 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #303 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("change" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("vfs" in _coconut_match_kwargs)):  #303 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("change")  #303 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("vfs")  #303 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_36, DeleteFile):  #303 (line in Coconut source)
                    _coconut_match_set_name_change = _coconut_match_temp_36  #303 (line in Coconut source)
                    _coconut_match_set_name_vfs = _coconut_match_temp_37  #303 (line in Coconut source)
                    if not _coconut_match_kwargs:  #303 (line in Coconut source)
                        _coconut_match_check_4 = True  #303 (line in Coconut source)
            if _coconut_match_check_4:  #303 (line in Coconut source)
                change = _coconut_match_set_name_change  #303 (line in Coconut source)
                vfs = _coconut_match_set_name_vfs  #303 (line in Coconut source)

                _coconut_where_uri_4 = toNormalizedUri(change.uri)  #316 (line in Coconut source)
                _coconut_where_option_0 = _coconut_partial(_option, change.options)  #317 (line in Coconut source)


                return ((*_warning(*([CantRecursiveDelete(_coconut_where_uri_4),] if _coconut_where_option_0("recursive") else [])),  #305 (line in Coconut source)
                        *_warning(*([]  #306 (line in Coconut source)
                                if _coconut_where_uri_4 in vfs.vfsMap or _coconut_where_option_0("ignoreIfNotExists")  #309 (line in Coconut source)
                                else [DeleteNonExistent(_coconut_where_uri_4),]))),  #310 (line in Coconut source)
                    _unset(vfs, _coconut_where_uri_4))  #314 (line in Coconut source)


        if not _coconut_match_check_4:  #275 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _document_change', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_1)  #275 (line in Coconut source)




def _option(options: Maybe[T.Any], name: str) -> bool:  #320 (line in Coconut source)
    return options.__bind__(_coconut_complex_partial(getattr, {1: name}, 2, ())) == Just(True)  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_option)  #320 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def _overwrites(options: Maybe[T.Any]) -> bool:  #324 (line in Coconut source)
    """Whether a file that's there already is replaced. overwrite wins over ignoreIfExists."""  #325 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(False,  #326 (line in Coconut source)
        lambda found: fromMaybe(found.ignoreIfExists == Just(False), found.overwrite),  #328 (line in Coconut source)
        options)  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_overwrites)  #324 (line in Coconut source)


def virtualFileName(directory: str, uri: NormalizedUri, file: VirtualFile) -> str:  #333 (line in Coconut source)
    """A name for a copy of a document, which is another one for each version of it."""  #334 (line in Coconut source)
    _coconut_where_path_0 = PurePath(fromMaybe("", uriToFilePath(fromNormalizedUri(uri))))  #339 (line in Coconut source)


    return str(  #335 (line in Coconut source)
        PurePath(directory)  #336 (line in Coconut source)
        / f"{_coconut_where_path_0.name}-{file.file_version:05}-{_fingerprint(uri)}{_coconut_where_path_0.suffix}")  #337 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(virtualFileName)  #333 (line in Coconut source)


def _fingerprint(uri: NormalizedUri) -> str:  #342 (line in Coconut source)
    return hashlib.sha256(uri.getNormalizedUri.encode()).hexdigest()[:16]  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fingerprint)  #342 (line in Coconut source)


@_coconut_tco  #346 (line in Coconut source)
def persistFileVFS(  #346 (line in Coconut source)
    directory: str,  #347 (line in Coconut source)
    vfs: VFS,  #348 (line in Coconut source)
    uri: NormalizedUri  #349 (line in Coconut source)
    ) -> Maybe[(_coconut.typing.Tuple[str, IO[Logs]])]:  #350 (line in Coconut source)
    """
    persistFileVFS :: MonadIO m => LogAction m (WithSeverity VfsLog) -> FilePath -> VFS -> NormalizedUri -> Maybe (FilePath, m ())
    -- the name of a file for an open document, and an action that writes it if it isn't there
    """  #354 (line in Coconut source)
    _coconut_where_file_0 = vfs.vfsMap.get(uri)  #360 (line in Coconut source)
    _coconut_where_name_0 = (  #361 (line in Coconut source)
        virtualFileName(directory, uri, _coconut_where_file_0) if (_coconut.isinstance)(  #362 (line in Coconut source)
        _coconut_where_file_0, VirtualFile)  #363 (line in Coconut source)
        else "")  #364 (line in Coconut source)


    if (_coconut.isinstance)(_coconut_where_file_0, VirtualFile):  #357 (line in Coconut source)
        return _coconut_tail_call_of(Just)((_coconut_where_name_0, IO(_coconut_partial(_write_new, uri, _coconut_where_name_0, _coconut_where_file_0.file_text))))  #356 (line in Coconut source)
    return nothing  #358 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(persistFileVFS)  #346 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def _write_new(uri: NormalizedUri, name: str, text: str) -> Logs:  #368 (line in Coconut source)
    if os.path.exists(name):  #369 (line in Coconut source)
        return ()  #370 (line in Coconut source)
    with open(name, "w", encoding="utf-8", newline="") as file:  #371 (line in Coconut source)
        file.write(text)  #372 (line in Coconut source)
    return _coconut_tail_call_of(_debug)(PersistingFile(uri, name))  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_new)  #368 (line in Coconut source)


@deriving(Ord)  #376 (line in Coconut source)
class CodePointPosition(_coconut.NamedTuple("CodePointPosition", [("line", 'int'), ("character", 'int')])):  #377 (line in Coconut source)
    """
    data CodePointPosition = CodePointPosition { _line :: UInt, _character :: UInt }
    """  #380 (line in Coconut source)


    __slots__ = ()  #377 (line in Coconut source)
    _coconut_is_data = True  #377 (line in Coconut source)
    __match_args__ = ('line', 'character')  #377 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #377 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #377 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #377 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #377 (line in Coconut source)
    def __eq__(self, other):  #377 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #377 (line in Coconut source)
    def __hash__(self):  #377 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #377 (line in Coconut source)
    if not TYPE_CHECKING:  #377 (line in Coconut source)
        line: int  #377 (line in Coconut source)
        character: int  #377 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #377 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #377 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #377 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #377 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #377 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (line, character,) = _coconut.data_field_getters(2)  #377 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #377 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('line', 'character'))  #377 (line in Coconut source)

@deriving(Ord)  #383 (line in Coconut source)
class CodePointRange(_coconut.NamedTuple("CodePointRange", [("start", 'CodePointPosition'), ("end", 'CodePointPosition')])):  #384 (line in Coconut source)
    """
    data CodePointRange = CodePointRange { _start :: CodePointPosition, _end :: CodePointPosition }
    """  #387 (line in Coconut source)


    __slots__ = ()  #384 (line in Coconut source)
    _coconut_is_data = True  #384 (line in Coconut source)
    __match_args__ = ('start', 'end')  #384 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #384 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #384 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #384 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #384 (line in Coconut source)
    def __eq__(self, other):  #384 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #384 (line in Coconut source)
    def __hash__(self):  #384 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #384 (line in Coconut source)
    if not TYPE_CHECKING:  #384 (line in Coconut source)
        start: CodePointPosition  #384 (line in Coconut source)
        end: CodePointPosition  #384 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #384 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #384 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #384 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #384 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #384 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, end,) = _coconut.data_field_getters(2)  #384 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #384 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'end'))  #384 (line in Coconut source)

@_coconut_tco  #390 (line in Coconut source)
def _line_of(file: VirtualFile, line: int) -> Maybe[str]:  #390 (line in Coconut source)
    """A line of a document, with its newline."""  #391 (line in Coconut source)
    _coconut_where_start_0 = lineOffset(file.file_text, line)  #397 (line in Coconut source)
    _coconut_where_end_0 = file.file_text.find("\n", (0 if _coconut_where_start_0 is None else _coconut_where_start_0))  #398 (line in Coconut source)


    if _coconut_where_start_0 is None:  #393 (line in Coconut source)
        return nothing  #393 (line in Coconut source)
    return _coconut_tail_call_of(Just)(  #393 (line in Coconut source)
            file.file_text[_coconut_where_start_0:_coconut_where_end_0 + 1 if _coconut_where_end_0 >= 0 else None])  #394 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line_of)  #390 (line in Coconut source)


@_coconut_tco  #401 (line in Coconut source)
def codePointPositionToPosition(  #401 (line in Coconut source)
    file: VirtualFile,  #402 (line in Coconut source)
    p: CodePointPosition  #403 (line in Coconut source)
    ) -> Maybe[Position]:  #404 (line in Coconut source)
    """
    codePointPositionToPosition :: VirtualFile -> CodePointPosition -> Maybe Position
    -- Nothing if the document doesn't have it
    """  #408 (line in Coconut source)
    return _coconut_tail_call_of(_line_of(file, p.line).__bind__)(  #409 (line in Coconut source)
        lambda line: Just(Position(p.line, utf16Length(line[:p.character])))  #410 (line in Coconut source)
        if p.character <= len(line)  #411 (line in Coconut source)
        else nothing)  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(codePointPositionToPosition)  #401 (line in Coconut source)


@_coconut_tco  #416 (line in Coconut source)
def positionToCodePointPosition(  #416 (line in Coconut source)
    file: VirtualFile,  #417 (line in Coconut source)
    p: Position  #418 (line in Coconut source)
    ) -> Maybe[CodePointPosition]:  #419 (line in Coconut source)
    """
    positionToCodePointPosition :: VirtualFile -> Position -> Maybe CodePointPosition
    -- also Nothing if it's inside of a character
    """  #423 (line in Coconut source)
    return _coconut_tail_call_of(_line_of(file, p.line).__bind__)(  #424 (line in Coconut source)
        lambda line: utf16Column(line, p.character).__fmap__(_coconut_partial(CodePointPosition, p.line))  #425 (line in Coconut source)
        if p.character <= utf16Length(line)  #426 (line in Coconut source)
        else nothing)  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(positionToCodePointPosition)  #416 (line in Coconut source)


@_coconut_tco  #431 (line in Coconut source)
def codePointRangeToRange(file: VirtualFile, r: CodePointRange) -> Maybe[Range]:  #431 (line in Coconut source)
    """
    codePointRangeToRange :: VirtualFile -> CodePointRange -> Maybe Range
    """  #434 (line in Coconut source)
    return _coconut_tail_call_of(codePointPositionToPosition(file, r.start).__bind__)(  #435 (line in Coconut source)
        lambda start: codePointPositionToPosition(file, r.end).__fmap__(_coconut_partial(Range, start)))  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(codePointRangeToRange)  #431 (line in Coconut source)


@_coconut_tco  #440 (line in Coconut source)
def rangeToCodePointRange(file: VirtualFile, r: Range) -> Maybe[CodePointRange]:  #440 (line in Coconut source)
    """
    rangeToCodePointRange :: VirtualFile -> Range -> Maybe CodePointRange
    """  #443 (line in Coconut source)
    return _coconut_tail_call_of(positionToCodePointPosition(file, r.start).__bind__)(  #444 (line in Coconut source)
        lambda start: positionToCodePointPosition(file, r.end).__fmap__(  #445 (line in Coconut source)
            _coconut_partial(CodePointRange, start)))  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rangeToCodePointRange)  #440 (line in Coconut source)


def rangeLinesFromVfs(file: VirtualFile, r: Range) -> str:  #451 (line in Coconut source)
    """
    rangeLinesFromVfs :: VirtualFile -> Range -> Text
    -- the whole lines of a range, without the one that it ends in
    """  #455 (line in Coconut source)
    @_coconut_tco  #456 (line in Coconut source)
    def _coconut_where__start_0(line: int) -> _coconut.typing.Optional[int]:  #456 (line in Coconut source)
        return _coconut_tail_call_of(lineOffset)(file.file_text, line)  #457 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where__start_0, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut})  #457 (line in Coconut source)


    return file.file_text[_coconut_where__start_0(r.start.line):_coconut_where__start_0(r.end.line)]  #456 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(rangeLinesFromVfs)  #451 (line in Coconut source)


__all__ = [  #460 (line in Coconut source)
    "applyChange",  #461 (line in Coconut source)
    "applyChanges",  #462 (line in Coconut source)
    "ApplyChangeToClosedFile",  #463 (line in Coconut source)
    "CantRecursiveDelete",  #464 (line in Coconut source)
    "changeChars",  #465 (line in Coconut source)
    "Changed",  #466 (line in Coconut source)
    "changeFromClientVFS",  #467 (line in Coconut source)
    "changeFromServerVFS",  #468 (line in Coconut source)
    "ClosedVirtualFile",  #469 (line in Coconut source)
    "closeVFS",  #470 (line in Coconut source)
    "Closing",  #471 (line in Coconut source)
    "CodePointPosition",  #472 (line in Coconut source)
    "codePointPositionToPosition",  #473 (line in Coconut source)
    "CodePointRange",  #474 (line in Coconut source)
    "codePointRangeToRange",  #475 (line in Coconut source)
    "DeleteNonExistent",  #476 (line in Coconut source)
    "documentChangesOf",  #477 (line in Coconut source)
    "emptyVFS",  #478 (line in Coconut source)
    "Logs",  #479 (line in Coconut source)
    "Opening",  #480 (line in Coconut source)
    "openVFS",  #481 (line in Coconut source)
    "persistFileVFS",  #482 (line in Coconut source)
    "PersistingFile",  #483 (line in Coconut source)
    "positionToCodePointPosition",  #484 (line in Coconut source)
    "rangeLinesFromVfs",  #485 (line in Coconut source)
    "rangeToCodePointRange",  #486 (line in Coconut source)
    "SplitInsideCodePoint",  #487 (line in Coconut source)
    "URINotFound",  #488 (line in Coconut source)
    "VFS",  #489 (line in Coconut source)
    "VfsLog",  #490 (line in Coconut source)
    "VirtualFile",  #491 (line in Coconut source)
    "VirtualFileEntry",  #492 (line in Coconut source)
    "virtualFileName"]  #493 (line in Coconut source)
