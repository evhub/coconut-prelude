#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3576a7f6

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Hakyll/Core/Compiler/Require.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hakyll.Core.Compiler.Require (the hakyll package): loading other items, which
waits until they've been made.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import fail  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.show import show  #11 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.Control.Monad import mapM  #13 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import asCompiler  #14 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import Compiler  #14 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import compilerAsk  #14 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import CompilerRequire  #14 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import compilerResult  #14 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import compilerTellDependencies  #14 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import compilerUnsafeIO  #14 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import Snapshot  #14 (line in Coconut source)
from prelude.Hakyll.Core.Dependencies import contentDependency  #24 (line in Coconut source)
from prelude.Hakyll.Core.Dependencies import IdentifierDependency  #24 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import asIdentifier  #25 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import Identifier  #25 (line in Coconut source)
from prelude.Hakyll.Core.Identifier.Pattern import AnyPattern  #26 (line in Coconut source)
from prelude.Hakyll.Core.Identifier.Pattern import asPattern  #26 (line in Coconut source)
from prelude.Hakyll.Core.Item import Item  #27 (line in Coconut source)
from prelude.Hakyll.Core.Store import Found  #28 (line in Coconut source)
from prelude.Hakyll.Core.Store import get  #28 (line in Coconut source)
from prelude.Hakyll.Core.Store import NotFound  #28 (line in Coconut source)
from prelude.Hakyll.Core.Store import set_  #28 (line in Coconut source)
from prelude.Hakyll.Core.Store import Store  #28 (line in Coconut source)
from prelude.Hakyll.Core.Store import WrongType  #28 (line in Coconut source)
from prelude.typevars import TypeForm  #29 (line in Coconut source)


_FINAL = "_final"  #32 (line in Coconut source)


def _key(name: Identifier, snapshot: Snapshot) -> T.List[str]:  #35 (line in Coconut source)
    return ["Hakyll.Core.Compiler.Require", show(name), snapshot]  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key)  #35 (line in Coconut source)


@_coconut_tco  #40 (line in Coconut source)
def save(store: Store, item: Item[T.Any]) -> IO[Unit]:  #40 (line in Coconut source)
    """
    save :: Binary a => Store -> Item a -> IO ()
    """  #43 (line in Coconut source)
    return _coconut_tail_call_of(saveSnapshot)(store, _FINAL, item)  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(save)  #40 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def saveSnapshot(store: Store, snapshot: Snapshot, item: Item[T.Any]) -> IO[Unit]:  #47 (line in Coconut source)
    """
    saveSnapshot :: Binary a => Store -> Snapshot -> Item a -> IO ()
    """  #50 (line in Coconut source)
    return _coconut_tail_call_of(set_)(store, _key(item.itemIdentifier, snapshot), item.itemBody)  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(saveSnapshot)  #47 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #54 (line in Coconut source)

@_coconut_tco  #59 (line in Coconut source)
def load(name: _coconut.typing.Union[Identifier, str], tp: TypeForm[_coconut_typevar_A_0]=T.Any) -> Compiler[Item[_coconut_typevar_A_0]]:  #54 (line in Coconut source)
    """
    load :: Binary a => Identifier -> Compiler (Item a)
    -- another item. If it's given the type that the item's body should have,
    --  it fails if that isn't what it is
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of(loadSnapshot)(name, _FINAL, tp)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(load)  #54 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #63 (line in Coconut source)

@_coconut_tco  #71 (line in Coconut source)
def loadSnapshot(  #63 (line in Coconut source)
    name: _coconut.typing.Union[Identifier, str],  #64 (line in Coconut source)
    snapshot: Snapshot,  #65 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_1]=T.Any  #66 (line in Coconut source)
    ) -> Compiler[Item[_coconut_typevar_A_1]]:  #67 (line in Coconut source)
    """
    loadSnapshot :: Binary a => Identifier -> Snapshot -> Compiler (Item a)
    -- what another item was when it called saveSnapshot
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(_load_all([asIdentifier(name),], snapshot, tp).__fmap__)(_coconut.operator.itemgetter((0)))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadSnapshot)  #63 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #75 (line in Coconut source)

@_coconut_tco  #78 (line in Coconut source)
def loadBody(name: _coconut.typing.Union[Identifier, str], tp: TypeForm[_coconut_typevar_A_2]=T.Any) -> Compiler[_coconut_typevar_A_2]:  #75 (line in Coconut source)
    """
    loadBody :: Binary a => Identifier -> Compiler a
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(loadSnapshotBody)(name, _FINAL, tp)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadBody)  #75 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #82 (line in Coconut source)

@_coconut_tco  #89 (line in Coconut source)
def loadSnapshotBody(  #82 (line in Coconut source)
    name: _coconut.typing.Union[Identifier, str],  #83 (line in Coconut source)
    snapshot: Snapshot,  #84 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_3]=T.Any  #85 (line in Coconut source)
    ) -> Compiler[_coconut_typevar_A_3]:  #86 (line in Coconut source)
    """
    loadSnapshotBody :: Binary a => Identifier -> Snapshot -> Compiler a
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(loadSnapshot(name, snapshot, tp).__fmap__)(((lambda _coconut_obj: _coconut_obj.itemBody) if TYPE_CHECKING else _coconut.operator.attrgetter("itemBody")))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadSnapshotBody)  #82 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #93 (line in Coconut source)

@_coconut_tco  #100 (line in Coconut source)
def loadAll(  #93 (line in Coconut source)
    pattern: AnyPattern,  #94 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_4]=T.Any  #95 (line in Coconut source)
    ) -> Compiler[T.List[Item[_coconut_typevar_A_4]]]:  #96 (line in Coconut source)
    """
    loadAll :: Binary a => Pattern -> Compiler [Item a]
    -- every item that matches a pattern
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(loadAllSnapshots)(pattern, _FINAL, tp)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadAll)  #93 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #104 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def loadAllSnapshots(  #104 (line in Coconut source)
    pattern: AnyPattern,  #105 (line in Coconut source)
    snapshot: Snapshot,  #106 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_5]=T.Any  #107 (line in Coconut source)
    ) -> Compiler[T.List[Item[_coconut_typevar_A_5]]]:  #108 (line in Coconut source)
    """
    loadAllSnapshots :: Binary a => Pattern -> Snapshot -> Compiler [Item a]
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(Compiler.__getMatches__(asPattern(pattern)).__bind__)(  #112 (line in Coconut source)
        lambda names: _load_all(names, snapshot, tp))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadAllSnapshots)  #104 (line in Coconut source)


@do  #117 (line in Coconut source)
@_coconut_lazy_annotated  #118 (line in Coconut source)
async def _load_all(  #118 (line in Coconut source)
    names: _coconut.typing.Sequence[Identifier],  #119 (line in Coconut source)
    snapshot: Snapshot,  #120 (line in Coconut source)
    tp: T.Any  #121 (line in Coconut source)
    ) -> Compiler[T.List[Item[T.Any]]]:  #122 (line in Coconut source)
    read = await compilerAsk  #123 (line in Coconut source)
    missing = [name for name in names if name not in read.compilerUniverse]  #124 (line in Coconut source)
    if missing:  #125 (line in Coconut source)
        return fail(_not_found(missing[0], snapshot))  #126 (line in Coconut source)
    await compilerTellDependencies(  #127 (line in Coconut source)
        [contentDependency(IdentifierDependency(name)) for name in names])  #128 (line in Coconut source)

    @do  #131 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Identifier": lambda: not TYPE_CHECKING and Identifier, "Compiler": lambda: not TYPE_CHECKING and Compiler, "Item": lambda: not TYPE_CHECKING and Item, "T": lambda: not TYPE_CHECKING and T})  #132 (line in Coconut source)
    async def loaded(name: Identifier) -> Compiler[Item[T.Any]]:  #132 (line in Coconut source)
        result = await compilerUnsafeIO(  #133 (line in Coconut source)
            get(read.compilerStore, _key(name, snapshot), tp))  #134 (line in Coconut source)
        _coconut_case_match_to_0 = result  #136 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #137 (line in Coconut source)
        if TYPE_CHECKING:  #137 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #137 (line in Coconut source)
            _coconut_match_set_name_body = _coconut.unmatched  #137 (line in Coconut source)
            body = _coconut.unmatched  #137 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Found if TYPE_CHECKING or _coconut_type(Found) is _coconut_type else _coconut_checkable(Found)):  #137 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Found, 'Found', 1)  # type: _coconut_matched_fields  #137 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #137 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_match_temp_0[0]  #137 (line in Coconut source)
                _coconut_case_match_check_0 = True  #137 (line in Coconut source)
        if _coconut_case_match_check_0:  #137 (line in Coconut source)
            body = _coconut_match_set_name_body  #137 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #137 (line in Coconut source)
            return pure(Item(name, body))  #138 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #139 (line in Coconut source)
            if TYPE_CHECKING:  #139 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #139 (line in Coconut source)
                _coconut_match_set_name_expected = _coconut.unmatched  #139 (line in Coconut source)
                _coconut_match_set_name_actual = _coconut.unmatched  #139 (line in Coconut source)
                expected = _coconut.unmatched  #139 (line in Coconut source)
                actual = _coconut.unmatched  #139 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, WrongType if TYPE_CHECKING or _coconut_type(WrongType) is _coconut_type else _coconut_checkable(WrongType)):  #139 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, WrongType, 'WrongType', 2)  # type: _coconut_matched_fields  #139 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #139 (line in Coconut source)
                    _coconut_match_set_name_expected = _coconut_match_temp_1[0]  #139 (line in Coconut source)
                    _coconut_match_set_name_actual = _coconut_match_temp_1[1]  #139 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #139 (line in Coconut source)
            if _coconut_case_match_check_0:  #139 (line in Coconut source)
                expected = _coconut_match_set_name_expected  #139 (line in Coconut source)
                actual = _coconut_match_set_name_actual  #139 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #139 (line in Coconut source)
                return fail(  #140 (line in Coconut source)
                    f"Hakyll.Core.Compiler.Require.load: {show(name)} (snapshot {snapshot}) was found in the cache, "  #141 (line in Coconut source)
                    + f"but does not have the right type: expected {_named(expected)} but got {_named(actual)}")  #142 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #144 (line in Coconut source)
            if TYPE_CHECKING:  #144 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #144 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, NotFound if TYPE_CHECKING or _coconut_type(NotFound) is _coconut_type else _coconut_checkable(NotFound)):  #144 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, NotFound, 'NotFound', 0)  # type: _coconut_matched_fields  #144 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #144 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #144 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #144 (line in Coconut source)
                return fail(_not_found(name, snapshot))  #145 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #136 (line in Coconut source)
            if TYPE_CHECKING:  #136 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #136 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Found, 1)[0] or Found) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(WrongType, 2)[0] or WrongType) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(NotFound, 0)[0] or NotFound):  #136 (line in Coconut source)
                    _coconut.match_already_handled()  #136 (line in Coconut source)
                else:  #136 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #136 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #136 (line in Coconut source)
                assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(Found, 1)[0] or Found, _coconut.unhandled_data_type(WrongType, 2)[0] or WrongType, _coconut.unhandled_data_type(NotFound, 0)[0] or NotFound))  #136 (line in Coconut source)


    return compilerResult(CompilerRequire(  #147 (line in Coconut source)
        [(name, snapshot) for name in names],  #148 (line in Coconut source)
        asCompiler(fmap(list, mapM(loaded, names)))))  #149 (line in Coconut source)



def _named(tp: T.Any) -> str:  #153 (line in Coconut source)
    return tp.__name__ if (_coconut.isinstance)(tp, type) else str(tp)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_named)  #153 (line in Coconut source)


def _not_found(name: Identifier, snapshot: Snapshot) -> str:  #156 (line in Coconut source)
    return (f"Hakyll.Core.Compiler.Require.load: {show(name)} (snapshot {snapshot}) was not found in the cache, "  #157 (line in Coconut source)
        + "the cache might be corrupted or the item you are referring to might not exist")  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_found)  #156 (line in Coconut source)


__all__ = [  #162 (line in Coconut source)
    "save",  #163 (line in Coconut source)
    "saveSnapshot",  #164 (line in Coconut source)
    "load",  #165 (line in Coconut source)
    "loadSnapshot",  #166 (line in Coconut source)
    "loadBody",  #167 (line in Coconut source)
    "loadSnapshotBody",  #168 (line in Coconut source)
    "loadAll",  #169 (line in Coconut source)
    "loadAllSnapshots"]  #170 (line in Coconut source)
