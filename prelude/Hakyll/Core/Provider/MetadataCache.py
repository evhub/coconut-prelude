#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x711e50d4

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Hakyll/Core/Provider/MetadataCache.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hakyll.Core.Provider.MetadataCache (the hakyll package): metadata, which is
read once for each time that a file changes.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #12 (line in Coconut source)
from prelude.Control.Monad import unless  #13 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import asIdentifier  #14 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import Identifier  #14 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import toFilePath  #14 (line in Coconut source)
from prelude.Hakyll.Core.Metadata import Metadata  #15 (line in Coconut source)
from prelude.Hakyll.Core.Provider.Internal import Provider  #16 (line in Coconut source)
from prelude.Hakyll.Core.Provider.Internal import resourceExists  #16 (line in Coconut source)
from prelude.Hakyll.Core.Provider.Internal import resourceString  #16 (line in Coconut source)
from prelude.Hakyll.Core.Provider.Metadata import loadMetadata  #21 (line in Coconut source)
from prelude.Hakyll.Core.Store import delete  #22 (line in Coconut source)
from prelude.Hakyll.Core.Store import get  #22 (line in Coconut source)
from prelude.Hakyll.Core.Store import isMember  #22 (line in Coconut source)
from prelude.Hakyll.Core.Store import set_  #22 (line in Coconut source)
from prelude.Hakyll.Core.Store import toMaybe  #22 (line in Coconut source)


def _key(name: _coconut.typing.Union[Identifier, str], what: str) -> T.List[str]:  #25 (line in Coconut source)
    return ["Hakyll.Core.Resource.Provider.MetadataCache", toFilePath(name), what]  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key)  #25 (line in Coconut source)


@do  #30 (line in Coconut source)
async def resourceMetadata(provider: Provider, name: _coconut.typing.Union[Identifier, str]) -> IO[Metadata]:  #31 (line in Coconut source)
    """
    resourceMetadata :: Provider -> Identifier -> IO Metadata
    -- which is empty if there's no such file
    """  #35 (line in Coconut source)
    if not resourceExists(provider, name):  #36 (line in Coconut source)
        return pure(frozendict())  #37 (line in Coconut source)
    await _load(provider, name)  #38 (line in Coconut source)
    metadata = await resourceLookupMetadataCache(provider, name)  #39 (line in Coconut source)
    return pure(fromMaybe(frozendict(), metadata))  #40 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(resourceMetadata)  #30 (line in Coconut source)


@do  #43 (line in Coconut source)
async def resourceBody(provider: Provider, name: _coconut.typing.Union[Identifier, str]) -> IO[str]:  #44 (line in Coconut source)
    """
    resourceBody :: Provider -> Identifier -> IO String
    -- what's in a file after its metadata
    """  #48 (line in Coconut source)
    await _load(provider, name)  #49 (line in Coconut source)
    body = await get(provider.providerStore, _key(name, "body"))  #50 (line in Coconut source)
    _coconut_case_match_to_0 = toMaybe(body)  #51 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #52 (line in Coconut source)
    if TYPE_CHECKING:  #52 (line in Coconut source)
        _coconut_match_set_name_text = _coconut_sentinel  #52 (line in Coconut source)
        text = _coconut_sentinel  #52 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #52 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #52 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #52 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #52 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_1, Just):  #52 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #52 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #52 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_2[0]  #52 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #52 (line in Coconut source)
    if _coconut_case_match_check_0:  #52 (line in Coconut source)
        text = _coconut_match_set_name_text  #52 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #52 (line in Coconut source)
        return pure(text)  #53 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #54 (line in Coconut source)
        return resourceString(provider, name)  #55 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(resourceBody)  #43 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def resourceLookupMetadataCache(  #58 (line in Coconut source)
    provider: Provider,  #59 (line in Coconut source)
    name: _coconut.typing.Union[Identifier, str]  #60 (line in Coconut source)
    ) -> IO[Maybe[Metadata]]:  #61 (line in Coconut source)
    """
    resourceLookupMetadataCache :: Provider -> Identifier -> IO (Maybe Metadata)
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(get(provider.providerStore, _key(name, "metadata")).__fmap__)(toMaybe)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resourceLookupMetadataCache)  #58 (line in Coconut source)


@do  #68 (line in Coconut source)
async def resourceInvalidateMetadataCache(  #69 (line in Coconut source)
    provider: Provider,  #70 (line in Coconut source)
    name: _coconut.typing.Union[Identifier, str]  #71 (line in Coconut source)
    ) -> IO[Unit]:  #72 (line in Coconut source)
    """
    resourceInvalidateMetadataCache :: Provider -> Identifier -> IO ()
    """  #75 (line in Coconut source)
    await delete(provider.providerStore, _key(name, "metadata"))  #76 (line in Coconut source)
    return delete(provider.providerStore, _key(name, "body"))  #77 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(resourceInvalidateMetadataCache)  #68 (line in Coconut source)


@do  #80 (line in Coconut source)
async def _load(provider: Provider, name: _coconut.typing.Union[Identifier, str]) -> IO[Unit]:  #81 (line in Coconut source)
    is_there = await isMember(provider.providerStore, _key(name, "metadata"))  #82 (line in Coconut source)
    return unless(is_there, _reload(provider, name))  #83 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_load)  #80 (line in Coconut source)


@do  #86 (line in Coconut source)
async def _reload(provider: Provider, name: _coconut.typing.Union[Identifier, str]) -> IO[Unit]:  #87 (line in Coconut source)
    metadata, body = await loadMetadata(provider, asIdentifier(name))  #88 (line in Coconut source)
    # (the metadata is last, since that it's there says that both are)
    await set_(provider.providerStore, _key(name, "body"), body)  #90 (line in Coconut source)
    return set_(provider.providerStore, _key(name, "metadata"), metadata)  #91 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reload)  #86 (line in Coconut source)


__all__ = [  #94 (line in Coconut source)
    "resourceMetadata",  #95 (line in Coconut source)
    "resourceBody",  #96 (line in Coconut source)
    "resourceLookupMetadataCache",  #97 (line in Coconut source)
    "resourceInvalidateMetadataCache"]  #98 (line in Coconut source)
