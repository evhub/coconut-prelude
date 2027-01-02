#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x743abc7d

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Language/Haskell/Exts/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.Haskell.Exts: Haskell, with nearly all of its extensions, as data: the
haskell-src-exts package. It parses programs, with where everything is, puts
operators together by their fixities, and prints programs, either nicely or
just as they were written.

    parseExp("f . g $ x")                # ParseOk(InfixApp(...))
    parseFile("Main.hs")                 # IO of a ParseResult of a module
    prettyPrint(exp)                     # "f . g $ x"
    exactPrint(module, comments)         # the whole file again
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



import prelude.Language.Haskell.Exts.Build as _Build  #13 (line in Coconut source)
import prelude.Language.Haskell.Exts.Comments as _Comments  #14 (line in Coconut source)
import prelude.Language.Haskell.Exts.ExactPrint as _ExactPrint  #15 (line in Coconut source)
import prelude.Language.Haskell.Exts.Extension as _Extension  #16 (line in Coconut source)
import prelude.Language.Haskell.Exts.Fixity as _Fixity  #17 (line in Coconut source)
import prelude.Language.Haskell.Exts.Lexer as _Lexer  #18 (line in Coconut source)
import prelude.Language.Haskell.Exts.Parser as _Parser  #19 (line in Coconut source)
import prelude.Language.Haskell.Exts.Pretty as _Pretty  #20 (line in Coconut source)
import prelude.Language.Haskell.Exts.SrcLoc as _SrcLoc  #21 (line in Coconut source)
import prelude.Language.Haskell.Exts.Syntax as _Syntax  #22 (line in Coconut source)
from prelude.base.io import IO  #23 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Language.Haskell.Exts.Build")  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Language.Haskell.Exts.Build import *  # NOQA (re-exported)  #24 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #24 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Language.Haskell.Exts.Comments")  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Language.Haskell.Exts.Comments import *  # NOQA (re-exported)  #25 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (re-exported)  #25 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Language.Haskell.Exts.ExactPrint")  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Language.Haskell.Exts.ExactPrint import *  # NOQA (re-exported)  #26 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA (re-exported)  #26 (line in Coconut source)
_coconut_star_import_3 = _coconut_star_import(_coconut.globals(), "prelude.Language.Haskell.Exts.Extension")  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.Language.Haskell.Exts.Extension import *  # NOQA (re-exported)  #27 (line in Coconut source)
_coconut_star_import_3.finish()  # NOQA (re-exported)  #27 (line in Coconut source)
_coconut_star_import_4 = _coconut_star_import(_coconut.globals(), "prelude.Language.Haskell.Exts.Fixity")  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Language.Haskell.Exts.Fixity import *  # NOQA (re-exported)  #28 (line in Coconut source)
_coconut_star_import_4.finish()  # NOQA (re-exported)  #28 (line in Coconut source)
_coconut_star_import_5 = _coconut_star_import(_coconut.globals(), "prelude.Language.Haskell.Exts.Lexer")  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Language.Haskell.Exts.Lexer import *  # NOQA (re-exported)  #29 (line in Coconut source)
_coconut_star_import_5.finish()  # NOQA (re-exported)  #29 (line in Coconut source)
_coconut_star_import_6 = _coconut_star_import(_coconut.globals(), "prelude.Language.Haskell.Exts.Parser")  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Language.Haskell.Exts.Parser import *  # NOQA (re-exported)  #30 (line in Coconut source)
_coconut_star_import_6.finish()  # NOQA (re-exported)  #30 (line in Coconut source)
_coconut_star_import_7 = _coconut_star_import(_coconut.globals(), "prelude.Language.Haskell.Exts.Pretty")  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Language.Haskell.Exts.Pretty import *  # NOQA (re-exported)  #31 (line in Coconut source)
_coconut_star_import_7.finish()  # NOQA (re-exported)  #31 (line in Coconut source)
_coconut_star_import_8 = _coconut_star_import(_coconut.globals(), "prelude.Language.Haskell.Exts.SrcLoc")  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.Language.Haskell.Exts.SrcLoc import *  # NOQA (re-exported)  #32 (line in Coconut source)
_coconut_star_import_8.finish()  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.Language.Haskell.Exts.SrcLoc import _coconut_op_U3c_U2b_U2b_U3e  # NOQA (re-exported)  #33 (line in Coconut source)
from prelude.Language.Haskell.Exts.SrcLoc import _coconut_op_U3c_U2b_U3f_U3e  # NOQA (re-exported)  #33 (line in Coconut source)
from prelude.Language.Haskell.Exts.SrcLoc import _coconut_op_U3c_U3f_U2b_U3e  # NOQA (re-exported)  #33 (line in Coconut source)
from prelude.Language.Haskell.Exts.SrcLoc import _coconut_op_U3c_U2a_U2a  # NOQA (re-exported)  #33 (line in Coconut source)
from prelude.Language.Haskell.Exts.SrcLoc import _coconut_op_U3c_U5e_U5e_U3e  # NOQA (re-exported)  #33 (line in Coconut source)
_coconut_star_import_9 = _coconut_star_import(_coconut.globals(), "prelude.Language.Haskell.Exts.Syntax")  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import *  # NOQA (re-exported)  #36 (line in Coconut source)
_coconut_star_import_9.finish()  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import _coconut_op_U3d_U7e_U3d  # NOQA (re-exported)  #37 (line in Coconut source)
from prelude.Language.Preprocessor.Unlit import unlit  #38 (line in Coconut source)
from prelude.base.types import Just  #39 (line in Coconut source)
from prelude.base.types import Maybe  #39 (line in Coconut source)
from prelude.base.types import nothing  #39 (line in Coconut source)


if TYPE_CHECKING:  #42 (line in Coconut source)
    _Module = _coconut.TypeAliasType("_Module", 'AnyModule[SrcSpanInfo]')  # type: _coconut.typing.TypeAlias  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    _Module = _coconut_type_alias('_Module', 'AnyModule[SrcSpanInfo]', _coconut.globals())  #42 (line in Coconut source)



# Files:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #48 (line in Coconut source)

@_coconut_tco  #51 (line in Coconut source)
def _reading(func: _coconut.typing.Callable[[str], _coconut_typevar_A_0], path: str) -> IO[_coconut_typevar_A_0]:  #48 (line in Coconut source)
    """
    readUTF8File
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_read, func, path))  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reading)  #48 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #55 (line in Coconut source)

def _read(func: _coconut.typing.Callable[[str], _coconut_typevar_A_1], path: str) -> _coconut_typevar_A_1:  #55 (line in Coconut source)
    with open(path, encoding="utf-8") as file:  #56 (line in Coconut source)
        return func(file.read())  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #55 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def parseFile(path: str) -> IO[ParseResult[_Module]]:  #60 (line in Coconut source)
    """
    parseFile :: FilePath -> IO (ParseResult (Module SrcSpanInfo))
    -- with the extensions that its LANGUAGE pragmas turn on
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(parseFileWithMode)(ParseMode(parseFilename=path), path)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFile)  #60 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def parseFileWithExts(extensions: _coconut.typing.Sequence[Extension], path: str) -> IO[ParseResult[_Module]]:  #68 (line in Coconut source)
    """
    parseFileWithExts :: [Extension] -> FilePath -> IO (ParseResult (Module SrcSpanInfo))
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(parseFileWithMode)(ParseMode(extensions=extensions, parseFilename=path), path)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFileWithExts)  #68 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def parseFileWithMode(mode: ParseMode, path: str) -> IO[ParseResult[_Module]]:  #75 (line in Coconut source)
    """
    parseFileWithMode :: ParseMode -> FilePath -> IO (ParseResult (Module SrcSpanInfo))
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(_coconut_partial(parseFileContentsWithMode, mode), path)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFileWithMode)  #75 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def parseFileWithComments(  #82 (line in Coconut source)
    mode: ParseMode,  #83 (line in Coconut source)
    path: str  #84 (line in Coconut source)
    ) -> IO[ParseResult[(_coconut.typing.Tuple[_Module, _coconut.typing.Sequence[Comment]])]]:  #85 (line in Coconut source)
    """
    parseFileWithComments :: ParseMode -> FilePath -> IO (ParseResult (Module SrcSpanInfo, [Comment]))
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(_coconut_partial(parseFileContentsWithComments, mode), path)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFileWithComments)  #82 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def parseFileWithCommentsAndPragmas(  #92 (line in Coconut source)
    mode: ParseMode,  #93 (line in Coconut source)
    path: str  #94 (line in Coconut source)
    ) -> IO[ParseResult[(_coconut.typing.Tuple[_Module, _coconut.typing.Sequence[Comment], _coconut.typing.Sequence[UnknownPragma]])]]:  #95 (line in Coconut source)
    """
    parseFileWithCommentsAndPragmas :: ParseMode -> FilePath -> IO (ParseResult (Module SrcSpanInfo, [Comment], [UnknownPragma]))
    -- the pragmas are those that the parser doesn't know, which are comments
    --  otherwise
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(_coconut_partial(parseFileContentsWithCommentsAndPragmas, mode), path)  #101 (line in Coconut source)


# What's in files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFileWithCommentsAndPragmas)  #92 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def parseFileContents(text: str) -> ParseResult[_Module]:  #107 (line in Coconut source)
    """
    parseFileContents :: String -> ParseResult (Module SrcSpanInfo)
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(parseFileContentsWithMode)(defaultParseMode, text)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFileContents)  #107 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def parseFileContentsWithExts(  #114 (line in Coconut source)
    extensions: _coconut.typing.Sequence[Extension],  #115 (line in Coconut source)
    text: str  #116 (line in Coconut source)
    ) -> ParseResult[_Module]:  #117 (line in Coconut source)
    """
    parseFileContentsWithExts :: [Extension] -> String -> ParseResult (Module SrcSpanInfo)
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(parseFileContentsWithMode)(ParseMode(extensions=extensions), text)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFileContentsWithExts)  #114 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def parseFileContentsWithMode(mode: ParseMode, text: str) -> ParseResult[_Module]:  #124 (line in Coconut source)
    """
    parseFileContentsWithMode :: ParseMode -> String -> ParseResult (Module SrcSpanInfo)
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(parseModuleWithMode)(*_prepared(mode, text))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFileContentsWithMode)  #124 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def parseFileContentsWithComments(  #131 (line in Coconut source)
    mode: ParseMode,  #132 (line in Coconut source)
    text: str  #133 (line in Coconut source)
    ) -> ParseResult[(_coconut.typing.Tuple[_Module, _coconut.typing.Sequence[Comment]])]:  #134 (line in Coconut source)
    """
    parseFileContentsWithComments :: ParseMode -> String -> ParseResult (Module SrcSpanInfo, [Comment])
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(parseModuleWithComments)(*_prepared(mode, text))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFileContentsWithComments)  #131 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def parseFileContentsWithCommentsAndPragmas(  #141 (line in Coconut source)
    mode: ParseMode,  #142 (line in Coconut source)
    text: str  #143 (line in Coconut source)
    ) -> ParseResult[(_coconut.typing.Tuple[_Module, _coconut.typing.Sequence[Comment], _coconut.typing.Sequence[UnknownPragma]])]:  #144 (line in Coconut source)
    """
    parseFileContentsWithCommentsAndPragmas :: ParseMode -> String -> ParseResult (Module SrcSpanInfo, [Comment], [UnknownPragma])
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(parseFileContentsWithComments(mode, text).__fmap__)(_separated)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFileContentsWithCommentsAndPragmas)  #141 (line in Coconut source)


def _separated(  #151 (line in Coconut source)
    found: (_coconut.typing.Tuple[_Module, _coconut.typing.Sequence[Comment]])) -> (  #152 (line in Coconut source)
    _coconut.typing.Tuple[_Module, _coconut.typing.Sequence[Comment], _coconut.typing.Sequence[UnknownPragma]]):  #153 (line in Coconut source)
    """
    separatePragmas
    """  #156 (line in Coconut source)
    _coconut_where_module_0, _coconut_where_comments_0 = found  #162 (line in Coconut source)
    _coconut_where_like_pragma_0 = lambda c: (  #163 (line in Coconut source)
        c.multiline and len(c.text) > 1 and c.text[0] == c.text[-1] == "#")  #164 (line in Coconut source)


    return (  #157 (line in Coconut source)
        _coconut_where_module_0,  #158 (line in Coconut source)
        [c for c in _coconut_where_comments_0 if not _coconut_where_like_pragma_0(c)],  #159 (line in Coconut source)
        [UnknownPragma(c.span, c.text[1:-1]) for c in _coconut_where_comments_0 if _coconut_where_like_pragma_0(c)])  #160 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_separated)  #151 (line in Coconut source)


def _prepared(mode: ParseMode, text: str) -> (_coconut.typing.Tuple[ParseMode, str]):  #168 (line in Coconut source)
    """
    The mode with the language and extensions from a file's pragmas, and its
    program, without a first line for a shell.
    """  #172 (line in Coconut source)
    _coconut_where_lines_0 = text.split("\n")  #180 (line in Coconut source)
    _coconut_where_rest_0 = _coconut_where_lines_0[1:] if text.startswith("#") else _coconut_where_lines_0  #181 (line in Coconut source)
    _coconut_where_whole_0 = "\n".join(_coconut_where_rest_0) + ("" if _coconut_where_rest_0[-1:] == ["",] else "\n")  #182 (line in Coconut source)
    _coconut_where_program_0 = (  #183 (line in Coconut source)
        unlit(mode.parseFilename, _coconut_where_whole_0) if mode.parseFilename.endswith(".lhs")  #184 (line in Coconut source)
        else _coconut_where_whole_0)  #185 (line in Coconut source)
    _coconut_where_language_0, _coconut_where_more_0 = (nothing, []) if mode.ignoreLanguagePragmas else (  #187 (line in Coconut source)
        _coconut_where_found_0.x  #188 (line in Coconut source)
        if (isinstance)((_coconut_where_found_0 := readExtensions(_coconut_where_program_0)), Just)  #189 (line in Coconut source)
        else (nothing, []))  #190 (line in Coconut source)


    return (  #173 (line in Coconut source)
        mode._replace(  #174 (line in Coconut source)
            baseLanguage=_coconut_where_language_0.x if (isinstance)(_coconut_where_language_0, Just) else mode.baseLanguage,  #175 (line in Coconut source)
            extensions=[*mode.extensions, *_coconut_where_more_0]), _coconut_where_program_0)  #176 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prepared)  #168 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def readExtensions(text: str) -> Maybe[(_coconut.typing.Tuple[Maybe[Language], _coconut.typing.Sequence[Extension]])]:  #194 (line in Coconut source)
    """
    readExtensions :: String -> Maybe (Maybe Language, [Extension])
    -- what the LANGUAGE pragmas at the top of a file say, unless they're about
    --  more than one language
    """  #199 (line in Coconut source)
    _coconut_where_named_0 = lambda pragmas: [  #210 (line in Coconut source)
        name.text  #211 (line in Coconut source)
        for p in pragmas if (isinstance)(p, LanguagePragma)  #212 (line in Coconut source)
        for name in p.names]  #213 (line in Coconut source)
    _coconut_where_languages_0 = lambda pragmas: [  #215 (line in Coconut source)
        language for name in _coconut_where_named_0(pragmas)  #216 (line in Coconut source)
        for language in [classifyLanguage(name),] if  #217 (line in Coconut source)
        not (isinstance)(language, UnknownLanguage)]  #218 (line in Coconut source)


    _coconut_case_match_to_0 = getTopPragmas(text)  #200 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #201 (line in Coconut source)
    if TYPE_CHECKING:  #201 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #201 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, ParseFailed if TYPE_CHECKING or _coconut_type(ParseFailed) is _coconut_type else _coconut_checkable(ParseFailed)):  #201 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, ParseFailed, 'ParseFailed', 2)  # type: _coconut_matched_fields  #201 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #201 (line in Coconut source)
            _coconut_case_match_check_0 = True  #201 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #201 (line in Coconut source)
        return nothing  #201 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #202 (line in Coconut source)
        if TYPE_CHECKING:  #202 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #202 (line in Coconut source)
            _coconut_match_set_name_pragmas = _coconut.unmatched  #202 (line in Coconut source)
            pragmas = _coconut.unmatched  #202 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, ParseOk if TYPE_CHECKING or _coconut_type(ParseOk) is _coconut_type else _coconut_checkable(ParseOk)):  #202 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, ParseOk, 'ParseOk', 1)  # type: _coconut_matched_fields  #202 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #202 (line in Coconut source)
                _coconut_match_set_name_pragmas = _coconut_match_temp_1[0]  #202 (line in Coconut source)
                _coconut_case_match_check_0 = True  #202 (line in Coconut source)
        if _coconut_case_match_check_0:  #202 (line in Coconut source)
            pragmas = _coconut_match_set_name_pragmas  #202 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #202 (line in Coconut source)
            if len({*_coconut_where_languages_0(pragmas)}) > 1:  #202 (line in Coconut source)
                return nothing  #202 (line in Coconut source)
            return _coconut_tail_call_of(Just)((  #202 (line in Coconut source)
                Just(_coconut_where_languages_0(pragmas)[0]) if _coconut_where_languages_0(pragmas) else nothing, [  #203 (line in Coconut source)
                    classifyExtension(name) for name in _coconut_where_named_0(pragmas)  #205 (line in Coconut source)
                    if (isinstance)(classifyLanguage(name), UnknownLanguage)][::-1]))  #206 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #200 (line in Coconut source)
        if TYPE_CHECKING:  #200 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #200 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(ParseFailed, 2)[0] or ParseFailed) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(ParseOk, 1)[0] or ParseOk):  #200 (line in Coconut source)
                _coconut.match_already_handled()  #200 (line in Coconut source)
            else:  #200 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #200 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #200 (line in Coconut source)

    raise _coconut_MatchError('match getTopPragmas(text):', _coconut_case_match_to_0)  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readExtensions)  #194 (line in Coconut source)


__all__ = [  #222 (line in Coconut source)
    "parseFile",  #223 (line in Coconut source)
    "parseFileContents",  #224 (line in Coconut source)
    "parseFileContentsWithComments",  #225 (line in Coconut source)
    "parseFileContentsWithCommentsAndPragmas",  #226 (line in Coconut source)
    "parseFileContentsWithExts",  #227 (line in Coconut source)
    "parseFileContentsWithMode",  #228 (line in Coconut source)
    "parseFileWithComments",  #229 (line in Coconut source)
    "parseFileWithCommentsAndPragmas",  #230 (line in Coconut source)
    "parseFileWithExts",  #231 (line in Coconut source)
    "parseFileWithMode",  #232 (line in Coconut source)
    "readExtensions"]  #233 (line in Coconut source)
__all__.extend(_Build.__all__)  # NOQA (re-exported; pyright reads this form)  #235 (line in Coconut source)
__all__.extend(_Comments.__all__)  # NOQA (re-exported; pyright reads this form)  #236 (line in Coconut source)
__all__.extend(_ExactPrint.__all__)  # NOQA (re-exported; pyright reads this form)  #237 (line in Coconut source)
__all__.extend(_Extension.__all__)  # NOQA (re-exported; pyright reads this form)  #238 (line in Coconut source)
__all__.extend(_Fixity.__all__)  # NOQA (re-exported; pyright reads this form)  #239 (line in Coconut source)
__all__.extend(_Lexer.__all__)  # NOQA (re-exported; pyright reads this form)  #240 (line in Coconut source)
__all__.extend(_Parser.__all__)  # NOQA (re-exported; pyright reads this form)  #241 (line in Coconut source)
__all__.extend(_Pretty.__all__)  # NOQA (re-exported; pyright reads this form)  #242 (line in Coconut source)
__all__.extend(_SrcLoc.__all__)  # NOQA (re-exported; pyright reads this form)  #243 (line in Coconut source)
__all__.extend(_Syntax.__all__)  # NOQA (re-exported; pyright reads this form)  #244 (line in Coconut source)
