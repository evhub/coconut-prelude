#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x73e5a697

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Hakyll/Core/Compiler/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hakyll.Core.Compiler (the hakyll package): how an item of a site is made.

    compile_(
        getResourceBody
        >>>= loadAndApplyTemplate$("templates/post.html", defaultContext)
        >>>= relativizeUrls
    )

    @do
    async def archive() -> Compiler[Item[str]]:
        posts = await (loadAll("posts/*") >>>= recentFirst)
        context = listField("posts", postContext, pure(posts)) <> defaultContext
        return makeItem("") >>>= loadAndApplyTemplate$("templates/archive.html", context)

An item is made again if a file or an item that it was made from has changed.
A Compiler that uses something else has to say so: see unsafeCompiler.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #20 (line in Coconut source)

from prelude.base.classes import pure  #22 (line in Coconut source)
from prelude.base.classes import seqM  #22 (line in Coconut source)
from prelude.base.do_notation import do  #23 (line in Coconut source)
from prelude.base.io import IO  #24 (line in Coconut source)
from prelude.base.show import show  #25 (line in Coconut source)
from prelude.base.types import either  #26 (line in Coconut source)
from prelude.base.types import Maybe  #26 (line in Coconut source)
from prelude.base.types import Unit  #26 (line in Coconut source)
from prelude.Control.Monad import when  #27 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import asCompiler  #28 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import CompilationFailure  #28 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import CompilationNoResult  #28 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import Compiler  #28 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import compilerAsk  #28 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import CompilerDone  #28 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import CompilerError  #28 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import CompilerErrors  #28 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import compilerNoResult  #28 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import compilerResult  #28 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import CompilerSnapshot  #28 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import compilerTellCacheHits  #28 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import compilerTellDependencies  #28 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import compilerThrow  #28 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import compilerTry  #28 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import compilerUnsafeIO  #28 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import CompilerWrite  #28 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import Snapshot  #28 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Require import load  #48 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Require import loadAll  #48 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Require import loadAllSnapshots  #48 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Require import loadBody  #48 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Require import loadSnapshot  #48 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Require import loadSnapshotBody  #48 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Require import saveSnapshot as _save_snapshot  #56 (line in Coconut source)
from prelude.Hakyll.Core.Dependencies import AlwaysOutOfDate  #57 (line in Coconut source)
from prelude.Hakyll.Core.Dependencies import IdentifierDependency  #57 (line in Coconut source)
from prelude.Hakyll.Core.Dependencies import metadataDependency  #57 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import asIdentifier  #62 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import Identifier  #62 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import toFilePath  #62 (line in Coconut source)
from prelude.Hakyll.Core.Item import Item  #63 (line in Coconut source)
from prelude.Hakyll.Core.Logger import debug  #64 (line in Coconut source)
from prelude.Hakyll.Core.Provider import Provider  #65 (line in Coconut source)
from prelude.Hakyll.Core.Provider import resourceBody  #65 (line in Coconut source)
from prelude.Hakyll.Core.Provider import resourceExists  #65 (line in Coconut source)
from prelude.Hakyll.Core.Provider import resourceFilePath  #65 (line in Coconut source)
from prelude.Hakyll.Core.Provider import resourceLBS  #65 (line in Coconut source)
from prelude.Hakyll.Core.Provider import resourceModified  #65 (line in Coconut source)
from prelude.Hakyll.Core.Provider import resourceString  #65 (line in Coconut source)
from prelude.Hakyll.Core.Routes import runRoutes  #74 (line in Coconut source)
from prelude.Hakyll.Core.Store import Found  #75 (line in Coconut source)
from prelude.Hakyll.Core.Store import get  #75 (line in Coconut source)
from prelude.Hakyll.Core.Store import NotFound  #75 (line in Coconut source)
from prelude.Hakyll.Core.Store import set_  #75 (line in Coconut source)
from prelude.Hakyll.Core.Store import WrongType  #75 (line in Coconut source)
from prelude.System.FilePath import takeExtension  #76 (line in Coconut source)

#: getUnderlying :: Compiler Identifier
#: -- the name of the item that's being made
getUnderlying: Compiler[Identifier] = compilerAsk.__fmap__(((lambda _coconut_obj: _coconut_obj.compilerUnderlying) if TYPE_CHECKING else _coconut.operator.attrgetter("compilerUnderlying")))  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)

#: getUnderlyingExtension :: Compiler String
getUnderlyingExtension: Compiler[str] = getUnderlying.__fmap__(  #83 (line in Coconut source)
    lambda name: takeExtension(toFilePath(name)))  #84 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #88 (line in Coconut source)

@_coconut_tco  #92 (line in Coconut source)
def makeItem(body: _coconut_typevar_A_0) -> Compiler[Item[_coconut_typevar_A_0]]:  #88 (line in Coconut source)
    """
    makeItem :: a -> Compiler (Item a)
    -- with the name of the item that's being made
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(getUnderlying.__fmap__)(lambda name: Item(name, body))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeItem)  #88 (line in Coconut source)


@do  #96 (line in Coconut source)
@_coconut_lazy_annotated  #97 (line in Coconut source)
async def getRoute(name: _coconut.typing.Union[Identifier, str]) -> Compiler[Maybe[str]]:  #97 (line in Coconut source)
    """
    getRoute :: Identifier -> Compiler (Maybe FilePath)
    -- which file in the site an item goes to
    """  #101 (line in Coconut source)
    read = await compilerAsk  #102 (line in Coconut source)
    path, used_metadata = await compilerUnsafeIO(  #103 (line in Coconut source)
        runRoutes(read.compilerRoutes, read.compilerProvider, name))  #104 (line in Coconut source)
    await when(used_metadata, compilerTellDependencies(  #106 (line in Coconut source)
        [metadataDependency(IdentifierDependency(asIdentifier(name))),]))  #107 (line in Coconut source)
    return pure(path)  #109 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #113 (line in Coconut source)

@do  #112 (line in Coconut source)
@_coconut_lazy_annotated  #113 (line in Coconut source)
async def _resource(reader: _coconut.typing.Callable[[Provider, Identifier], IO[_coconut_typevar_A_1]]) -> Compiler[Item[_coconut_typevar_A_1]]:  #113 (line in Coconut source)
    read = await compilerAsk  #114 (line in Coconut source)
    name = read.compilerUnderlying  #115 (line in Coconut source)
    if not resourceExists(read.compilerProvider, name):  #116 (line in Coconut source)
        return compilerThrow([  #117 (line in Coconut source)
            f"Hakyll.Core.Compiler.getResourceWith: resource {show(toFilePath(name))} not found",])  #118 (line in Coconut source)
    body = await compilerUnsafeIO(reader(read.compilerProvider, name))  #120 (line in Coconut source)
    return pure(Item(name, body))  #121 (line in Coconut source)


#: getResourceBody :: Compiler (Item String)
#: -- the file with the item's name, without its metadata

getResourceBody: Compiler[Item[str]] = _resource(resourceBody)  #126 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #126 (line in Coconut source)

#: getResourceString :: Compiler (Item String)
#: -- all of it
getResourceString: Compiler[Item[str]] = _resource(resourceString)  #130 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #130 (line in Coconut source)

#: getResourceLBS :: Compiler (Item ByteString)
getResourceLBS: Compiler[Item[bytes]] = _resource(resourceLBS)  #133 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #133 (line in Coconut source)

#: getResourceFilePath :: Compiler FilePath
getResourceFilePath: Compiler[str] = compilerAsk.__fmap__(  #136 (line in Coconut source)
    lambda read: resourceFilePath(read.compilerProvider, read.compilerUnderlying))  #137 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #136 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #142 (line in Coconut source)

@do  #141 (line in Coconut source)
@_coconut_lazy_annotated  #142 (line in Coconut source)
async def saveSnapshot(snapshot: Snapshot, item: Item[_coconut_typevar_A_2]) -> Compiler[Item[_coconut_typevar_A_2]]:  #142 (line in Coconut source)
    """
    saveSnapshot :: Binary a => Snapshot -> Item a -> Compiler (Item a)
    -- what the item is so far, for others to load with loadSnapshot
    """  #146 (line in Coconut source)
    read = await compilerAsk  #147 (line in Coconut source)
    await compilerUnsafeIO(  #148 (line in Coconut source)
        (seqM)(  #150 (line in Coconut source)
        debug(read.compilerLogger, f"Storing snapshot: {snapshot}"),  #149 (line in Coconut source)
        _save_snapshot(read.compilerStore, snapshot, item)))  #150 (line in Coconut source)
    return compilerResult(CompilerSnapshot(snapshot, Compiler.__pure__(item)))  #152 (line in Coconut source)



_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #156 (line in Coconut source)

@do  #155 (line in Coconut source)
@_coconut_lazy_annotated  #156 (line in Coconut source)
async def cached(name: str, compiler: Compiler[_coconut_typevar_A_3]) -> Compiler[_coconut_typevar_A_3]:  #156 (line in Coconut source)
    """
    cached :: Binary a => String -> Compiler a -> Compiler a
    -- what it was the last time, if the file with the item's name hasn't
    --  changed. That's all that it can depend on. The name has to be a
    --  different one for each compiler
    """  #162 (line in Coconut source)
    read = await compilerAsk  #163 (line in Coconut source)
    underlying = read.compilerUnderlying  #164 (line in Coconut source)
    if not resourceExists(read.compilerProvider, underlying):  #165 (line in Coconut source)
        return compilerThrow([  #166 (line in Coconut source)
            "Hakyll.Core.Compiler.cached: You are trying to (perhaps indirectly) use `cached` on a non-existing "  #167 (line in Coconut source)
            + f"resource: there is no file backing {show(underlying)}",])  #168 (line in Coconut source)
    key = [name, show(underlying)]  #170 (line in Coconut source)
    remade = asCompiler(compiler).__bind__(  #171 (line in Coconut source)
        lambda x: compilerUnsafeIO(set_(read.compilerStore, key, x)).__fmap__(lambda _: x))  #172 (line in Coconut source)
    if resourceModified(read.compilerProvider, underlying):  #174 (line in Coconut source)
        return remade  #175 (line in Coconut source)
    result = await compilerUnsafeIO(get(read.compilerStore, key))  #176 (line in Coconut source)
    _coconut_case_match_to_0 = result  #177 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #178 (line in Coconut source)
    if TYPE_CHECKING:  #178 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #178 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #178 (line in Coconut source)
        x = _coconut.unmatched  #178 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Found if TYPE_CHECKING or _coconut_type(Found) is _coconut_type else _coconut_checkable(Found)):  #178 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Found, 'Found', 1)  # type: _coconut_matched_fields  #178 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #178 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #178 (line in Coconut source)
            _coconut_case_match_check_0 = True  #178 (line in Coconut source)
    if _coconut_case_match_check_0:  #178 (line in Coconut source)
        x = _coconut_match_set_name_x  #178 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #178 (line in Coconut source)
        return compilerTellCacheHits(1).__fmap__(lambda _: x)  #179 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #180 (line in Coconut source)
        if TYPE_CHECKING:  #180 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #180 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, NotFound if TYPE_CHECKING or _coconut_type(NotFound) is _coconut_type else _coconut_checkable(NotFound)):  #180 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, NotFound, 'NotFound', 0)  # type: _coconut_matched_fields  #180 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #180 (line in Coconut source)
                _coconut_case_match_check_0 = True  #180 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #180 (line in Coconut source)
            return remade  #181 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #182 (line in Coconut source)
        if TYPE_CHECKING:  #182 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #182 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, WrongType if TYPE_CHECKING or _coconut_type(WrongType) is _coconut_type else _coconut_checkable(WrongType)):  #182 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, WrongType, 'WrongType', 2)  # type: _coconut_matched_fields  #182 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #182 (line in Coconut source)
                _coconut_case_match_check_0 = True  #182 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #182 (line in Coconut source)
            return remade  #183 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #177 (line in Coconut source)
        if TYPE_CHECKING:  #177 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #177 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Found, 1)[0] or Found) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(NotFound, 0)[0] or NotFound) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(WrongType, 2)[0] or WrongType):  #177 (line in Coconut source)
                _coconut.match_already_handled()  #177 (line in Coconut source)
            else:  #177 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #177 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #177 (line in Coconut source)
            assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(Found, 1)[0] or Found, _coconut.unhandled_data_type(NotFound, 0)[0] or NotFound, _coconut.unhandled_data_type(WrongType, 2)[0] or WrongType))  #177 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #186 (line in Coconut source)

@_coconut_tco  #191 (line in Coconut source)
def unsafeCompiler(io: IO[_coconut_typevar_A_4]) -> Compiler[_coconut_typevar_A_4]:  #186 (line in Coconut source)
    """
    unsafeCompiler :: IO a -> Compiler a
    -- with an effect. If that's to read something that could change, the item
    --  isn't made again when it does: see recompilingUnsafeCompiler
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(compilerUnsafeIO)(io)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeCompiler)  #186 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #195 (line in Coconut source)

@_coconut_tco  #199 (line in Coconut source)
def recompilingUnsafeCompiler(io: IO[_coconut_typevar_A_5]) -> Compiler[_coconut_typevar_A_5]:  #195 (line in Coconut source)
    """
    recompilingUnsafeCompiler :: IO a -> Compiler a
    -- unsafeCompiler, for an item that's made again every time
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(compilerUnsafeIO(io).__bind__)(  #200 (line in Coconut source)
        lambda x: compilerResult(CompilerDone(x, CompilerWrite((AlwaysOutOfDate(),)))))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recompilingUnsafeCompiler)  #195 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def noResult(message: str) -> Compiler[T.Any]:  #205 (line in Coconut source)
    """
    noResult :: String -> Compiler a
    -- that there's nothing here, which isn't a mistake (as fail is)
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(compilerNoResult)([message,])  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noResult)  #205 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #213 (line in Coconut source)

@_coconut_tco  #217 (line in Coconut source)
def withErrorMessage(message: str, compiler: Compiler[_coconut_typevar_A_6]) -> Compiler[_coconut_typevar_A_6]:  #213 (line in Coconut source)
    """
    withErrorMessage :: String -> Compiler a -> Compiler a
    -- with another message before those of any error
    """  #217 (line in Coconut source)
    return _coconut_tail_call_of(compilerTry(compiler).__bind__)(_coconut_lambda_partial(either,  #218 (line in Coconut source)
        lambda errors: compilerResult(CompilerError(_prepended(message, errors))),  #219 (line in Coconut source)
        Compiler.__pure__))  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withErrorMessage)  #213 (line in Coconut source)


if TYPE_CHECKING:  #224 (line in Coconut source)
    @_coconut_tco  #224 (line in Coconut source)
    def _prepended(message: str, errors: CompilerErrors[str]) -> CompilerErrors[str]:  #224 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #224 (line in Coconut source)
            if _coconut.isinstance(errors, _coconut.unhandled_data_type(CompilationFailure, 1)[0] or CompilationFailure) or _coconut.isinstance(errors, _coconut.unhandled_data_type(CompilationNoResult, 1)[0] or CompilationNoResult):  #224 (line in Coconut source)
                pass  #224 (line in Coconut source)
            else:  #224 (line in Coconut source)
                _coconut.match_must_be_total(errors)  #224 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, CompilationFailure, 'CompilationFailure', 1)  # type: _coconut_matched_fields  #226 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, CompilationNoResult, 'CompilationNoResult', 1)  # type: _coconut_matched_fields  #229 (line in Coconut source)
        if _coconut.isinstance(errors, CompilationFailure):  #226 (line in Coconut source)
            _coconut_case_messages_0 = _coconut.data_fields_tuple(_coconut.fields_of(CompilationFailure)(errors))[0]  #226 (line in Coconut source)
            return CompilationFailure(  #226 (line in Coconut source)
                [message, *_coconut_case_messages_0])  #227 (line in Coconut source)
        if _coconut.isinstance(errors, CompilationNoResult):  #229 (line in Coconut source)
            _coconut_case_messages_1 = _coconut.data_fields_tuple(_coconut.fields_of(CompilationNoResult)(errors))[0]  #229 (line in Coconut source)
            return CompilationNoResult(  #229 (line in Coconut source)
                [message, *_coconut_case_messages_1])  #230 (line in Coconut source)


        raise _coconut.NotImplementedError  #224 (line in Coconut source)
else:  #224 (line in Coconut source)
    @_coconut_tco  #224 (line in Coconut source)
    @_coconut_match_params('2 message, errors', {"message": 'str', "errors": 'CompilerErrors[str]', "return": 'CompilerErrors[str]'})  #224 (line in Coconut source)
    def _prepended(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #224 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #224 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #224 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #224 (line in Coconut source)
        if not _coconut_match_check_0:  #226 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("message" not in _coconut_match_kwargs):  #226 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_match_args[0]  #226 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #226 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, CompilationFailure if TYPE_CHECKING or _coconut_type(CompilationFailure) is _coconut_type else _coconut_checkable(CompilationFailure)):  #226 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, CompilationFailure, 'CompilationFailure', 1)  # type: _coconut_matched_fields  #226 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #226 (line in Coconut source)
                        _coconut_match_set_name_messages = _coconut_match_temp_4[0]  #226 (line in Coconut source)
                        if not _coconut_match_kwargs:  #226 (line in Coconut source)
                            _coconut_match_check_0 = True  #226 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #226 (line in Coconut source)
                        _coconut_match_check_0 = None  #226 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, CompilationFailure, 'CompilationFailure', 1, ())  #226 (line in Coconut source)
            if _coconut_match_check_0:  #226 (line in Coconut source)
                message = _coconut_match_set_name_message  #226 (line in Coconut source)
                messages = _coconut_match_set_name_messages  #226 (line in Coconut source)

                return _coconut_tail_call_of(CompilationFailure)(  #226 (line in Coconut source)
                    [message, *messages])  #227 (line in Coconut source)

        if not _coconut_match_check_0:  #229 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("message" not in _coconut_match_kwargs):  #229 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_match_args[0]  #229 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #229 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, CompilationNoResult if TYPE_CHECKING or _coconut_type(CompilationNoResult) is _coconut_type else _coconut_checkable(CompilationNoResult)):  #229 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, CompilationNoResult, 'CompilationNoResult', 1)  # type: _coconut_matched_fields  #229 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #229 (line in Coconut source)
                        _coconut_match_set_name_messages = _coconut_match_temp_6[0]  #229 (line in Coconut source)
                        if not _coconut_match_kwargs:  #229 (line in Coconut source)
                            _coconut_match_check_0 = True  #229 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #229 (line in Coconut source)
                        _coconut_match_check_0 = None  #229 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, CompilationNoResult, 'CompilationNoResult', 1, ())  #229 (line in Coconut source)
            if _coconut_match_check_0:  #229 (line in Coconut source)
                message = _coconut_match_set_name_message  #229 (line in Coconut source)
                messages = _coconut_match_set_name_messages  #229 (line in Coconut source)

                return _coconut_tail_call_of(CompilationNoResult)(  #229 (line in Coconut source)
                    [message, *messages])  #230 (line in Coconut source)



        if not _coconut_match_check_0:  #224 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _prepended', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #224 (line in Coconut source)




@_coconut_tco  #234 (line in Coconut source)
def debugCompiler(message: str) -> Compiler[Unit]:  #234 (line in Coconut source)
    """
    debugCompiler :: String -> Compiler ()
    -- says something if the program is run with --verbose
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(compilerAsk.__bind__)(lambda read: compilerUnsafeIO(debug(read.compilerLogger, message)))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(debugCompiler)  #234 (line in Coconut source)


__all__ = [  #242 (line in Coconut source)
    "Compiler",  #243 (line in Coconut source)
    "Snapshot",  #244 (line in Coconut source)
    "load",  #245 (line in Coconut source)
    "loadSnapshot",  #246 (line in Coconut source)
    "loadBody",  #247 (line in Coconut source)
    "loadSnapshotBody",  #248 (line in Coconut source)
    "loadAll",  #249 (line in Coconut source)
    "loadAllSnapshots",  #250 (line in Coconut source)
    "getUnderlying",  #251 (line in Coconut source)
    "getUnderlyingExtension",  #252 (line in Coconut source)
    "makeItem",  #253 (line in Coconut source)
    "getRoute",  #254 (line in Coconut source)
    "getResourceBody",  #255 (line in Coconut source)
    "getResourceString",  #256 (line in Coconut source)
    "getResourceLBS",  #257 (line in Coconut source)
    "getResourceFilePath",  #258 (line in Coconut source)
    "saveSnapshot",  #259 (line in Coconut source)
    "cached",  #260 (line in Coconut source)
    "unsafeCompiler",  #261 (line in Coconut source)
    "recompilingUnsafeCompiler",  #262 (line in Coconut source)
    "noResult",  #263 (line in Coconut source)
    "withErrorMessage",  #264 (line in Coconut source)
    "debugCompiler"]  #265 (line in Coconut source)
