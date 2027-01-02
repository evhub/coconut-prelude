#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8c36c5bc

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Language/Haskell/Exts/Parser.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.Haskell.Exts.Parser: parsing a module, or a part of one.

    parseExp("map (+ 1) xs")                     # ParseOk(App(...))
    parse(Exp, "map (+ 1) xs")                   # the same
    parseModuleWithMode(ParseMode(extensions=[EnableExtension(LambdaCase)]), text)

The first parse takes a few seconds, in which the parser is made.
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.deriving import Functor  #13 (line in Coconut source)
from prelude.base.deriving import Ord  #13 (line in Coconut source)
from prelude.base.deriving import deriving  #13 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import error  #14 (line in Coconut source)
from prelude.Language.Haskell.Exts.Comments import Comment  #15 (line in Coconut source)
from prelude.Language.Haskell.Exts.Fixity import Fixity  #16 (line in Coconut source)
from prelude.Language.Haskell.Exts.Fixity import Ambiguous  #16 (line in Coconut source)
from prelude.Language.Haskell.Exts.Fixity import fixed  #16 (line in Coconut source)
from prelude.Language.Haskell.Exts.InternalParser import mparseDecl  #17 (line in Coconut source)
from prelude.Language.Haskell.Exts.InternalParser import mparseExp  #17 (line in Coconut source)
from prelude.Language.Haskell.Exts.InternalParser import mparseImportDecl  #17 (line in Coconut source)
from prelude.Language.Haskell.Exts.InternalParser import mparseModule  #17 (line in Coconut source)
from prelude.Language.Haskell.Exts.InternalParser import mparsePat  #17 (line in Coconut source)
from prelude.Language.Haskell.Exts.InternalParser import mparseStmt  #17 (line in Coconut source)
from prelude.Language.Haskell.Exts.InternalParser import mparseType  #17 (line in Coconut source)
from prelude.Language.Haskell.Exts.InternalParser import ngparseModuleHeadAndImports  #17 (line in Coconut source)
from prelude.Language.Haskell.Exts.InternalParser import ngparseModulePragmas  #17 (line in Coconut source)
from prelude.Language.Haskell.Exts.InternalParser import ngparsePragmasAndModuleHead  #17 (line in Coconut source)
from prelude.Language.Haskell.Exts.InternalParser import ngparsePragmasAndModuleName  #17 (line in Coconut source)
from prelude.Language.Haskell.Exts.ParseMonad import P  #22 (line in Coconut source)
from prelude.Language.Haskell.Exts.ParseMonad import ParseFailed  #22 (line in Coconut source)
from prelude.Language.Haskell.Exts.ParseMonad import ParseMode  #22 (line in Coconut source)
from prelude.Language.Haskell.Exts.ParseMonad import ParseOk  #22 (line in Coconut source)
from prelude.Language.Haskell.Exts.ParseMonad import ParseResult  #22 (line in Coconut source)
from prelude.Language.Haskell.Exts.ParseMonad import ParseState  #22 (line in Coconut source)
from prelude.Language.Haskell.Exts.ParseMonad import failing  #22 (line in Coconut source)
from prelude.Language.Haskell.Exts.ParseMonad import fromParseResult  #22 (line in Coconut source)
from prelude.Language.Haskell.Exts.ParseMonad import runParserWithMode  #22 (line in Coconut source)
from prelude.Language.Haskell.Exts.ParseMonad import runParserWithModeComments  #22 (line in Coconut source)
from prelude.Language.Haskell.Exts.SrcLoc import SrcSpanInfo  #26 (line in Coconut source)
from prelude.Language.Haskell.Exts.SrcLoc import combSpanMaybe  #26 (line in Coconut source)
from prelude.Language.Haskell.Exts.SrcLoc import infoSpan  #26 (line in Coconut source)
from prelude.Language.Haskell.Exts.SrcLoc import noLoc  #26 (line in Coconut source)
from prelude.Language.Haskell.Exts.SrcLoc import _coconut_op_U3c_U2a_U2a  #26 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import AnyModule  #29 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Decl  #29 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Exp  #29 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import ImportDecl  #29 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import ModuleHead  #29 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import ModuleName  #29 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import ModulePragma  #29 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Pat  #29 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Stmt  #29 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Type  #29 (line in Coconut source)
from prelude.typevars import TypeForm  #33 (line in Coconut source)
from prelude.util import type_parts  #34 (line in Coconut source)
from prelude.util import unalias  #34 (line in Coconut source)


if TYPE_CHECKING:  #37 (line in Coconut source)
    L = _coconut.TypeAliasType("L", 'SrcSpanInfo')  # type: _coconut.typing.TypeAlias  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    L = _coconut_type_alias('L', 'SrcSpanInfo', _coconut.globals())  #37 (line in Coconut source)



#: defaultParseMode :: ParseMode
#: -- Haskell 2010, without a file name
defaultParseMode = ParseMode()  #42 (line in Coconut source)


# What can be parsed, apart from the types of syntax:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #49 (line in Coconut source)
if TYPE_CHECKING:  #49 (line in Coconut source)
    class _coconut_data_fields_NonGreedy(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #49 (line in Coconut source)
        __match_args__ = ('unNonGreedy',)  #49 (line in Coconut source)
        def __new__(cls, unNonGreedy: '_coconut_typevar_A_0'):  #49 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #49 (line in Coconut source)
        @_coconut.property  #49 (line in Coconut source)
        def unNonGreedy(self) -> '_coconut_typevar_A_0':  #49 (line in Coconut source)
            raise _coconut.NotImplementedError()  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    class _coconut_data_fields_NonGreedy(_coconut.NamedTuple("NonGreedy", [("unNonGreedy", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #49 (line in Coconut source)
        __slots__ = ()  #49 (line in Coconut source)
@deriving(Ord, Functor)  #48 (line in Coconut source)
class NonGreedy(_coconut_data_fields_NonGreedy[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #49 (line in Coconut source)
    """
    newtype NonGreedy a = NonGreedy { unNonGreedy :: a }
    -- something at the start of a file, whatever comes after it
    """  #53 (line in Coconut source)

    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('unNonGreedy',)  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        unNonGreedy: _coconut_typevar_A_0  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unNonGreedy,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    __record_syntax__ = True  #55 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unNonGreedy',))  #55 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #59 (line in Coconut source)
if TYPE_CHECKING:  #59 (line in Coconut source)
    class _coconut_data_fields_ListOf(_coconut.typing.Tuple['L', '_coconut.typing.Sequence[_coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #59 (line in Coconut source)
        __match_args__ = ('ann', 'items')  #59 (line in Coconut source)
        def __new__(cls, ann: 'L', items: '_coconut.typing.Sequence[_coconut_typevar_A_1]'):  #59 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def ann(self) -> 'L':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def items(self) -> '_coconut.typing.Sequence[_coconut_typevar_A_1]':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    class _coconut_data_fields_ListOf(_coconut.NamedTuple("ListOf", [("ann", 'L'), ("items", '_coconut.typing.Sequence[_coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #59 (line in Coconut source)
        __slots__ = ()  #59 (line in Coconut source)
@deriving(Ord, Functor)  #58 (line in Coconut source)
class ListOf(_coconut_data_fields_ListOf[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #59 (line in Coconut source)
    """
    data ListOf a = ListOf SrcSpanInfo [a]
    """  #62 (line in Coconut source)


    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('ann', 'items')  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        ann: L  #59 (line in Coconut source)
        items: _coconut.typing.Sequence[_coconut_typevar_A_1]  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ann, items,) = _coconut.data_field_getters(2)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ann', 'items'))  #59 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #65 (line in Coconut source)

def unListOf(xs: ListOf[_coconut_typevar_A_2]) -> _coconut.typing.Sequence[_coconut_typevar_A_2]:  #65 (line in Coconut source)
    """
    unListOf :: ListOf a -> [a]
    """  #68 (line in Coconut source)
    return xs.items  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unListOf)  #65 (line in Coconut source)


_coconut_typevar_L_0 = _coconut.typing.TypeVar("_coconut_typevar_L_0", infer_variance=True)  #73 (line in Coconut source)
if TYPE_CHECKING:  #73 (line in Coconut source)
    class _coconut_data_fields_PragmasAndModuleName(_coconut.typing.Tuple['_coconut_typevar_L_0', '_coconut.typing.Sequence[ModulePragma[_coconut_typevar_L_0]]', 'Maybe[ModuleName[_coconut_typevar_L_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_L_0]):  #73 (line in Coconut source)
        __match_args__ = ('ann', 'pragmas', 'name')  #73 (line in Coconut source)
        def __new__(cls,  #73 (line in Coconut source)
            ann: '_coconut_typevar_L_0',  #74 (line in Coconut source)
            pragmas: '_coconut.typing.Sequence[ModulePragma[_coconut_typevar_L_0]]',  #75 (line in Coconut source)
            name: 'Maybe[ModuleName[_coconut_typevar_L_0]]'):  #76 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #73 (line in Coconut source)
        @_coconut.property  #73 (line in Coconut source)
        def ann(self) -> '_coconut_typevar_L_0':  #73 (line in Coconut source)
            raise _coconut.NotImplementedError()  #73 (line in Coconut source)
        @_coconut.property  #73 (line in Coconut source)
        def pragmas(self) -> '_coconut.typing.Sequence[ModulePragma[_coconut_typevar_L_0]]':  #73 (line in Coconut source)
            raise _coconut.NotImplementedError()  #73 (line in Coconut source)
        @_coconut.property  #73 (line in Coconut source)
        def name(self) -> 'Maybe[ModuleName[_coconut_typevar_L_0]]':  #73 (line in Coconut source)
            raise _coconut.NotImplementedError()  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    class _coconut_data_fields_PragmasAndModuleName(_coconut.NamedTuple("PragmasAndModuleName", [("ann", '_coconut_typevar_L_0'), ("pragmas", '_coconut.typing.Sequence[ModulePragma[_coconut_typevar_L_0]]'), ("name", 'Maybe[ModuleName[_coconut_typevar_L_0]]')]), _coconut.typing.Generic[_coconut_typevar_L_0]):  #73 (line in Coconut source)
        __slots__ = ()  #73 (line in Coconut source)
@deriving(Ord, Functor)  #72 (line in Coconut source)
class PragmasAndModuleName(_coconut_data_fields_PragmasAndModuleName[_coconut_typevar_L_0], _coconut.typing.Generic[_coconut_typevar_L_0]):  #73 (line in Coconut source)
    """
    data PragmasAndModuleName l = PragmasAndModuleName l [ModulePragma l] (Maybe (ModuleName l))
    """  #80 (line in Coconut source)


    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('ann', 'pragmas', 'name')  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        ann: _coconut_typevar_L_0  #73 (line in Coconut source)
        pragmas: _coconut.typing.Sequence[ModulePragma[_coconut_typevar_L_0]]  #73 (line in Coconut source)
        name: Maybe[ModuleName[_coconut_typevar_L_0]]  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ann, pragmas, name,) = _coconut.data_field_getters(3)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ann', 'pragmas', 'name'))  #73 (line in Coconut source)

_coconut_typevar_L_1 = _coconut.typing.TypeVar("_coconut_typevar_L_1", infer_variance=True)  #84 (line in Coconut source)
if TYPE_CHECKING:  #84 (line in Coconut source)
    class _coconut_data_fields_PragmasAndModuleHead(_coconut.typing.Tuple['_coconut_typevar_L_1', '_coconut.typing.Sequence[ModulePragma[_coconut_typevar_L_1]]', 'Maybe[ModuleHead[_coconut_typevar_L_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_L_1]):  #84 (line in Coconut source)
        __match_args__ = ('ann', 'pragmas', 'head')  #84 (line in Coconut source)
        def __new__(cls,  #84 (line in Coconut source)
            ann: '_coconut_typevar_L_1',  #85 (line in Coconut source)
            pragmas: '_coconut.typing.Sequence[ModulePragma[_coconut_typevar_L_1]]',  #86 (line in Coconut source)
            head: 'Maybe[ModuleHead[_coconut_typevar_L_1]]'):  #87 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #84 (line in Coconut source)
        @_coconut.property  #84 (line in Coconut source)
        def ann(self) -> '_coconut_typevar_L_1':  #84 (line in Coconut source)
            raise _coconut.NotImplementedError()  #84 (line in Coconut source)
        @_coconut.property  #84 (line in Coconut source)
        def pragmas(self) -> '_coconut.typing.Sequence[ModulePragma[_coconut_typevar_L_1]]':  #84 (line in Coconut source)
            raise _coconut.NotImplementedError()  #84 (line in Coconut source)
        @_coconut.property  #84 (line in Coconut source)
        def head(self) -> 'Maybe[ModuleHead[_coconut_typevar_L_1]]':  #84 (line in Coconut source)
            raise _coconut.NotImplementedError()  #84 (line in Coconut source)
else:  #84 (line in Coconut source)
    class _coconut_data_fields_PragmasAndModuleHead(_coconut.NamedTuple("PragmasAndModuleHead", [("ann", '_coconut_typevar_L_1'), ("pragmas", '_coconut.typing.Sequence[ModulePragma[_coconut_typevar_L_1]]'), ("head", 'Maybe[ModuleHead[_coconut_typevar_L_1]]')]), _coconut.typing.Generic[_coconut_typevar_L_1]):  #84 (line in Coconut source)
        __slots__ = ()  #84 (line in Coconut source)
@deriving(Ord, Functor)  #83 (line in Coconut source)
class PragmasAndModuleHead(_coconut_data_fields_PragmasAndModuleHead[_coconut_typevar_L_1], _coconut.typing.Generic[_coconut_typevar_L_1]):  #84 (line in Coconut source)
    """
    data PragmasAndModuleHead l = PragmasAndModuleHead l [ModulePragma l] (Maybe (ModuleHead l))
    """  #91 (line in Coconut source)


    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ('ann', 'pragmas', 'head')  #84 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        ann: _coconut_typevar_L_1  #84 (line in Coconut source)
        pragmas: _coconut.typing.Sequence[ModulePragma[_coconut_typevar_L_1]]  #84 (line in Coconut source)
        head: Maybe[ModuleHead[_coconut_typevar_L_1]]  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #84 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ann, pragmas, head,) = _coconut.data_field_getters(3)  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ann', 'pragmas', 'head'))  #84 (line in Coconut source)

_coconut_typevar_L_2 = _coconut.typing.TypeVar("_coconut_typevar_L_2", infer_variance=True)  #95 (line in Coconut source)
if TYPE_CHECKING:  #95 (line in Coconut source)
    class _coconut_data_fields_ModuleHeadAndImports(_coconut.typing.Tuple['_coconut_typevar_L_2', '_coconut.typing.Sequence[ModulePragma[_coconut_typevar_L_2]]', 'Maybe[ModuleHead[_coconut_typevar_L_2]]', '_coconut.typing.Sequence[ImportDecl[_coconut_typevar_L_2]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_L_2]):  #95 (line in Coconut source)
        __match_args__ = ('ann', 'pragmas', 'head', 'imports')  #95 (line in Coconut source)
        def __new__(cls,  #95 (line in Coconut source)
            ann: '_coconut_typevar_L_2',  #96 (line in Coconut source)
            pragmas: '_coconut.typing.Sequence[ModulePragma[_coconut_typevar_L_2]]',  #97 (line in Coconut source)
            head: 'Maybe[ModuleHead[_coconut_typevar_L_2]]',  #98 (line in Coconut source)
            imports: '_coconut.typing.Sequence[ImportDecl[_coconut_typevar_L_2]]'):  #99 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #95 (line in Coconut source)
        @_coconut.property  #95 (line in Coconut source)
        def ann(self) -> '_coconut_typevar_L_2':  #95 (line in Coconut source)
            raise _coconut.NotImplementedError()  #95 (line in Coconut source)
        @_coconut.property  #95 (line in Coconut source)
        def pragmas(self) -> '_coconut.typing.Sequence[ModulePragma[_coconut_typevar_L_2]]':  #95 (line in Coconut source)
            raise _coconut.NotImplementedError()  #95 (line in Coconut source)
        @_coconut.property  #95 (line in Coconut source)
        def head(self) -> 'Maybe[ModuleHead[_coconut_typevar_L_2]]':  #95 (line in Coconut source)
            raise _coconut.NotImplementedError()  #95 (line in Coconut source)
        @_coconut.property  #95 (line in Coconut source)
        def imports(self) -> '_coconut.typing.Sequence[ImportDecl[_coconut_typevar_L_2]]':  #95 (line in Coconut source)
            raise _coconut.NotImplementedError()  #95 (line in Coconut source)
else:  #95 (line in Coconut source)
    class _coconut_data_fields_ModuleHeadAndImports(_coconut.NamedTuple("ModuleHeadAndImports", [("ann", '_coconut_typevar_L_2'), ("pragmas", '_coconut.typing.Sequence[ModulePragma[_coconut_typevar_L_2]]'), ("head", 'Maybe[ModuleHead[_coconut_typevar_L_2]]'), ("imports", '_coconut.typing.Sequence[ImportDecl[_coconut_typevar_L_2]]')]), _coconut.typing.Generic[_coconut_typevar_L_2]):  #95 (line in Coconut source)
        __slots__ = ()  #95 (line in Coconut source)
@deriving(Ord, Functor)  #94 (line in Coconut source)
class ModuleHeadAndImports(_coconut_data_fields_ModuleHeadAndImports[_coconut_typevar_L_2], _coconut.typing.Generic[_coconut_typevar_L_2]):  #95 (line in Coconut source)
    """
    data ModuleHeadAndImports l = ModuleHeadAndImports l [ModulePragma l] (Maybe (ModuleHead l)) [ImportDecl l]
    """  #103 (line in Coconut source)


    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('ann', 'pragmas', 'head', 'imports')  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        ann: _coconut_typevar_L_2  #95 (line in Coconut source)
        pragmas: _coconut.typing.Sequence[ModulePragma[_coconut_typevar_L_2]]  #95 (line in Coconut source)
        head: Maybe[ModuleHead[_coconut_typevar_L_2]]  #95 (line in Coconut source)
        imports: _coconut.typing.Sequence[ImportDecl[_coconut_typevar_L_2]]  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ann, pragmas, head, imports,) = _coconut.data_field_getters(4)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ann', 'pragmas', 'head', 'imports'))  #95 (line in Coconut source)

@_coconut_tco  #106 (line in Coconut source)
def _pragmas(found: T.Any) -> ListOf[ModulePragma[L]]:  #106 (line in Coconut source)
    """
    toListOf
    """  #109 (line in Coconut source)
    _coconut_where_pragmas_0, _coconut_where_points_0, _coconut_where_l_0 = found  #111 (line in Coconut source)


    return _coconut_tail_call_of(ListOf)(infoSpan(_coconut_where_l_0.srcInfoSpan, _coconut_where_points_0), _coconut_where_pragmas_0)  #110 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pragmas)  #106 (line in Coconut source)


def _over_all(found: T.Any, *more: Maybe[L]) -> L:  #114 (line in Coconut source)
    """An annotation for the pragmas and what comes after them."""  #115 (line in Coconut source)
    return reduce(combSpanMaybe, more, (_coconut_op_U3c_U2a_U2a)(found[2], found[1]))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_over_all)  #114 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def _with_name(found: T.Any) -> PragmasAndModuleName[L]:  #119 (line in Coconut source)
    _coconut_where_pragmas_1, _coconut_where_name_0 = found  #122 (line in Coconut source)


    return _coconut_tail_call_of(PragmasAndModuleName)(_over_all(_coconut_where_pragmas_1, (fmap)(((lambda _coconut_obj: _coconut_obj.ann) if TYPE_CHECKING else _coconut.operator.attrgetter("ann")), _coconut_where_name_0)), _coconut_where_pragmas_1[0], _coconut_where_name_0)  #120 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_name)  #119 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def _with_head(found: T.Any) -> PragmasAndModuleHead[L]:  #125 (line in Coconut source)
    _coconut_where_pragmas_2, _coconut_where_head_0 = found  #128 (line in Coconut source)


    return _coconut_tail_call_of(PragmasAndModuleHead)(_over_all(_coconut_where_pragmas_2, (fmap)(((lambda _coconut_obj: _coconut_obj.ann) if TYPE_CHECKING else _coconut.operator.attrgetter("ann")), _coconut_where_head_0)), _coconut_where_pragmas_2[0], _coconut_where_head_0)  #126 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_head)  #125 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def _with_imports(found: T.Any) -> ModuleHeadAndImports[L]:  #131 (line in Coconut source)
    _coconut_where_pragmas_3, _coconut_where_head_1, _coconut_where_imports_0 = found  #141 (line in Coconut source)


    #: The parser of each type, and whether it has operators to put right.
    return _coconut_tail_call_of(ModuleHeadAndImports)(  #132 (line in Coconut source)
            _over_all(  #133 (line in Coconut source)
                _coconut_where_pragmas_3, (fmap)(((lambda _coconut_obj: _coconut_obj.ann) if TYPE_CHECKING else _coconut.operator.attrgetter("ann")), _coconut_where_head_1), (fmap)(lambda x: (_coconut_op_U3c_U2a_U2a)(x[2], x[1]), _coconut_where_imports_0)), _coconut_where_pragmas_3[0],  #134 (line in Coconut source)
            _coconut_where_head_1, _coconut_where_imports_0.x[0] if (isinstance)(_coconut_where_imports_0, Just) else [])  #138 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_imports)  #131 (line in Coconut source)


_PARSERS: _coconut.typing.Sequence[((_coconut.typing.Tuple[T.Any, P[T.Any], bool]))] = [  #145 (line in Coconut source)
    (AnyModule, mparseModule, True),  #146 (line in Coconut source)
    (Exp, mparseExp, True),  #147 (line in Coconut source)
    (Stmt, mparseStmt, True),  #148 (line in Coconut source)
    (Pat, mparsePat, True),  #149 (line in Coconut source)
    (Decl, mparseDecl, True),  #150 (line in Coconut source)
    (Type, mparseType, False),  #151 (line in Coconut source)
    (ImportDecl, mparseImportDecl, False)]  #152 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #145 (line in Coconut source)
_STARTS: _coconut.typing.Sequence[((_coconut.typing.Tuple[T.Any, P[T.Any]]))] = [  #154 (line in Coconut source)
    (ListOf, ngparseModulePragmas.__fmap__(_pragmas)),  #155 (line in Coconut source)
    (PragmasAndModuleName, ngparsePragmasAndModuleName.__fmap__(_with_name)),  #156 (line in Coconut source)
    (PragmasAndModuleHead, ngparsePragmasAndModuleHead.__fmap__(_with_head)),  #157 (line in Coconut source)
    (ModuleHeadAndImports, ngparseModuleHeadAndImports.__fmap__(_with_imports))]  #158 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #154 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def _parser_of(tp: T.Any, fixities: Maybe[_coconut.typing.Sequence[Fixity]]) -> P[T.Any]:  #162 (line in Coconut source)
    """
    class Parseable ast where
        parser :: Maybe [Fixity] -> P ast
    """  #166 (line in Coconut source)
    whole, args = type_parts(unalias(tp))  #167 (line in Coconut source)
    if whole is NonGreedy:  #168 (line in Coconut source)
        inner = type_parts(unalias(args[0]))[0]  #169 (line in Coconut source)
        return _coconut_tail_call_of(next((p for t, p in _STARTS if t is inner)).__fmap__)(NonGreedy)  #170 (line in Coconut source)
    found = next(((p, f) for t, p, f in _PARSERS if t == tp or t is whole), None)  #171 (line in Coconut source)
    if found is None:  #172 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"parse: {tp} isn't a type that can be parsed")  #173 (line in Coconut source)
    parser, operators = found  #174 (line in Coconut source)
    if operators and (isinstance)(fixities, Just):  #177 (line in Coconut source)
        return _coconut_tail_call_of(parser.__bind__)(lambda x: P(_coconut_partial(_resolved, fixities.x, x)))  #176 (line in Coconut source)
    return parser  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parser_of)  #162 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def _resolved(fixities: _coconut.typing.Sequence[Fixity], node: T.Any, s: ParseState) -> (_coconut.typing.Tuple[T.Any, ParseState]):  #182 (line in Coconut source)
    """
    normalParser
    """  #185 (line in Coconut source)
    try:  #186 (line in Coconut source)
        return (fixed(fixities, node), s)  #187 (line in Coconut source)
    except Ambiguous:  #188 (line in Coconut source)
        return _coconut_tail_call_of(failing)(s, "Ambiguous infix expression", noLoc)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolved)  #182 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #192 (line in Coconut source)

@_coconut_tco  #199 (line in Coconut source)
def parse(tp: TypeForm[_coconut_typevar_A_3], text: str) -> ParseResult[_coconut_typevar_A_3]:  #192 (line in Coconut source)
    """
    class Parseable ast where
        parse :: String -> ParseResult ast
    -- the type comes first: Exp, Pat, Type, Decl, Stmt, ImportDecl, or AnyModule,
    --  or for the start of a file, type NonGreedy[ListOf[ModulePragma]] or that
    --  of a PragmasAndModuleName, PragmasAndModuleHead, or ModuleHeadAndImports
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(parseWithMode)(tp, defaultParseMode, text)  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse)  #192 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #203 (line in Coconut source)

@_coconut_tco  #207 (line in Coconut source)
def parseWithMode(tp: TypeForm[_coconut_typevar_A_4], mode: ParseMode, text: str) -> ParseResult[_coconut_typevar_A_4]:  #203 (line in Coconut source)
    """
    class Parseable ast where
        parseWithMode :: ParseMode -> String -> ParseResult ast
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(runParserWithMode)(mode, _parser_of(tp, mode.fixities), text)  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseWithMode)  #203 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #211 (line in Coconut source)

@_coconut_tco  #219 (line in Coconut source)
def parseWithComments(  #211 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_5],  #212 (line in Coconut source)
    mode: ParseMode,  #213 (line in Coconut source)
    text: str  #214 (line in Coconut source)
    ) -> ParseResult[(_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut.typing.Sequence[Comment]])]:  #215 (line in Coconut source)
    """
    class Parseable ast where
        parseWithComments :: ParseMode -> String -> ParseResult (ast, [Comment])
    """  #219 (line in Coconut source)
    return _coconut_tail_call_of(runParserWithModeComments)(mode, _parser_of(tp, mode.fixities), text)  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseWithComments)  #211 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def getTopPragmas(text: str) -> ParseResult[_coconut.typing.Sequence[ModulePragma[L]]]:  #223 (line in Coconut source)
    """
    getTopPragmas :: String -> ParseResult [ModulePragma SrcSpanInfo]
    """  #226 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[ModulePragma[L]]  #227 (line in Coconut source)
    return _coconut_tail_call_of(runParserWithMode)(  #227 (line in Coconut source)
        defaultParseMode,  #228 (line in Coconut source)
        ngparseModulePragmas.__fmap__(lambda found: T.cast(_coconut.Annotated['_coconut.typing.Sequence[ModulePragma[L]]', _coconut_type_expr_0], found[0])),  #229 (line in Coconut source)
        text)  #230 (line in Coconut source)


# For each type:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getTopPragmas)  #223 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def parseModule(text: str) -> ParseResult[AnyModule[L]]:  #237 (line in Coconut source)
    """
    parseModule :: String -> ParseResult (Module SrcSpanInfo)
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of(parse)(T.cast(T.Any, AnyModule), text)  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseModule)  #237 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def parseModuleWithMode(mode: ParseMode, text: str) -> ParseResult[AnyModule[L]]:  #244 (line in Coconut source)
    """
    parseModuleWithMode :: ParseMode -> String -> ParseResult (Module SrcSpanInfo)
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(parseWithMode)(T.cast(T.Any, AnyModule), mode, text)  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseModuleWithMode)  #244 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def parseModuleWithComments(  #251 (line in Coconut source)
    mode: ParseMode,  #252 (line in Coconut source)
    text: str  #253 (line in Coconut source)
    ) -> ParseResult[(_coconut.typing.Tuple[AnyModule[L], _coconut.typing.Sequence[Comment]])]:  #254 (line in Coconut source)
    """
    parseModuleWithComments :: ParseMode -> String -> ParseResult (Module SrcSpanInfo, [Comment])
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(parseWithComments)(T.cast(T.Any, AnyModule), mode, text)  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseModuleWithComments)  #251 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def parseExp(text: str) -> ParseResult[Exp[L]]:  #261 (line in Coconut source)
    """
    parseExp :: String -> ParseResult (Exp SrcSpanInfo)
    """  #264 (line in Coconut source)
    return _coconut_tail_call_of(parse)(T.cast(T.Any, Exp), text)  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseExp)  #261 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def parseExpWithMode(mode: ParseMode, text: str) -> ParseResult[Exp[L]]:  #268 (line in Coconut source)
    """
    parseExpWithMode :: ParseMode -> String -> ParseResult (Exp SrcSpanInfo)
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(parseWithMode)(T.cast(T.Any, Exp), mode, text)  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseExpWithMode)  #268 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def parseExpWithComments(  #275 (line in Coconut source)
    mode: ParseMode,  #276 (line in Coconut source)
    text: str  #277 (line in Coconut source)
    ) -> ParseResult[(_coconut.typing.Tuple[Exp[L], _coconut.typing.Sequence[Comment]])]:  #278 (line in Coconut source)
    """
    parseExpWithComments :: ParseMode -> String -> ParseResult (Exp SrcSpanInfo, [Comment])
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of(parseWithComments)(T.cast(T.Any, Exp), mode, text)  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseExpWithComments)  #275 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def parseStmt(text: str) -> ParseResult[Stmt[L]]:  #285 (line in Coconut source)
    """
    parseStmt :: String -> ParseResult (Stmt SrcSpanInfo)
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(parse)(T.cast(T.Any, Stmt), text)  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseStmt)  #285 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def parseStmtWithMode(mode: ParseMode, text: str) -> ParseResult[Stmt[L]]:  #292 (line in Coconut source)
    """
    parseStmtWithMode :: ParseMode -> String -> ParseResult (Stmt SrcSpanInfo)
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(parseWithMode)(T.cast(T.Any, Stmt), mode, text)  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseStmtWithMode)  #292 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def parseStmtWithComments(  #299 (line in Coconut source)
    mode: ParseMode,  #300 (line in Coconut source)
    text: str  #301 (line in Coconut source)
    ) -> ParseResult[(_coconut.typing.Tuple[Stmt[L], _coconut.typing.Sequence[Comment]])]:  #302 (line in Coconut source)
    """
    parseStmtWithComments :: ParseMode -> String -> ParseResult (Stmt SrcSpanInfo, [Comment])
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(parseWithComments)(T.cast(T.Any, Stmt), mode, text)  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseStmtWithComments)  #299 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def parsePat(text: str) -> ParseResult[Pat[L]]:  #309 (line in Coconut source)
    """
    parsePat :: String -> ParseResult (Pat SrcSpanInfo)
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of(parse)(T.cast(T.Any, Pat), text)  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsePat)  #309 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def parsePatWithMode(mode: ParseMode, text: str) -> ParseResult[Pat[L]]:  #316 (line in Coconut source)
    """
    parsePatWithMode :: ParseMode -> String -> ParseResult (Pat SrcSpanInfo)
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(parseWithMode)(T.cast(T.Any, Pat), mode, text)  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsePatWithMode)  #316 (line in Coconut source)


@_coconut_tco  #323 (line in Coconut source)
def parsePatWithComments(  #323 (line in Coconut source)
    mode: ParseMode,  #324 (line in Coconut source)
    text: str  #325 (line in Coconut source)
    ) -> ParseResult[(_coconut.typing.Tuple[Pat[L], _coconut.typing.Sequence[Comment]])]:  #326 (line in Coconut source)
    """
    parsePatWithComments :: ParseMode -> String -> ParseResult (Pat SrcSpanInfo, [Comment])
    """  #329 (line in Coconut source)
    return _coconut_tail_call_of(parseWithComments)(T.cast(T.Any, Pat), mode, text)  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsePatWithComments)  #323 (line in Coconut source)


@_coconut_tco  #333 (line in Coconut source)
def parseDecl(text: str) -> ParseResult[Decl[L]]:  #333 (line in Coconut source)
    """
    parseDecl :: String -> ParseResult (Decl SrcSpanInfo)
    """  #336 (line in Coconut source)
    return _coconut_tail_call_of(parse)(T.cast(T.Any, Decl), text)  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseDecl)  #333 (line in Coconut source)


@_coconut_tco  #340 (line in Coconut source)
def parseDeclWithMode(mode: ParseMode, text: str) -> ParseResult[Decl[L]]:  #340 (line in Coconut source)
    """
    parseDeclWithMode :: ParseMode -> String -> ParseResult (Decl SrcSpanInfo)
    """  #343 (line in Coconut source)
    return _coconut_tail_call_of(parseWithMode)(T.cast(T.Any, Decl), mode, text)  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseDeclWithMode)  #340 (line in Coconut source)


@_coconut_tco  #347 (line in Coconut source)
def parseDeclWithComments(  #347 (line in Coconut source)
    mode: ParseMode,  #348 (line in Coconut source)
    text: str  #349 (line in Coconut source)
    ) -> ParseResult[(_coconut.typing.Tuple[Decl[L], _coconut.typing.Sequence[Comment]])]:  #350 (line in Coconut source)
    """
    parseDeclWithComments :: ParseMode -> String -> ParseResult (Decl SrcSpanInfo, [Comment])
    """  #353 (line in Coconut source)
    return _coconut_tail_call_of(parseWithComments)(T.cast(T.Any, Decl), mode, text)  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseDeclWithComments)  #347 (line in Coconut source)


@_coconut_tco  #357 (line in Coconut source)
def parseType(text: str) -> ParseResult[Type[L]]:  #357 (line in Coconut source)
    """
    parseType :: String -> ParseResult (Type SrcSpanInfo)
    """  #360 (line in Coconut source)
    return _coconut_tail_call_of(parse)(T.cast(T.Any, Type), text)  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseType)  #357 (line in Coconut source)


@_coconut_tco  #364 (line in Coconut source)
def parseTypeWithMode(mode: ParseMode, text: str) -> ParseResult[Type[L]]:  #364 (line in Coconut source)
    """
    parseTypeWithMode :: ParseMode -> String -> ParseResult (Type SrcSpanInfo)
    """  #367 (line in Coconut source)
    return _coconut_tail_call_of(parseWithMode)(T.cast(T.Any, Type), mode, text)  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTypeWithMode)  #364 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def parseTypeWithComments(  #371 (line in Coconut source)
    mode: ParseMode,  #372 (line in Coconut source)
    text: str  #373 (line in Coconut source)
    ) -> ParseResult[(_coconut.typing.Tuple[Type[L], _coconut.typing.Sequence[Comment]])]:  #374 (line in Coconut source)
    """
    parseTypeWithComments :: ParseMode -> String -> ParseResult (Type SrcSpanInfo, [Comment])
    """  #377 (line in Coconut source)
    return _coconut_tail_call_of(parseWithComments)(T.cast(T.Any, Type), mode, text)  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTypeWithComments)  #371 (line in Coconut source)


@_coconut_tco  #381 (line in Coconut source)
def parseImportDecl(text: str) -> ParseResult[ImportDecl[L]]:  #381 (line in Coconut source)
    """
    parseImportDecl :: String -> ParseResult (ImportDecl SrcSpanInfo)
    """  #384 (line in Coconut source)
    return _coconut_tail_call_of(parse)(T.cast(T.Any, ImportDecl), text)  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseImportDecl)  #381 (line in Coconut source)


@_coconut_tco  #388 (line in Coconut source)
def parseImportDeclWithMode(mode: ParseMode, text: str) -> ParseResult[ImportDecl[L]]:  #388 (line in Coconut source)
    """
    parseImportDeclWithMode :: ParseMode -> String -> ParseResult (ImportDecl SrcSpanInfo)
    """  #391 (line in Coconut source)
    return _coconut_tail_call_of(parseWithMode)(T.cast(T.Any, ImportDecl), mode, text)  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseImportDeclWithMode)  #388 (line in Coconut source)


@_coconut_tco  #395 (line in Coconut source)
def parseImportDeclWithComments(  #395 (line in Coconut source)
    mode: ParseMode,  #396 (line in Coconut source)
    text: str  #397 (line in Coconut source)
    ) -> ParseResult[(_coconut.typing.Tuple[ImportDecl[L], _coconut.typing.Sequence[Comment]])]:  #398 (line in Coconut source)
    """
    parseImportDeclWithComments :: ParseMode -> String -> ParseResult (ImportDecl SrcSpanInfo, [Comment])
    """  #401 (line in Coconut source)
    return _coconut_tail_call_of(parseWithComments)(T.cast(T.Any, ImportDecl), mode, text)  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseImportDeclWithComments)  #395 (line in Coconut source)


__all__ = [  #405 (line in Coconut source)
    "defaultParseMode",  #406 (line in Coconut source)
    "fromParseResult",  #407 (line in Coconut source)
    "getTopPragmas",  #408 (line in Coconut source)
    "ListOf",  #409 (line in Coconut source)
    "ModuleHeadAndImports",  #410 (line in Coconut source)
    "NonGreedy",  #411 (line in Coconut source)
    "parse",  #412 (line in Coconut source)
    "parseDecl",  #413 (line in Coconut source)
    "parseDeclWithComments",  #414 (line in Coconut source)
    "parseDeclWithMode",  #415 (line in Coconut source)
    "parseExp",  #416 (line in Coconut source)
    "parseExpWithComments",  #417 (line in Coconut source)
    "parseExpWithMode",  #418 (line in Coconut source)
    "ParseFailed",  #419 (line in Coconut source)
    "parseImportDecl",  #420 (line in Coconut source)
    "parseImportDeclWithComments",  #421 (line in Coconut source)
    "parseImportDeclWithMode",  #422 (line in Coconut source)
    "ParseMode",  #423 (line in Coconut source)
    "parseModule",  #424 (line in Coconut source)
    "parseModuleWithComments",  #425 (line in Coconut source)
    "parseModuleWithMode",  #426 (line in Coconut source)
    "ParseOk",  #427 (line in Coconut source)
    "parsePat",  #428 (line in Coconut source)
    "parsePatWithComments",  #429 (line in Coconut source)
    "parsePatWithMode",  #430 (line in Coconut source)
    "ParseResult",  #431 (line in Coconut source)
    "parseStmt",  #432 (line in Coconut source)
    "parseStmtWithComments",  #433 (line in Coconut source)
    "parseStmtWithMode",  #434 (line in Coconut source)
    "parseType",  #435 (line in Coconut source)
    "parseTypeWithComments",  #436 (line in Coconut source)
    "parseTypeWithMode",  #437 (line in Coconut source)
    "parseWithComments",  #438 (line in Coconut source)
    "parseWithMode",  #439 (line in Coconut source)
    "PragmasAndModuleHead",  #440 (line in Coconut source)
    "PragmasAndModuleName",  #441 (line in Coconut source)
    "unListOf"]  #442 (line in Coconut source)
