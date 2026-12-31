#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1fde0fb5

# Compiled with Coconut version 3.4.0-post_dev125
# This file was compiled from ../../../prelude-source/Text/Mustache/Compile.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Mustache.Compile: reading mustache templates, with the partials that
they include.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev125', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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

from prelude import _coconut_op_U3c_U24_U3e  #8 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.io import readFile  #11 (line in Coconut source)
from prelude.base.io import unIO  #11 (line in Coconut source)
from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Nothing  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.Control.Monad import foldM  #13 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import ExceptT  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import except_  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import runExceptT  #14 (line in Coconut source)
from prelude.System.Directory import findFile  #15 (line in Coconut source)
from prelude.Text.Mustache.Parser import parse  #16 (line in Coconut source)
from prelude.Text.Mustache.Types import InvertedSection  #17 (line in Coconut source)
from prelude.Text.Mustache.Types import Node  #17 (line in Coconut source)
from prelude.Text.Mustache.Types import Partial  #17 (line in Coconut source)
from prelude.Text.Mustache.Types import STree  #17 (line in Coconut source)
from prelude.Text.Mustache.Types import Section  #17 (line in Coconut source)
from prelude.Text.Mustache.Types import Template  #17 (line in Coconut source)
from prelude.Text.Mustache.Types import TemplateCache  #17 (line in Coconut source)
from prelude.Text.Parsec import Msg  #26 (line in Coconut source)
from prelude.Text.Parsec import ParseError  #26 (line in Coconut source)
from prelude.Text.Parsec import initialPos  #26 (line in Coconut source)
from prelude.Text.Parsec import newErrorMessage  #26 (line in Coconut source)


def compileTemplate(name: str, text: str) -> Either[ParseError, Template]:  #29 (line in Coconut source)
    """
    compileTemplate :: String -> Text -> Either ParseError Template
    -- without its partials
    """  #33 (line in Coconut source)
    return (fmap)(_coconut_partial(Template, name), parse(name, text))  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compileTemplate)  #29 (line in Coconut source)


@_coconut_tco  #37 (line in Coconut source)
def automaticCompile(directories: _coconut.typing.Sequence[str], name: str) -> IO[Either[ParseError, Template]]:  #37 (line in Coconut source)
    """
    automaticCompile :: [FilePath] -> FilePath -> IO (Either ParseError Template)
    -- a template from a file in one of the directories, and all the partials
    --  that it needs, which are files there too (with their names as they
    --  are in the template)
    """  #43 (line in Coconut source)
    return _coconut_tail_call_of(compileTemplateWithCache)(directories, {}, name)  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(automaticCompile)  #37 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def localAutomaticCompile(name: str) -> IO[Either[ParseError, Template]]:  #47 (line in Coconut source)
    """
    localAutomaticCompile :: FilePath -> IO (Either ParseError Template)
    -- from the current directory
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of(automaticCompile)([".",], name)  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localAutomaticCompile)  #47 (line in Coconut source)


def compileTemplateWithCache(  #55 (line in Coconut source)
    directories: _coconut.typing.Sequence[str],  #56 (line in Coconut source)
    cache: TemplateCache,  #57 (line in Coconut source)
    name: str  #58 (line in Coconut source)
    ) -> IO[Either[ParseError, Template]]:  #59 (line in Coconut source)
    """
    compileTemplateWithCache :: [FilePath] -> TemplateCache -> FilePath -> IO (Either ParseError Template)
    -- without reading the templates that are in the cache already
    """  #63 (line in Coconut source)
    if TYPE_CHECKING:  #64 (line in Coconut source)
        _coconut_lambda_0 = (lambda templates: (templates[name]._replace(partials=templates)))  #65 (line in Coconut source)
    else:  #64 (line in Coconut source)
        @_coconut_tco  #64 (line in Coconut source)
        def _coconut_lambda_0(templates):  #65 (line in Coconut source)
            return _coconut_tail_call_of(templates[name]._replace)(partials=templates)  #65 (line in Coconut source)

    return fmap(_coconut_lambda_partial(fmap, ((lambda templates: (templates[name]._replace(partials=templates))) if TYPE_CHECKING else _coconut_lambda_0)),  #65 (line in Coconut source)
        runExceptT(_load(directories, cache, name)))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compileTemplateWithCache)  #55 (line in Coconut source)


@do  #70 (line in Coconut source)
@_coconut_lazy_annotated  #71 (line in Coconut source)
async def _load(  #71 (line in Coconut source)
    directories: _coconut.typing.Sequence[str],  #72 (line in Coconut source)
    cache: TemplateCache,  #73 (line in Coconut source)
    name: str  #74 (line in Coconut source)
    ) -> ExceptT[ParseError, IO, TemplateCache]:  #75 (line in Coconut source)
    """The cache with a template and everything that it includes in it."""  #76 (line in Coconut source)
    if name in cache:  #77 (line in Coconut source)
        return pure(cache)  #78 (line in Coconut source)
    text = await ExceptT(_find(directories, name))  #79 (line in Coconut source)
    template = await except_(compileTemplate(name, text))  #80 (line in Coconut source)
    return foldM(  #81 (line in Coconut source)
        _coconut_partial(_load, directories), {**cache, name: template}, getPartials(template.ast))  #82 (line in Coconut source)



@do  #86 (line in Coconut source)
@_coconut_lazy_annotated  #87 (line in Coconut source)
async def _find(directories: _coconut.typing.Sequence[str], name: str) -> IO[Either[ParseError, str]]:  #87 (line in Coconut source)
    _coconut_case_match_to_0 = await findFile(directories, name)  #88 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #89 (line in Coconut source)
    if TYPE_CHECKING:  #89 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #89 (line in Coconut source)
        _coconut_match_set_name_path = _coconut_sentinel  #89 (line in Coconut source)
        path = _coconut_sentinel  #89 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #89 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #89 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #89 (line in Coconut source)
            _coconut_match_set_name_path = _coconut_match_temp_0[0]  #89 (line in Coconut source)
            _coconut_case_match_check_0 = True  #89 (line in Coconut source)
    if _coconut_case_match_check_0:  #89 (line in Coconut source)
        path = _coconut_match_set_name_path  #89 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #89 (line in Coconut source)
        return (_coconut_op_U3c_U24_U3e)(Right, readFile(path))  #90 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #91 (line in Coconut source)
        if TYPE_CHECKING:  #91 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #91 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #91 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #91 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #91 (line in Coconut source)
                _coconut_case_match_check_0 = True  #91 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #91 (line in Coconut source)
            return pure(  #92 (line in Coconut source)
                Left(  #93 (line in Coconut source)
                    newErrorMessage(  #94 (line in Coconut source)
                        Msg(f"Template file '{name}' not found"), initialPos(name))))  #95 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #88 (line in Coconut source)
        if TYPE_CHECKING:  #88 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #88 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #88 (line in Coconut source)
                _coconut.match_already_handled()  #88 (line in Coconut source)
            else:  #88 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #88 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #88 (line in Coconut source)


def cacheFromList(templates: _coconut.typing.Iterable[Template]) -> TemplateCache:  #101 (line in Coconut source)
    """
    cacheFromList :: [Template] -> TemplateCache
    """  #104 (line in Coconut source)
    return _coconut_frozendict({t.name: t for t in templates})  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cacheFromList)  #101 (line in Coconut source)


def getPartials(nodes: STree) -> T.List[str]:  #108 (line in Coconut source)
    """
    getPartials :: STree -> [FilePath]
    -- the names of the partials that are included
    """  #112 (line in Coconut source)
    return (  #113 (line in Coconut source)
        (list)(  #117 (line in Coconut source)
        (flatten)(  #116 (line in Coconut source)
        (map)(_partials, nodes))))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getPartials)  #108 (line in Coconut source)


if TYPE_CHECKING:  #121 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    def _partials(node: Node) -> _coconut.typing.Iterable[str]:  #121 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Partial, 'Partial', 2)  # type: _coconut_matched_fields  #123 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Section, 'Section', 2)  # type: _coconut_matched_fields  #124 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, InvertedSection, 'InvertedSection', 2)  # type: _coconut_matched_fields  #125 (line in Coconut source)
        if _coconut.isinstance(node, Partial):  #123 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(Partial)(node))[1]  #123 (line in Coconut source)
            return [name,]  #123 (line in Coconut source)
        if _coconut.isinstance(node, Section):  #124 (line in Coconut source)
            _coconut_case_body_0 = _coconut.data_fields_tuple(_coconut.fields_of(Section)(node))[1]  #124 (line in Coconut source)
            return getPartials(_coconut_case_body_0)  #124 (line in Coconut source)
        if _coconut.isinstance(node, InvertedSection):  #125 (line in Coconut source)
            _coconut_case_body_1 = _coconut.data_fields_tuple(_coconut.fields_of(InvertedSection)(node))[1]  #125 (line in Coconut source)
            return getPartials(_coconut_case_body_1)  #125 (line in Coconut source)
        return []  #126 (line in Coconut source)


else:  #121 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    @_coconut_match_params('1 node', {"node": 'Node', "return": '_coconut.typing.Iterable[str]'})  #121 (line in Coconut source)
    def _partials(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #121 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #121 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #121 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #121 (line in Coconut source)
        if not _coconut_match_check_0:  #123 (line in Coconut source)
            if _coconut_match_args_len == 1:  #123 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #123 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Partial):  #123 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Partial, 'Partial', 2)  # type: _coconut_matched_fields  #123 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #123 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_3[1]  #123 (line in Coconut source)
                        if not _coconut_match_kwargs:  #123 (line in Coconut source)
                            _coconut_match_check_0 = True  #123 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #123 (line in Coconut source)
                        _coconut_match_check_0 = None  #123 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Partial, 'Partial', 2, ())  #123 (line in Coconut source)
            if _coconut_match_check_0:  #123 (line in Coconut source)
                name = _coconut_match_set_name_name  #123 (line in Coconut source)

                return [name,]  #123 (line in Coconut source)

        if not _coconut_match_check_0:  #124 (line in Coconut source)
            if _coconut_match_args_len == 1:  #124 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #124 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Section):  #124 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Section, 'Section', 2)  # type: _coconut_matched_fields  #124 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #124 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_5[1]  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_0 = True  #124 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #124 (line in Coconut source)
                        _coconut_match_check_0 = None  #124 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Section, 'Section', 2, ())  #124 (line in Coconut source)
            if _coconut_match_check_0:  #124 (line in Coconut source)
                body = _coconut_match_set_name_body  #124 (line in Coconut source)

                return _coconut_tail_call_of(getPartials)(body)  #124 (line in Coconut source)

        if not _coconut_match_check_0:  #125 (line in Coconut source)
            if _coconut_match_args_len == 1:  #125 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, InvertedSection):  #125 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, InvertedSection, 'InvertedSection', 2)  # type: _coconut_matched_fields  #125 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #125 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_7[1]  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_0 = True  #125 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #125 (line in Coconut source)
                        _coconut_match_check_0 = None  #125 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, InvertedSection, 'InvertedSection', 2, ())  #125 (line in Coconut source)
            if _coconut_match_check_0:  #125 (line in Coconut source)
                body = _coconut_match_set_name_body  #125 (line in Coconut source)

                return _coconut_tail_call_of(getPartials)(body)  #125 (line in Coconut source)

        if not _coconut_match_check_0:  #126 (line in Coconut source)
            if _coconut_match_args_len == 1:  #126 (line in Coconut source)
                if not _coconut_match_kwargs:  #126 (line in Coconut source)
                    _coconut_match_check_0 = True  #126 (line in Coconut source)
            if _coconut_match_check_0:  #126 (line in Coconut source)

                return []  #126 (line in Coconut source)



        if not _coconut_match_check_0:  #121 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _partials', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #121 (line in Coconut source)




if TYPE_CHECKING:  #129 (line in Coconut source)
    def _or_raise(result: Either[ParseError, Template]) -> Template:  #129 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #129 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #129 (line in Coconut source)
                pass  #129 (line in Coconut source)
            else:  #129 (line in Coconut source)
                _coconut.match_must_be_total(result)  #129 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #132 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #131 (line in Coconut source)
            template = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #131 (line in Coconut source)
            return template  #131 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #132 (line in Coconut source)
            err = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #132 (line in Coconut source)
            raise ValueError(f"Parse error in mustache template: {err}")  #133 (line in Coconut source)


        raise _coconut.NotImplementedError  #129 (line in Coconut source)
else:  #129 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[ParseError, Template]', "return": 'Template'})  #129 (line in Coconut source)
    def _or_raise(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #129 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #129 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #129 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #129 (line in Coconut source)
        if not _coconut_match_check_1:  #131 (line in Coconut source)
            if _coconut_match_args_len == 1:  #131 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #131 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Right):  #131 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Right, 'Right', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #131 (line in Coconut source)
                        _coconut_match_set_name_template = _coconut_match_temp_9[0]  #131 (line in Coconut source)
                        if not _coconut_match_kwargs:  #131 (line in Coconut source)
                            _coconut_match_check_1 = True  #131 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #131 (line in Coconut source)
                        _coconut_match_check_1 = None  #131 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, Right, 'Right', 1, ())  #131 (line in Coconut source)
            if _coconut_match_check_1:  #131 (line in Coconut source)
                template = _coconut_match_set_name_template  #131 (line in Coconut source)

                return template  #131 (line in Coconut source)

        if not _coconut_match_check_1:  #132 (line in Coconut source)
            if _coconut_match_args_len == 1:  #132 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #132 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Left):  #132 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Left, 'Left', 1)  # type: _coconut_matched_fields  #132 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #132 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_11[0]  #132 (line in Coconut source)
                        if not _coconut_match_kwargs:  #132 (line in Coconut source)
                            _coconut_match_check_1 = True  #132 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #132 (line in Coconut source)
                        _coconut_match_check_1 = None  #132 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_10, Left, 'Left', 1, ())  #132 (line in Coconut source)
            if _coconut_match_check_1:  #132 (line in Coconut source)
                err = _coconut_match_set_name_err  #132 (line in Coconut source)

                raise ValueError(f"Parse error in mustache template: {err}")  #133 (line in Coconut source)



        if not _coconut_match_check_1:  #129 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _or_raise', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #129 (line in Coconut source)




@_coconut_tco  #136 (line in Coconut source)
def mustache(text: str) -> Template:  #136 (line in Coconut source)
    """
    mustache :: QuasiQuoter
    -- [mustache|...|]: a template from a program, which has to be right
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(_or_raise)(compileTemplate("mustache", text))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mustache)  #136 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def embedTemplate(directories: _coconut.typing.Sequence[str], name: str) -> Template:  #144 (line in Coconut source)
    """
    embedTemplate :: [FilePath] -> FilePath -> Q Exp
    -- automaticCompile's template, read right away
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(_or_raise)(unIO(automaticCompile(directories, name)))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(embedTemplate)  #144 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def embedSingleTemplate(path: str) -> Template:  #152 (line in Coconut source)
    """
    embedSingleTemplate :: FilePath -> Q Exp
    -- a template from a file, without its partials
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(_or_raise)(compileTemplate(path, unIO(readFile(path))))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(embedSingleTemplate)  #152 (line in Coconut source)


__all__ = [  #160 (line in Coconut source)
    "compileTemplate",  #161 (line in Coconut source)
    "automaticCompile",  #162 (line in Coconut source)
    "localAutomaticCompile",  #163 (line in Coconut source)
    "compileTemplateWithCache",  #164 (line in Coconut source)
    "cacheFromList",  #165 (line in Coconut source)
    "getPartials",  #166 (line in Coconut source)
    "mustache",  #167 (line in Coconut source)
    "embedTemplate",  #168 (line in Coconut source)
    "embedSingleTemplate"]  #169 (line in Coconut source)
