#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8a9c8648

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Hakyll/Core/Provider/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hakyll.Core.Provider.Internal (the hakyll package): the files that a site is
made from, and which of them have changed since the last time.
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



import datetime as _datetime  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.io import readFile  #11 (line in Coconut source)
from prelude.base.show import show  #12 (line in Coconut source)
from prelude.base.types import error  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Nothing  #13 (line in Coconut source)
from prelude.Control.Monad import mapM  #14 (line in Coconut source)
from prelude.Data.ByteString import readFile as _read_bytes  #15 (line in Coconut source)
from prelude.Data.Set import Set  #16 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import asIdentifier  #17 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import fromFilePath  #17 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import Identifier  #17 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import setVersion  #17 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import toFilePath  #17 (line in Coconut source)
from prelude.Hakyll.Core.Store import Found  #24 (line in Coconut source)
from prelude.Hakyll.Core.Store import get  #24 (line in Coconut source)
from prelude.Hakyll.Core.Store import set_  #24 (line in Coconut source)
from prelude.Hakyll.Core.Store import Store  #24 (line in Coconut source)
from prelude.Hakyll.Core.Util.File import getRecursiveContents  #25 (line in Coconut source)
from prelude.System.Directory import getModificationTime  #26 (line in Coconut source)
from prelude.System.FilePath import _coconut_op_U3c_U2f_U3e  #27 (line in Coconut source)


class ResourceInfo(_coconut.NamedTuple("ResourceInfo", [("resourceInfoModified", '_datetime.datetime'), ("resourceInfoMetadata", 'Maybe[Identifier]')])):  #30 (line in Coconut source)
    """
    data ResourceInfo = ResourceInfo {resourceInfoModified :: UTCTime, resourceInfoMetadata :: Maybe Identifier}
    -- when a file was changed, and the .metadata file that's beside it
    """  #37 (line in Coconut source)


    #: The files that there are, by their names
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('resourceInfoModified', 'resourceInfoMetadata')  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        resourceInfoModified: _datetime.datetime  #30 (line in Coconut source)
        resourceInfoMetadata: Maybe[Identifier]  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resourceInfoModified, resourceInfoMetadata,) = _coconut.data_field_getters(2)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resourceInfoModified', 'resourceInfoMetadata'))  #30 (line in Coconut source)

if TYPE_CHECKING:  #41 (line in Coconut source)
    Files = _coconut.TypeAliasType("Files", 'T.Mapping[Identifier, ResourceInfo]')  # type: _coconut.typing.TypeAlias  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    Files = _coconut_type_alias('Files', 'T.Mapping[Identifier, ResourceInfo]', _coconut.globals())  #41 (line in Coconut source)



class Provider(_coconut.NamedTuple("Provider", [("providerDirectory", 'str'), ("providerFiles", 'Files'), ("providerOldFiles", 'Files'), ("providerStore", 'Store')])):  #44 (line in Coconut source)
    """
    data Provider = Provider {
        providerDirectory :: FilePath,
        providerFiles :: Map Identifier ResourceInfo,
        providerOldFiles :: Map Identifier ResourceInfo,  -- from the last run
        providerStore :: Store
    }
    """  #57 (line in Coconut source)

    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('providerDirectory', 'providerFiles', 'providerOldFiles', 'providerStore')  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        providerDirectory: str  #44 (line in Coconut source)
        providerFiles: Files  #44 (line in Coconut source)
        providerOldFiles: Files  #44 (line in Coconut source)
        providerStore: Store  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (providerDirectory, providerFiles, providerOldFiles, providerStore,) = _coconut.data_field_getters(4)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)

    def __repr__(self) -> str:  #59 (line in Coconut source)
        return f"<Provider of {self.providerDirectory}>"  #59 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('providerDirectory', 'providerFiles', 'providerOldFiles', 'providerStore'))  #59 (line in Coconut source)

_OLD_FILES = ["Hakyll.Core.Provider.Internal.newProvider", "oldFiles"]  #62 (line in Coconut source)


@do  #65 (line in Coconut source)
async def newProvider(  #66 (line in Coconut source)
    store: Store,  #67 (line in Coconut source)
    ignore: _coconut.typing.Callable[[str], IO[bool]],  #68 (line in Coconut source)
    directory: str  #69 (line in Coconut source)
    ) -> IO[Provider]:  #70 (line in Coconut source)
    """
    newProvider :: Store -> (FilePath -> IO Bool) -> FilePath -> IO Provider
    """  #73 (line in Coconut source)
    paths = await getRecursiveContents(ignore, directory)  #74 (line in Coconut source)
    names = sorted(map(fromFilePath, paths))  #75 (line in Coconut source)
    infos = await mapM(_coconut_partial(_resource_info, directory, frozenset(names)), names)  #76 (line in Coconut source)
    files = dict(zip(names, infos))  #77 (line in Coconut source)
    current: Files = frozendict(  #78 (line in Coconut source)
        {name: _with_metadata_time(files, info) for name, info in files.items()})  #79 (line in Coconut source)
    old = await get(store, _OLD_FILES)  #81 (line in Coconut source)
    await set_(store, _OLD_FILES, current)  #82 (line in Coconut source)
    return pure(Provider(  #83 (line in Coconut source)
        directory, current, old.value if (isinstance)(old, Found) else frozendict(), store))  #84 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(newProvider)  #65 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def _with_metadata_time(files: Files, info: ResourceInfo) -> ResourceInfo:  #88 (line in Coconut source)
    if (isinstance)(info.resourceInfoMetadata, Just):  #92 (line in Coconut source)
        return _coconut_tail_call_of(info._replace)(resourceInfoModified=max(  #89 (line in Coconut source)
                info.resourceInfoModified,  #90 (line in Coconut source)
                files[info.resourceInfoMetadata.x].resourceInfoModified))  #91 (line in Coconut source)
    return info  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_metadata_time)  #88 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def _resource_info(  #96 (line in Coconut source)
    directory: str,  #97 (line in Coconut source)
    universe: Set[Identifier],  #98 (line in Coconut source)
    name: Identifier  #99 (line in Coconut source)
    ) -> IO[ResourceInfo]:  #100 (line in Coconut source)
    _coconut_where_metadata_0 = fromFilePath(toFilePath(name) + ".metadata")  #104 (line in Coconut source)


    return _coconut_tail_call_of(getModificationTime((_coconut_op_U3c_U2f_U3e)(directory, toFilePath(name))).__fmap__)(lambda time: ResourceInfo(  #101 (line in Coconut source)
        time, Just(_coconut_where_metadata_0) if _coconut_where_metadata_0 in universe else Nothing()))  #102 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resource_info)  #96 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def _lookup(files: Files, name: _coconut.typing.Union[Identifier, str]) -> _coconut.typing.Optional[ResourceInfo]:  #107 (line in Coconut source)
    return _coconut_tail_call_of(files.get)(setVersion(Nothing(), name))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lookup)  #107 (line in Coconut source)


def resourceList(provider: Provider) -> T.List[Identifier]:  #111 (line in Coconut source)
    """
    resourceList :: Provider -> [Identifier]
    """  #114 (line in Coconut source)
    return list(provider.providerFiles)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resourceList)  #111 (line in Coconut source)


def resourceExists(provider: Provider, name: _coconut.typing.Union[Identifier, str]) -> bool:  #118 (line in Coconut source)
    """
    resourceExists :: Provider -> Identifier -> Bool
    """  #121 (line in Coconut source)
    return _lookup(provider.providerFiles, name) is not None  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resourceExists)  #118 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def resourceFilePath(provider: Provider, name: _coconut.typing.Union[Identifier, str]) -> str:  #125 (line in Coconut source)
    """
    resourceFilePath :: Provider -> Identifier -> FilePath
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U2f_U3e))(provider.providerDirectory, toFilePath(name))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resourceFilePath)  #125 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def resourceString(provider: Provider, name: _coconut.typing.Union[Identifier, str]) -> IO[str]:  #132 (line in Coconut source)
    """
    resourceString :: Provider -> Identifier -> IO String
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(readFile)(resourceFilePath(provider, name))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resourceString)  #132 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def resourceLBS(provider: Provider, name: _coconut.typing.Union[Identifier, str]) -> IO[bytes]:  #139 (line in Coconut source)
    """
    resourceLBS :: Provider -> Identifier -> IO ByteString
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(_read_bytes)(resourceFilePath(provider, name))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resourceLBS)  #139 (line in Coconut source)


def resourceModified(provider: Provider, name: _coconut.typing.Union[Identifier, str]) -> bool:  #146 (line in Coconut source)
    """
    resourceModified :: Provider -> Identifier -> Bool
    -- since the last run
    """  #150 (line in Coconut source)
    new = _lookup(provider.providerFiles, name)  #151 (line in Coconut source)
    old = _lookup(provider.providerOldFiles, name)  #152 (line in Coconut source)
    if new is None:  #153 (line in Coconut source)
        return False  #154 (line in Coconut source)
    return (  #155 (line in Coconut source)
        old is None or new.resourceInfoModified > old.resourceInfoModified  #156 (line in Coconut source)
        or new.resourceInfoMetadata != old.resourceInfoMetadata)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resourceModified)  #146 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def resourceModificationTime(  #161 (line in Coconut source)
    provider: Provider,  #162 (line in Coconut source)
    name: _coconut.typing.Union[Identifier, str]  #163 (line in Coconut source)
    ) -> _datetime.datetime:  #164 (line in Coconut source)
    """
    resourceModificationTime :: Provider -> Identifier -> UTCTime
    """  #167 (line in Coconut source)
    info = _lookup(provider.providerFiles, name)  #168 (line in Coconut source)
    if info is not None:  #169 (line in Coconut source)
        return info.resourceInfoModified  #169 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #169 (line in Coconut source)
        f"Hakyll.Core.Provider.Internal.resourceModificationTime: resource {show(asIdentifier(name))} "  #170 (line in Coconut source)
        + "does not exist")  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resourceModificationTime)  #161 (line in Coconut source)


__all__ = [  #175 (line in Coconut source)
    "ResourceInfo",  #176 (line in Coconut source)
    "Files",  #177 (line in Coconut source)
    "Provider",  #178 (line in Coconut source)
    "newProvider",  #179 (line in Coconut source)
    "resourceList",  #180 (line in Coconut source)
    "resourceExists",  #181 (line in Coconut source)
    "resourceFilePath",  #182 (line in Coconut source)
    "resourceString",  #183 (line in Coconut source)
    "resourceLBS",  #184 (line in Coconut source)
    "resourceModified",  #185 (line in Coconut source)
    "resourceModificationTime"]  #186 (line in Coconut source)
