#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2e423323

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/WaiAppStatic/Storage/Embedded.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
WaiAppStatic.Storage.Embedded (the wai-app-static package): files that are in
the program itself, or made when they're asked for.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



from prelude.base.classes import fmap  #6 (line in Coconut source)
from prelude.base.io import IO  #7 (line in Coconut source)
from prelude.base.types import Either  #8 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Left  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.Codec.Compression.GZip import compress  #9 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #10 (line in Coconut source)
from prelude.Network.Mime import defaultMimeLookup  #11 (line in Coconut source)
from prelude.Network.Mime import MimeType  #11 (line in Coconut source)
from prelude.Network.Wai import responseBuilder  #12 (line in Coconut source)
from prelude.WaiAppStatic.Storage.Filesystem import defaultFileServerSettings  #13 (line in Coconut source)
from prelude.WaiAppStatic.Storage.Filesystem import defaultWebAppSettings  #13 (line in Coconut source)
from prelude.WaiAppStatic.Storage.Filesystem import hashOf  #13 (line in Coconut source)
from prelude.WaiAppStatic.Types import File  #16 (line in Coconut source)
from prelude.WaiAppStatic.Types import Folder  #16 (line in Coconut source)
from prelude.WaiAppStatic.Types import LookupResult  #16 (line in Coconut source)
from prelude.WaiAppStatic.Types import LRFile  #16 (line in Coconut source)
from prelude.WaiAppStatic.Types import LRFolder  #16 (line in Coconut source)
from prelude.WaiAppStatic.Types import LRNotFound  #16 (line in Coconut source)
from prelude.WaiAppStatic.Types import Piece  #16 (line in Coconut source)
from prelude.WaiAppStatic.Types import Pieces  #16 (line in Coconut source)
from prelude.WaiAppStatic.Types import StaticSettings  #16 (line in Coconut source)


@_coconut_tco  #29 (line in Coconut source)
def embeddedSettings(files: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, bytes])]) -> StaticSettings:  #29 (line in Coconut source)
    """
    embeddedSettings :: [(FilePath, ByteString)] -> StaticSettings
    -- files by their paths, served as defaultFileServerSettings does

    embeddedSettings([("index.html", b"<p>Hello"), ("css/a.css", b"p {color: red}")])
    """  #35 (line in Coconut source)
    _coconut_where_contents_0 = frozendict({  #39 (line in Coconut source)
        tuple((part for part in path.split("/") if part)): _file_of(  #40 (line in Coconut source)
            path.rsplit("/", 1)[-1], given)  #41 (line in Coconut source)
        for path, given in files})  #43 (line in Coconut source)


    return _coconut_tail_call_of(defaultFileServerSettings("")._replace)(  #36 (line in Coconut source)
        ssLookupFile=lambda pieces: IO(lambda: _found(_coconut_where_contents_0, pieces)), ssUseHash=True)  #37 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(embeddedSettings)  #29 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def _file_of(name: str, contents: bytes) -> File:  #47 (line in Coconut source)
    return _coconut_tail_call_of(File)(  #47 (line in Coconut source)
        len(contents),  #48 (line in Coconut source)
        lambda status, headers: responseBuilder(status, headers, byteString(contents)),  #49 (line in Coconut source)
        Piece(name),  #50 (line in Coconut source)
        IO(lambda: Just(hashOf(contents))),  #51 (line in Coconut source)
        nothing)  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file_of)  #47 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def _found(files: frozendict[(_coconut.typing.Tuple[str, ...]), File], pieces: Pieces) -> LookupResult:  #56 (line in Coconut source)
    path = tuple((piece.name for piece in pieces if piece.name))  #57 (line in Coconut source)
    is_folder = not pieces or not pieces[-1].name  #58 (line in Coconut source)
    if path in files:  #59 (line in Coconut source)
        if is_folder:  #60 (line in Coconut source)
            return _coconut_tail_call_of(LRNotFound)()  #60 (line in Coconut source)
        return _coconut_tail_call_of(LRFile)(files[path])  #60 (line in Coconut source)
    inside = {parts[len(path)]: parts for parts in files if parts[:len(path)] == path}  #61 (line in Coconut source)
    if path and not inside:  #62 (line in Coconut source)
        return _coconut_tail_call_of(LRNotFound)()  #63 (line in Coconut source)
    entries: _coconut.typing.Sequence[Either[Piece, File]] = [  #64 (line in Coconut source)
        Right(files[parts]) if len(parts) == len(path) + 1 else Left(Piece(name))  #65 (line in Coconut source)
        for name, parts in inside.items()]  #66 (line in Coconut source)
    return _coconut_tail_call_of(LRFolder)(Folder(entries))  #68 (line in Coconut source)


#: type Etag = Text
#: -- "" for none
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_found)  #56 (line in Coconut source)


if TYPE_CHECKING:  #73 (line in Coconut source)
    Etag = _coconut.TypeAliasType("Etag", 'str')  # type: _coconut.typing.TypeAlias  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    Etag = _coconut_type_alias('Etag', 'str', _coconut.globals())  #73 (line in Coconut source)



class EmbeddableEntry(_coconut.NamedTuple("EmbeddableEntry", [("eLocation", 'str'), ("eMimeType", 'MimeType'), ("eContent", 'Either[(_coconut.typing.Tuple[Etag, bytes]), IO[(_coconut.typing.Tuple[Etag, bytes])]]')])):  #76 (line in Coconut source)
    """
    data EmbeddableEntry = EmbeddableEntry {eLocation :: Text, eMimeType :: MimeType, eContent :: Either (Etag, ByteString) (IO (Etag, ByteString))}
    -- what's at a path: Left has something that doesn't change, and Right makes
    --  it anew each time that it's asked for
    """  #85 (line in Coconut source)


    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('eLocation', 'eMimeType', 'eContent')  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        eLocation: str  #76 (line in Coconut source)
        eMimeType: MimeType  #76 (line in Coconut source)
        eContent: Either[(_coconut.typing.Tuple[Etag, bytes]), IO[(_coconut.typing.Tuple[Etag, bytes])]]  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (eLocation, eMimeType, eContent,) = _coconut.data_field_getters(3)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('eLocation', 'eMimeType', 'eContent'))  #76 (line in Coconut source)

@_coconut_tco  #88 (line in Coconut source)
def mkSettings(entries: _coconut.typing.Sequence[EmbeddableEntry]) -> StaticSettings:  #88 (line in Coconut source)
    """
    mkSettings :: [EmbeddableEntry] -> StaticSettings
    -- text that doesn't change is compressed once, here, if that makes it
    --  shorter, and always given that way (every browser can read it). Folders
    --  aren't served.
    """  #94 (line in Coconut source)
    _coconut_where_types_0 = frozendict({entry.eLocation: entry.eMimeType for entry in entries})  #98 (line in Coconut source)
    _coconut_where_files_0 = frozendict({entry.eLocation: _embedded(entry) for entry in entries})  #99 (line in Coconut source)

    @_coconut_tco  #101 (line in Coconut source)
    def _coconut_where_lookup_file_0(pieces: Pieces) -> IO[LookupResult]:  #101 (line in Coconut source)
        _coconut_where_path_0 = "/".join([piece.name for piece in pieces])  #104 (line in Coconut source)

        if _coconut_where_path_0 in _coconut_where_files_0:  #102 (line in Coconut source)
            return _coconut_tail_call_of(fmap)(LRFile, _coconut_where_files_0[_coconut_where_path_0])  #102 (line in Coconut source)
        return _coconut_tail_call_of(IO)(LRNotFound)  #102 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_lookup_file_0, None, lambda: {"Pieces": lambda: Pieces, "IO": lambda: IO, "LookupResult": lambda: LookupResult})  #101 (line in Coconut source)


    @_coconut_tco  #106 (line in Coconut source)
    def _coconut_where_mime_type_0(file: File) -> IO[MimeType]:  #106 (line in Coconut source)
        return _coconut_tail_call_of(IO)(  #106 (line in Coconut source)
            lambda: (defaultMimeLookup(file.fileName.name) if (__coconut_none_coalesce_0__ := _coconut_where_types_0.get(file.fileName.name)) is None else __coconut_none_coalesce_0__))  #107 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_mime_type_0, None, lambda: {"File": lambda: File, "IO": lambda: IO, "MimeType": lambda: MimeType})  #106 (line in Coconut source)


    return _coconut_tail_call_of(defaultWebAppSettings("")._replace)(  #95 (line in Coconut source)
        ssLookupFile=_coconut_where_lookup_file_0, ssGetMimeType=_coconut_where_mime_type_0)  #96 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkSettings)  #88 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def _embedded(entry: EmbeddableEntry) -> IO[File]:  #111 (line in Coconut source)
    _coconut_case_match_to_0 = entry.eContent  #112 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #113 (line in Coconut source)
    if TYPE_CHECKING:  #113 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #113 (line in Coconut source)
        _coconut_match_set_name_etag = _coconut.unmatched  #113 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut.unmatched  #113 (line in Coconut source)
        etag = _coconut.unmatched  #113 (line in Coconut source)
        contents = _coconut.unmatched  #113 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #113 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #113 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #113 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #113 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #113 (line in Coconut source)
                _coconut_match_set_name_etag = _coconut_match_temp_1[0]  #113 (line in Coconut source)
                _coconut_match_set_name_contents = _coconut_match_temp_1[1]  #113 (line in Coconut source)
                _coconut_case_match_check_0 = True  #113 (line in Coconut source)
    if _coconut_case_match_check_0:  #113 (line in Coconut source)
        etag = _coconut_match_set_name_etag  #113 (line in Coconut source)
        contents = _coconut_match_set_name_contents  #113 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #113 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Left((etag, contents))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #113 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #113 (line in Coconut source)
        file = _entry_file(  #114 (line in Coconut source)
            entry.eLocation, etag, *_compressed(entry.eMimeType, contents))  #115 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: file)  #117 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #118 (line in Coconut source)
        if TYPE_CHECKING:  #118 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #118 (line in Coconut source)
            _coconut_match_set_name_make = _coconut.unmatched  #118 (line in Coconut source)
            make = _coconut.unmatched  #118 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #118 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #118 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #118 (line in Coconut source)
                _coconut_match_set_name_make = _coconut_match_temp_2[0]  #118 (line in Coconut source)
                _coconut_case_match_check_0 = True  #118 (line in Coconut source)
        if _coconut_case_match_check_0:  #118 (line in Coconut source)
            make = _coconut_match_set_name_make  #118 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #118 (line in Coconut source)
            return _coconut_tail_call_of(fmap)(lambda given: _entry_file(entry.eLocation, *given), make)  #119 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #112 (line in Coconut source)
        if TYPE_CHECKING:  #112 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #112 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #112 (line in Coconut source)
                _coconut.match_already_handled()  #112 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #112 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #112 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_match_to_0))[0]  #112 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #112 (line in Coconut source)
                    _coconut.match_already_handled()  #112 (line in Coconut source)
                else:  #112 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #112 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #112 (line in Coconut source)
            else:  #112 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #112 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #112 (line in Coconut source)
            assert not _coconut.isinstance(entry.eContent, _coconut.unhandled_data_type(Right, 1)[0] or Right)  #112 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_embedded)  #111 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def _entry_file(  #122 (line in Coconut source)
    location: str,  #123 (line in Coconut source)
    etag: Etag,  #124 (line in Coconut source)
    contents: bytes,  #125 (line in Coconut source)
    headers: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, bytes])]=()) -> File:  #126 (line in Coconut source)
    return _coconut_tail_call_of(File)(  #127 (line in Coconut source)
        len(contents),  #128 (line in Coconut source)
        lambda status, others: responseBuilder(  #129 (line in Coconut source)
            status, [*others, *headers], byteString(contents)),  #130 (line in Coconut source)
        Piece(location),  #132 (line in Coconut source)
        IO(lambda: _maybe_tag(etag)),  #133 (line in Coconut source)
        nothing)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entry_file)  #122 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def _maybe_tag(etag: Etag) -> Maybe[bytes]:  #138 (line in Coconut source)
    if etag:  #138 (line in Coconut source)
        return _coconut_tail_call_of(Just)(etag.encode())  #138 (line in Coconut source)
    return nothing  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe_tag)  #138 (line in Coconut source)


_COMPRESSIBLE = frozenset(  #141 (line in Coconut source)
    {b"application/json", b"application/javascript", b"application/ecmascript"})  #142 (line in Coconut source)


def _compressed(mime_type: MimeType, contents: bytes) -> (_coconut.typing.Tuple[bytes, _coconut.typing.Sequence[(_coconut.typing.Tuple[str, bytes])]]):  #146 (line in Coconut source)
    if mime_type.startswith(b"text/") or mime_type in _COMPRESSIBLE:  #147 (line in Coconut source)
        shorter = compress(contents)  #148 (line in Coconut source)
        if len(shorter) < len(contents):  #149 (line in Coconut source)
            return shorter, [("Content-Encoding", b"gzip"),]  #150 (line in Coconut source)
    return contents, []  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compressed)  #146 (line in Coconut source)


__all__ = ["embeddedSettings", "Etag", "EmbeddableEntry", "mkSettings"]  #154 (line in Coconut source)
