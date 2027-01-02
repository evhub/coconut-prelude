#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd4bfc837

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Language/LSP/Diagnostics.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.LSP.Diagnostics: the problems that a server has found in each
document, by their source, such as the program that found them. Clients are
always sent all of a document's at once.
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Nothing  #9 (line in Coconut source)
from prelude.base.types import maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #10 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Structures import Diagnostic  #11 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Structures import PublishDiagnosticsParams  #11 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Uri import NormalizedUri  #15 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Uri import fromNormalizedUri  #15 (line in Coconut source)

if TYPE_CHECKING:  #17 (line in Coconut source)
    DiagnosticsBySource = _coconut.TypeAliasType("DiagnosticsBySource", 'T.Mapping[Maybe[str], _coconut.typing.Sequence[Diagnostic]]')  # type: _coconut.typing.TypeAlias  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    DiagnosticsBySource = _coconut_type_alias('DiagnosticsBySource', 'T.Mapping[Maybe[str], _coconut.typing.Sequence[Diagnostic]]', _coconut.globals())  #17 (line in Coconut source)



class StoreItem(_coconut.NamedTuple("StoreItem", [("documentVersion", 'Maybe[int]'), ("diagnostics", 'DiagnosticsBySource')])):  #20 (line in Coconut source)
    """
    data StoreItem = StoreItem { documentVersion :: Maybe Int32, diagnostics :: DiagnosticsBySource }
    """  #23 (line in Coconut source)


    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('documentVersion', 'diagnostics')  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        documentVersion: Maybe[int]  #20 (line in Coconut source)
        diagnostics: DiagnosticsBySource  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (documentVersion, diagnostics,) = _coconut.data_field_getters(2)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('documentVersion', 'diagnostics'))  #20 (line in Coconut source)

if TYPE_CHECKING:  #26 (line in Coconut source)
    DiagnosticStore = _coconut.TypeAliasType("DiagnosticStore", 'T.Mapping[NormalizedUri, StoreItem]')  # type: _coconut.typing.TypeAlias  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    DiagnosticStore = _coconut_type_alias('DiagnosticStore', 'T.Mapping[NormalizedUri, StoreItem]', _coconut.globals())  #26 (line in Coconut source)



def _sorted(diagnostics: _coconut.typing.Iterable[Diagnostic]) -> T.Tuple[Diagnostic, ...]:  #29 (line in Coconut source)
    """By where they are, then the worst ones first."""  #30 (line in Coconut source)
    return tuple(sorted(diagnostics, key=_place))  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted)  #29 (line in Coconut source)


def _place(d: Diagnostic) -> T.Any:  #34 (line in Coconut source)
    """What sorts a diagnostic: numbers go before other codes, and nothing before anything."""  #35 (line in Coconut source)
    return (  #36 (line in Coconut source)
        d.range_,  #37 (line in Coconut source)
        maybe(0, int, d.severity),  #38 (line in Coconut source)
        maybe((0, 0), lambda code: (2, code) if (_coconut.isinstance)(code, str) else (1, code), d.code),  #39 (line in Coconut source)
        fromMaybe("", d.source),  #40 (line in Coconut source)
        d.message)  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_place)  #34 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def partitionBySource(diagnostics: _coconut.typing.Iterable[Diagnostic]) -> DiagnosticsBySource:  #45 (line in Coconut source)
    """
    partitionBySource :: [Diagnostic] -> DiagnosticsBySource
    """  #48 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({  #49 (line in Coconut source)
            source: _sorted(found)  #51 (line in Coconut source)
            for source, found in collectby(((lambda _coconut_obj: _coconut_obj.source) if TYPE_CHECKING else _coconut.operator.attrgetter("source")), diagnostics).items()})  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionBySource)  #45 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def flushBySource(store: DiagnosticStore, source: Maybe[str]) -> DiagnosticStore:  #57 (line in Coconut source)
    """
    flushBySource :: DiagnosticStore -> Maybe Text -> DiagnosticStore
    -- without what came from a source, in any document
    """  #61 (line in Coconut source)
    if (isinstance)(source, Nothing):  #62 (line in Coconut source)
        return store  #62 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)(  #62 (line in Coconut source)
        {uri: _without(source, item) for uri, item in store.items()})  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flushBySource)  #57 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def _without(source: Maybe[str], item: StoreItem) -> StoreItem:  #67 (line in Coconut source)
    return _coconut_tail_call_of(item._replace)(  #68 (line in Coconut source)
        diagnostics=frozendict(  #69 (line in Coconut source)
            {key: found for key, found in item.diagnostics.items() if key != source}))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without)  #67 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def flushBySourceAndUri(  #75 (line in Coconut source)
    store: DiagnosticStore,  #76 (line in Coconut source)
    source: Maybe[str],  #77 (line in Coconut source)
    uri: NormalizedUri  #78 (line in Coconut source)
    ) -> DiagnosticStore:  #79 (line in Coconut source)
    """
    flushBySourceAndUri :: DiagnosticStore -> Maybe Text -> NormalizedUri -> DiagnosticStore
    """  #82 (line in Coconut source)
    if uri in store:  #83 (line in Coconut source)
        return _coconut_tail_call_of(frozendict)({**store, uri: _without(source, store[uri])})  #83 (line in Coconut source)
    return store  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flushBySourceAndUri)  #75 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def updateDiagnostics(  #86 (line in Coconut source)
    store: DiagnosticStore,  #87 (line in Coconut source)
    uri: NormalizedUri,  #88 (line in Coconut source)
    version: Maybe[int],  #89 (line in Coconut source)
    found: DiagnosticsBySource  #90 (line in Coconut source)
    ) -> DiagnosticStore:  #91 (line in Coconut source)
    """
    updateDiagnostics :: DiagnosticStore -> NormalizedUri -> Maybe Int32 -> DiagnosticsBySource -> DiagnosticStore
    -- replaces what the same sources found before, and everything that was found in another version
    """  #95 (line in Coconut source)
    _coconut_where_old_0 = store.get(uri)  #97 (line in Coconut source)
    _coconut_where_kept_0 = (  #98 (line in Coconut source)
        _coconut_where_old_0.diagnostics  #99 (line in Coconut source)
        if _coconut_where_old_0 is not None and _coconut_where_old_0.documentVersion == version  #100 (line in Coconut source)
        else _coconut_frozendict())  #101 (line in Coconut source)


    return _coconut_tail_call_of(frozendict)({**store, uri: StoreItem(version, frozendict({**_coconut_where_kept_0, **found}))})  #96 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateDiagnostics)  #86 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def getDiagnosticParamsFor(  #105 (line in Coconut source)
    most: int,  #106 (line in Coconut source)
    store: DiagnosticStore,  #107 (line in Coconut source)
    uri: NormalizedUri  #108 (line in Coconut source)
    ) -> Maybe[PublishDiagnosticsParams]:  #109 (line in Coconut source)
    """
    getDiagnosticParamsFor :: Int -> DiagnosticStore -> NormalizedUri -> Maybe PublishDiagnosticsParams
    """  #112 (line in Coconut source)
    if uri in store:  #119 (line in Coconut source)
        return _coconut_tail_call_of(Just)(  #113 (line in Coconut source)
            PublishDiagnosticsParams(  #114 (line in Coconut source)
                fromNormalizedUri(uri),  #115 (line in Coconut source)
                _sorted(flatten(store[uri].diagnostics.values()))[:most],  #116 (line in Coconut source)
                store[uri].documentVersion))  #117 (line in Coconut source)
    return nothing  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getDiagnosticParamsFor)  #105 (line in Coconut source)


__all__ = [  #122 (line in Coconut source)
    "DiagnosticsBySource",  #123 (line in Coconut source)
    "DiagnosticStore",  #124 (line in Coconut source)
    "flushBySource",  #125 (line in Coconut source)
    "flushBySourceAndUri",  #126 (line in Coconut source)
    "getDiagnosticParamsFor",  #127 (line in Coconut source)
    "partitionBySource",  #128 (line in Coconut source)
    "StoreItem",  #129 (line in Coconut source)
    "updateDiagnostics"]  #130 (line in Coconut source)
