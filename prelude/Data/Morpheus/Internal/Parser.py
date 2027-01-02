#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9f9b6092

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/Morpheus/Internal/Parser.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Morpheus.Internal.Parser: requests and schemas, from bytes, with
Megaparsec. Its errors name the parsers that they're labelled with here.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import liftA2  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.operators import _coconut_op_U24_U3e  #9 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U24_U3e  #9 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a_U3e  #9 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a  #9 (line in Coconut source)
from prelude.base.operators import _coconut_op_U2a_U3e  #9 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #9 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Left  #17 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import Right  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
import prelude.Data.Aeson as _A  #18 (line in Coconut source)
from prelude.base.foldable import toList  #19 (line in Coconut source)
from prelude.Data.Maybe import listToMaybe  #20 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Argument  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Arguments  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import ArgumentsDefinition  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import BaseType  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DataEnum  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DataInputObject  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DataInterface  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DataObject  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DataUnion  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DefaultInputValue  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Directive  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DirectiveDefinition  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DirectiveLocation  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Directives  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Enum  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import EnumValue  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import ExecutableDocument  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Field  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import FieldArgs  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import FieldDefinition  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import FieldsDefinition  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Fragment  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import InlineFragment  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import List  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Null  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Object  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Operation  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import OperationType  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import RawDirectiveDefinition  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import RawSchemaDefinition  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import RawType  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import RawTypeDefinition  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import RootOperation  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Scalar  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Schema  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import SchemaDefinition  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Selection  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import SelectionField  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import SelectionSet  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Selections  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Spread  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import TypeContent  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import TypeDefinition  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import TypeList  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import TypeRef  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import TypeWrapper  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import UnionMember  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Value  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Variable  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import VariableValue  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import buildSchema  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import decodeScientific  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import directiveLocations  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import fromElems  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import mkScalar  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import replaceValue  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import toArguments  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import toArgumentsDefinition  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import toDirectives  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import toDirectivesDefinition  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import toFields  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import toFragments  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import toUnionMembers  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import toVariables  #21 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import GQLError  #87 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import Position  #87 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import Ref  #87 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import asError  #87 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import at  #87 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import quoted  #87 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import Failure  #95 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import GQLResult  #95 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import Success  #95 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import failed  #95 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import failedAll  #95 (line in Coconut source)
from prelude.Text.Megaparsec import Parsec  #98 (line in Coconut source)
from prelude.Text.Megaparsec import Tokens  #98 (line in Coconut source)
from prelude.Text.Megaparsec import attachSourcePos  #98 (line in Coconut source)
from prelude.Text.Megaparsec import between  #98 (line in Coconut source)
from prelude.Text.Megaparsec import choice  #98 (line in Coconut source)
from prelude.Text.Megaparsec import eof  #98 (line in Coconut source)
from prelude.Text.Megaparsec import getSourcePos  #98 (line in Coconut source)
from prelude.Text.Megaparsec import lazy  #98 (line in Coconut source)
from prelude.Text.Megaparsec import many  #98 (line in Coconut source)
from prelude.Text.Megaparsec import manyTill  #98 (line in Coconut source)
from prelude.Text.Megaparsec import _coconut_op_U3c_U3f_U3e  #98 (line in Coconut source)
from prelude.Text.Megaparsec import optional  #98 (line in Coconut source)
from prelude.Text.Megaparsec import parse  #98 (line in Coconut source)
from prelude.Text.Megaparsec import satisfy  #98 (line in Coconut source)
from prelude.Text.Megaparsec import sepBy  #98 (line in Coconut source)
from prelude.Text.Megaparsec import sepBy1  #98 (line in Coconut source)
from prelude.Text.Megaparsec import sepEndBy  #98 (line in Coconut source)
from prelude.Text.Megaparsec import takeWhile1P  #98 (line in Coconut source)
from prelude.Text.Megaparsec import takeWhileP  #98 (line in Coconut source)
from prelude.Text.Megaparsec import try_  #98 (line in Coconut source)
from prelude.Text.Megaparsec import unexpected  #98 (line in Coconut source)
from prelude.Text.Megaparsec.Byte import char  #103 (line in Coconut source)
from prelude.Text.Megaparsec.Byte import string  #103 (line in Coconut source)
from prelude.Text.Megaparsec.Byte import space1  #103 (line in Coconut source)
from prelude.Text.Megaparsec.Byte.Lexer import scientific  #104 (line in Coconut source)
from prelude.Text.Megaparsec.Error import ParseErrorBundle  #105 (line in Coconut source)
from prelude.Text.Megaparsec.Error import errorOffset  #105 (line in Coconut source)
from prelude.Text.Megaparsec.Error import parseErrorPretty  #105 (line in Coconut source)
from prelude.util import curried  #106 (line in Coconut source)


# Running parsers:


class _Stop(Exception):  #112 (line in Coconut source)
    """Something is wrong that no other parser could do anything about."""  #113 (line in Coconut source)

    def __init__(self, errors: _coconut.typing.Sequence[GQLError]) -> None:  #115 (line in Coconut source)
        super().__init__(errors)  #116 (line in Coconut source)
        self.errors = errors  #117 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #117 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #117 (line in Coconut source)

if TYPE_CHECKING:  #120 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #120 (line in Coconut source)
    @_coconut_tco  #120 (line in Coconut source)
    def _lifted(found: GQLResult[_coconut_typevar_A_0]) -> Parsec[_coconut_typevar_A_0]:  #120 (line in Coconut source)
        """Haskell's `lift`, into a parser over a Result."""  #120 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #120 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.unhandled_data_type(Success, 2)[0] or Success) or _coconut.isinstance(found, _coconut.unhandled_data_type(Failure, 1)[0] or Failure):  #120 (line in Coconut source)
                pass  #120 (line in Coconut source)
            else:  #120 (line in Coconut source)
                _coconut.match_must_be_total(found)  #120 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Success, 'Success', 2)  # type: _coconut_matched_fields  #123 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Failure, 'Failure', 1)  # type: _coconut_matched_fields  #124 (line in Coconut source)
        if _coconut.isinstance(found, Success):  #123 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Success)(found))[0]  #123 (line in Coconut source)
            return pure(x)  #123 (line in Coconut source)
        if _coconut.isinstance(found, Failure):  #124 (line in Coconut source)
            errors = _coconut.data_fields_tuple(_coconut.fields_of(Failure)(found))[0]  #124 (line in Coconut source)
            raise _Stop(errors)  #125 (line in Coconut source)


        raise _coconut.NotImplementedError  #120 (line in Coconut source)
else:  #120 (line in Coconut source)
    @_coconut_tco  #120 (line in Coconut source)
    @_coconut_match_params('1 found')  #120 (line in Coconut source)
    def _lifted(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #120 (line in Coconut source)
        """Haskell's `lift`, into a parser over a Result."""  #120 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #120 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #120 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #120 (line in Coconut source)
        if not _coconut_match_check_0:  #123 (line in Coconut source)
            if _coconut_match_args_len == 1:  #123 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #123 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Success if TYPE_CHECKING or _coconut_type(Success) is _coconut_type else _coconut_checkable(Success)):  #123 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Success, 'Success', 2)  # type: _coconut_matched_fields  #123 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #123 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #123 (line in Coconut source)
                        if not _coconut_match_kwargs:  #123 (line in Coconut source)
                            _coconut_match_check_0 = True  #123 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #123 (line in Coconut source)
                        _coconut_match_check_0 = None  #123 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Success, 'Success', 2, ())  #123 (line in Coconut source)
            if _coconut_match_check_0:  #123 (line in Coconut source)
                x = _coconut_match_set_name_x  #123 (line in Coconut source)

                return _coconut_tail_call_of(pure)(x)  #123 (line in Coconut source)

        if not _coconut_match_check_0:  #124 (line in Coconut source)
            if _coconut_match_args_len == 1:  #124 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #124 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Failure if TYPE_CHECKING or _coconut_type(Failure) is _coconut_type else _coconut_checkable(Failure)):  #124 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Failure, 'Failure', 1)  # type: _coconut_matched_fields  #124 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #124 (line in Coconut source)
                        _coconut_match_set_name_errors = _coconut_match_temp_3[0]  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_0 = True  #124 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #124 (line in Coconut source)
                        _coconut_match_check_0 = None  #124 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Failure, 'Failure', 1, ())  #124 (line in Coconut source)
            if _coconut_match_check_0:  #124 (line in Coconut source)
                errors = _coconut_match_set_name_errors  #124 (line in Coconut source)

                raise _Stop(errors)  #125 (line in Coconut source)



        if not _coconut_match_check_0:  #120 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lifted[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #120 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #128 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def processParser(parser: Parsec[_coconut_typevar_A_1], text: bytes) -> GQLResult[_coconut_typevar_A_1]:  #128 (line in Coconut source)
    """
    processParser :: Parser a -> ByteString -> GQLResult a
    """  #131 (line in Coconut source)
    try:  #132 (line in Coconut source)
        found = parse(parser, "", text)  #133 (line in Coconut source)
    except _Stop as stop:  #134 (line in Coconut source)
        return _coconut_tail_call_of(Failure)(stop.errors)  #135 (line in Coconut source)
    _coconut_case_match_to_0 = found  #136 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #137 (line in Coconut source)
    if TYPE_CHECKING:  #137 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #137 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #137 (line in Coconut source)
        x = _coconut.unmatched  #137 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #137 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #137 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #137 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_4[0]  #137 (line in Coconut source)
            _coconut_case_match_check_0 = True  #137 (line in Coconut source)
    if _coconut_case_match_check_0:  #137 (line in Coconut source)
        x = _coconut_match_set_name_x  #137 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #137 (line in Coconut source)
        return _coconut_tail_call_of(Success)(x)  #138 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #139 (line in Coconut source)
        if TYPE_CHECKING:  #139 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #139 (line in Coconut source)
            _coconut_match_set_name_errors = _coconut.unmatched  #139 (line in Coconut source)
            _coconut_match_set_name_places = _coconut.unmatched  #139 (line in Coconut source)
            errors = _coconut.unmatched  #139 (line in Coconut source)
            places = _coconut.unmatched  #139 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #139 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #139 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #139 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_temp_5[0]  #139 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, ParseErrorBundle if TYPE_CHECKING or _coconut_type(ParseErrorBundle) is _coconut_type else _coconut_checkable(ParseErrorBundle)):  #139 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, ParseErrorBundle, 'ParseErrorBundle', 2)  # type: _coconut_matched_fields  #139 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #139 (line in Coconut source)
                        _coconut_match_set_name_errors = _coconut_match_temp_7[0]  #139 (line in Coconut source)
                        _coconut_match_set_name_places = _coconut_match_temp_7[1]  #139 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #139 (line in Coconut source)
        if _coconut_case_match_check_0:  #139 (line in Coconut source)
            errors = _coconut_match_set_name_errors  #139 (line in Coconut source)
            places = _coconut_match_set_name_places  #139 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #139 (line in Coconut source)
            located, _ = attachSourcePos(errorOffset, toList(errors), places)  #140 (line in Coconut source)
            return _coconut_tail_call_of(failedAll)([  #141 (line in Coconut source)
                at(  #142 (line in Coconut source)
                    parseErrorPretty(err),  #143 (line in Coconut source)
                    Position(place.sourceLine, place.sourceColumn))  #144 (line in Coconut source)
                for err, place in located])  #146 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #136 (line in Coconut source)
        if TYPE_CHECKING:  #136 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #136 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #136 (line in Coconut source)
                _coconut.match_already_handled()  #136 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #136 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #136 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_match_to_0))[0]  #136 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(ParseErrorBundle, 2)[0] or ParseErrorBundle):  #136 (line in Coconut source)
                    _coconut.match_already_handled()  #136 (line in Coconut source)
                else:  #136 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #136 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #136 (line in Coconut source)
            else:  #136 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #136 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #136 (line in Coconut source)
            assert not _coconut.isinstance(found, _coconut.unhandled_data_type(Right, 1)[0] or Right)  #136 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(processParser)  #128 (line in Coconut source)


getLocation: Parsec[Position] = getSourcePos.__fmap__(  #150 (line in Coconut source)
    lambda p: Position(p.sourceLine, p.sourceColumn))  #151 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #150 (line in Coconut source)


# What's between tokens:


def _is_source(c: int) -> bool:  #158 (line in Coconut source)
    return c >= 32 or c in (9, 10, 13)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_source)  #158 (line in Coconut source)


_ignored: Parsec[T.Any] = ((_coconut_op_U3c_U7c_U3e)(  #161 (line in Coconut source)
    takeWhile1P(nothing, lambda c: 9 <= c <= 13 or c == 32 or c == 44), ((_coconut_op_U2a_U3e)(  #162 (line in Coconut source)
    char(ord("#")), takeWhileP(nothing, lambda c: _is_source(c) and c != 10)))))  #163 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #161 (line in Coconut source)

ignoredTokens: Parsec[T.Any] = (_coconut_op_U3c_U3f_U3e)(many(_ignored), "IgnoredTokens")  #166 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #166 (line in Coconut source)


# Strings:


_escape: Parsec[bytes] = choice([(_coconut_op_U24_U3e)(  #172 (line in Coconut source)
    char(ord(c)), x)  #173 (line in Coconut source)
    for c, x in zip(  #174 (line in Coconut source)
        "bfnrt\\\"/", (b"\b", b"\f", b"\n", b"\r", b"\t", b"\\", b"\"", b"/"))])  #175 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #172 (line in Coconut source)


if TYPE_CHECKING:  #180 (line in Coconut source)
    @_coconut_tco  #180 (line in Coconut source)
    def _after(c: int, text: bytes) -> Parsec[bytes]:  #180 (line in Coconut source)
        """The rest of a string, once this has ended the part before."""  #180 (line in Coconut source)

        if c == 34:  #183 (line in Coconut source)
            return pure(text)  #183 (line in Coconut source)
        if c == 92:  #184 (line in Coconut source)
            return _escape.__bind__(lambda c: _content.__fmap__(lambda rest: text + c + rest))  #184 (line in Coconut source)
        return unexpected(Tokens(bytes([c,])))  #185 (line in Coconut source)


else:  #180 (line in Coconut source)
    @_coconut_tco  #180 (line in Coconut source)
    @_coconut_match_params('0 c, text', {"c": 'int', "text": 'bytes', "return": 'Parsec[bytes]'})  #180 (line in Coconut source)
    def _after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #180 (line in Coconut source)
        """The rest of a string, once this has ended the part before."""  #180 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #180 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #180 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #180 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #180 (line in Coconut source)
        if not _coconut_match_check_1:  #183 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #183 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("text" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                if _coconut_match_args[0] == 34:  #183 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("text")  #183 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_8  #183 (line in Coconut source)
                    if not _coconut_match_kwargs:  #183 (line in Coconut source)
                        _coconut_match_check_1 = True  #183 (line in Coconut source)
            if _coconut_match_check_1:  #183 (line in Coconut source)
                text = _coconut_match_set_name_text  #183 (line in Coconut source)

                return _coconut_tail_call_of(pure)(text)  #183 (line in Coconut source)

        if not _coconut_match_check_1:  #184 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #184 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("text" in _coconut_match_kwargs)):  #184 (line in Coconut source)
                if _coconut_match_args[0] == 92:  #184 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("text")  #184 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_9  #184 (line in Coconut source)
                    if not _coconut_match_kwargs:  #184 (line in Coconut source)
                        _coconut_match_check_1 = True  #184 (line in Coconut source)
            if _coconut_match_check_1:  #184 (line in Coconut source)
                text = _coconut_match_set_name_text  #184 (line in Coconut source)

                return _coconut_tail_call_of(_escape.__bind__)(lambda c: _content.__fmap__(lambda rest: text + c + rest))  #184 (line in Coconut source)

        if not _coconut_match_check_1:  #185 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #185 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("c" not in _coconut_match_kwargs):  #185 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_args[0]  #185 (line in Coconut source)
                if not _coconut_match_kwargs:  #185 (line in Coconut source)
                    _coconut_match_check_1 = True  #185 (line in Coconut source)
            if _coconut_match_check_1:  #185 (line in Coconut source)
                c = _coconut_match_set_name_c  #185 (line in Coconut source)

                return _coconut_tail_call_of(unexpected)(Tokens(bytes([c,])))  #185 (line in Coconut source)



        if _coconut_match_check_1 is False:  #180 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after', _coconut_match_args, _coconut_match_kwargs)  #180 (line in Coconut source)




@lazy  #188 (line in Coconut source)
@_coconut_tco  #189 (line in Coconut source)
@_coconut_lazy_annotated  #189 (line in Coconut source)
def _content() -> Parsec[bytes]:  #189 (line in Coconut source)
    return _coconut_tail_call_of(takeWhileP(nothing, lambda c: _is_source(c) and c not in b"\"\\\n").__bind__)(  #190 (line in Coconut source)
        lambda text: satisfy(const(True)).__bind__(lambda c: _after(c, text)))  #191 (line in Coconut source)



@lazy  #195 (line in Coconut source)
@_coconut_tco  #196 (line in Coconut source)
@_coconut_lazy_annotated  #196 (line in Coconut source)
def _block_content() -> Parsec[bytes]:  #196 (line in Coconut source)
    return _coconut_tail_call_of(takeWhileP(nothing, lambda c: _is_source(c) and c != 34).__bind__)(  #197 (line in Coconut source)
        lambda text: takeWhileP(nothing, (_coconut_complex_partial(_coconut.operator.eq, {1: 34}, 2, ()))).__bind__(  #198 (line in Coconut source)
            lambda quotes: (  #199 (line in Coconut source)
                pure(text)  #200 (line in Coconut source)
                if quotes == b'"""'  #201 (line in Coconut source)
                else _block_content.__fmap__(lambda rest: text + quotes + rest))))  #202 (line in Coconut source)



_block_string: Parsec[bytes] = (_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(string(b'"""'), _block_content), ignoredTokens)  #208 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #208 (line in Coconut source)

_inline_string: Parsec[bytes] = (_coconut_op_U3c_U3f_U3e)(((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(char(34), _content), ignoredTokens)), "String")  #210 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #210 (line in Coconut source)

parseString: Parsec[str] = (  #212 (line in Coconut source)
    (_coconut_op_U3c_U3f_U3e)(((_coconut_op_U3c_U7c_U3e)(_block_string, _inline_string)).__fmap__(((lambda _coconut_obj: _coconut_obj.decode("utf-8", "replace")) if TYPE_CHECKING else _coconut.operator.methodcaller("decode", "utf-8", "replace"))), "String"))  #213 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #212 (line in Coconut source)


# Terms:


@_coconut_tco  #220 (line in Coconut source)
def symbol(c: str) -> Parsec[T.Any]:  #220 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2a_U3e))(char(ord(c)), ignoredTokens)  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symbol)  #220 (line in Coconut source)


_colon = symbol(":")  #223 (line in Coconut source)
_at = symbol("@")  #224 (line in Coconut source)
_equal = symbol("=")  #225 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #228 (line in Coconut source)

@_coconut_tco  #228 (line in Coconut source)
def _pipe(x: Parsec[_coconut_typevar_A_2]) -> Parsec[T.Any]:  #228 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2a_U3e))(optional(symbol("|")), sepBy1(  #228 (line in Coconut source)
        x, symbol("|")))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pipe)  #228 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #233 (line in Coconut source)

@_coconut_tco  #233 (line in Coconut source)
def _braces(x: Parsec[_coconut_typevar_A_3]) -> Parsec[_coconut_typevar_A_3]:  #233 (line in Coconut source)
    return _coconut_tail_call_of(between)(symbol("{"), symbol("}"), x)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_braces)  #233 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #236 (line in Coconut source)

@_coconut_tco  #236 (line in Coconut source)
def _brackets(x: Parsec[_coconut_typevar_A_4]) -> Parsec[_coconut_typevar_A_4]:  #236 (line in Coconut source)
    return _coconut_tail_call_of(between)(symbol("["), symbol("]"), x)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_brackets)  #236 (line in Coconut source)


def _starts(c: int) -> bool:  #239 (line in Coconut source)
    return 97 <= c <= 122 or 65 <= c <= 90 or c == 95  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_starts)  #239 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def _coconut_lambda_0(x: bytes, y: bytes) -> str:  #245 (line in Coconut source)
    return _coconut_tail_call_of((x + y).decode)("ascii")  #245 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0)  #242 (line in Coconut source)




parseName: Parsec[str] = (  #242 (line in Coconut source)
    (_coconut_op_U3c_U3f_U3e)(((_coconut_op_U3c_U2a)(  #243 (line in Coconut source)
        liftA2(  #244 (line in Coconut source)
            (_coconut_lambda_0),  #245 (line in Coconut source)
            takeWhile1P(nothing, _starts),  #246 (line in Coconut source)
            takeWhileP(nothing, lambda c: _starts(c) or 48 <= c <= 57)),  #247 (line in Coconut source)
        ignoredTokens)),  #249 (line in Coconut source)
    "Name"))  #251 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #242 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def _keyword(word: bytes) -> Parsec[T.Any]:  #255 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2a_U3e))((_coconut_op_U2a_U3e)(string(word), space1), ignoredTokens)  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keyword)  #255 (line in Coconut source)


_var_name: Parsec[str] = (_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(symbol("$"), parseName), ignoredTokens)  #258 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #258 (line in Coconut source)

@_coconut_tco  #260 (line in Coconut source)
def _coconut_lambda_1(place: Position, name: str) -> Ref:  #262 (line in Coconut source)
    return _coconut_tail_call_of(Ref)(name, place)  #262 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1)  #260 (line in Coconut source)




_variable: Parsec[Ref] = ((_coconut_op_U3c_U3f_U3e)(  #260 (line in Coconut source)
    liftA2(  #261 (line in Coconut source)
        (_coconut_lambda_1),  #262 (line in Coconut source)
        getLocation,  #263 (line in Coconut source)
        _var_name),  #264 (line in Coconut source)
    "variable"))  #266 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #260 (line in Coconut source)

_description: Parsec[Maybe[str]] = optional(parseString)  #269 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #269 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #272 (line in Coconut source)

@_coconut_tco  #272 (line in Coconut source)
def _collection(entry: Parsec[_coconut_typevar_A_5]) -> Parsec[T.Any]:  #272 (line in Coconut source)
    return _coconut_tail_call_of(_braces)(  #272 (line in Coconut source)
        sepEndBy(entry, ignoredTokens))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collection)  #272 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #277 (line in Coconut source)

@_coconut_tco  #278 (line in Coconut source)
def _tuple(parser: Parsec[_coconut_typevar_A_6], collect: T.Any) -> Parsec[T.Any]:  #277 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3f_U3e))(between(  #278 (line in Coconut source)
        symbol("("), symbol(")"), (_coconut_op_U3c_U3f_U3e)(sepBy(parser, ignoredTokens), "empty Tuple value!")  #279 (line in Coconut source)
        ).__bind__(_coconut_base_compose(collect, (_lifted, 0, False))), "Tuple")  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tuple)  #277 (line in Coconut source)


_non_null: Parsec[bool] = (_coconut_op_U3c_U7c_U3e)(((_coconut_op_U24_U3e)(symbol("!"), True)), pure(False))  #283 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #283 (line in Coconut source)

if TYPE_CHECKING:  #285 (line in Coconut source)
    _Wrapped = _coconut.TypeAliasType("_Wrapped", '(_coconut.typing.Tuple[str, TypeWrapper])')  # type: _coconut.typing.TypeAlias  #285 (line in Coconut source)
else:  #285 (line in Coconut source)
    _Wrapped = _coconut_type_alias('_Wrapped', '(_coconut.typing.Tuple[str, TypeWrapper])', _coconut.globals())  #285 (line in Coconut source)


def _coconut_lambda_2(name: str, required: bool):  #288 (line in Coconut source)
    return (name, BaseType(required))  #288 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2)  #287 (line in Coconut source)




_unwrapped: Parsec[_Wrapped] = liftA2(  #287 (line in Coconut source)
    (_coconut_lambda_2), parseName, _non_null)  #288 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #287 (line in Coconut source)


@lazy  #292 (line in Coconut source)
@_coconut_tco  #293 (line in Coconut source)
@_coconut_lazy_annotated  #293 (line in Coconut source)
def _wrapped() -> Parsec[_Wrapped]:  #293 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(  #293 (line in Coconut source)
        _list_of, _brackets((_coconut_op_U3c_U7c_U3e)(_unwrapped, _wrapped)), _non_null)  #294 (line in Coconut source)



@_coconut_match_params('1 _coconut_match_arg_0, required')  #298 (line in Coconut source)
def _list_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #298 (line in Coconut source)
    if TYPE_CHECKING:  #298 (line in Coconut source)
        _coconut_match_set_name_name = _coconut.unmatched  #298 (line in Coconut source)
        _coconut_match_set_name_wrapper = _coconut.unmatched  #298 (line in Coconut source)
        _coconut_match_set_name_required = _coconut.unmatched  #298 (line in Coconut source)
        name = _coconut.unmatched  #298 (line in Coconut source)
        wrapper = _coconut.unmatched  #298 (line in Coconut source)
        required = _coconut.unmatched  #298 (line in Coconut source)
    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #298 (line in Coconut source)

    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #298 (line in Coconut source)
    if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("required" in _coconut_match_kwargs))):  #298 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _list_of((name, wrapper), required)', _coconut_match_args, _coconut_match_kwargs)  #298 (line in Coconut source)
    _coconut_match_temp_10 = _coconut_match_args[0]  #298 (line in Coconut source)
    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("required")  #298 (line in Coconut source)
    if not (((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 2)):  #298 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _list_of((name, wrapper), required)', _coconut_match_args, _coconut_match_kwargs)  #298 (line in Coconut source)
    _coconut_match_set_name_name = _coconut_match_temp_10[0]  #298 (line in Coconut source)
    _coconut_match_set_name_wrapper = _coconut_match_temp_10[1]  #298 (line in Coconut source)
    _coconut_match_set_name_required = _coconut_match_temp_11  #298 (line in Coconut source)
    if _coconut_match_kwargs:  #298 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _list_of((name, wrapper), required)', _coconut_match_args, _coconut_match_kwargs)  #298 (line in Coconut source)
    name = _coconut_match_set_name_name  #298 (line in Coconut source)
    wrapper = _coconut_match_set_name_wrapper  #298 (line in Coconut source)
    required = _coconut_match_set_name_required  #298 (line in Coconut source)
    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #298 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def _list_of((name, wrapper), required)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #298 (line in Coconut source)

    return (name, TypeList(wrapper, required))  #298 (line in Coconut source)


if TYPE_CHECKING:  #298 (line in Coconut source)
    @_coconut_match_signature(_list_of)  # type: ignore  #298 (line in Coconut source)
    def _list_of(_coconut_match_arg_0: _coconut.typing.Any, /, required: _coconut.typing.Any): ...  #298 (line in Coconut source)


parseType: Parsec[TypeRef] = ((_coconut_op_U3c_U7c_U3e)(_unwrapped, _wrapped)).__fmap__(lambda pair: TypeRef(*pair))  #301 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #301 (line in Coconut source)


# Values:


@_coconut_tco  #307 (line in Coconut source)
def _negated(negative: bool, n: T.Any) -> Value:  #307 (line in Coconut source)
    return _coconut_tail_call_of(Scalar)(decodeScientific(-n if negative else n))  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_negated)  #307 (line in Coconut source)


_primitive: Parsec[Value] = (  #311 (line in Coconut source)
    (_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(((_coconut_op_U24_U3e)(string(b"null"), Null())), ((_coconut_op_U24_U3e)(  #312 (line in Coconut source)
    string(b"true"), Scalar(True)))), ((_coconut_op_U24_U3e)(  #313 (line in Coconut source)
    string(b"false"), Scalar(False)))),  #314 (line in Coconut source)
    liftA2(  #315 (line in Coconut source)
        _negated,  #316 (line in Coconut source)
        (_coconut_op_U3c_U7c_U3e)(((_coconut_op_U3c_U2a)(((_coconut_op_U24_U3e)(symbol("-"), True)), ignoredTokens)), pure(False)),  #317 (line in Coconut source)
        scientific)), ((_coconut_op_U3c_U2a)(  #318 (line in Coconut source)
    parseName.__fmap__(Enum), ignoredTokens))),  #320 (line in Coconut source)
    parseString.__fmap__(Scalar)))  #321 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #311 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def _entries(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, Value])]) -> GQLResult[Value]:  #325 (line in Coconut source)
    if TYPE_CHECKING:  #326 (line in Coconut source)
        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(asError(  #330 (line in Coconut source)
                    "There can Be only One field Named " + quoted(name))) for  #331 (line in Coconut source)
                [name, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #330 (line in Coconut source)
    else:  #326 (line in Coconut source)
        @_coconut_tco  #326 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #326 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #326 (line in Coconut source)
            if TYPE_CHECKING:  #326 (line in Coconut source)
                _coconut_match_set_name_name = _coconut.unmatched  #326 (line in Coconut source)
                name = _coconut.unmatched  #326 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #330 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #326 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #326 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((name, _))', _coconut_match_args, _coconut_match_kwargs)  #326 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_args[0]  #326 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 2)):  #326 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((name, _))', _coconut_match_args, _coconut_match_kwargs)  #326 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_12[0]  #326 (line in Coconut source)
            if _coconut_match_kwargs:  #326 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((name, _))', _coconut_match_args, _coconut_match_kwargs)  #326 (line in Coconut source)
            name = _coconut_match_set_name_name  #326 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #326 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((name, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #326 (line in Coconut source)
            return _coconut_tail_call_of(asError)(  #330 (line in Coconut source)
                        "There can Be only One field Named " + quoted(name))  #331 (line in Coconut source)

    return _coconut_tail_call_of(fromElems(  #326 (line in Coconut source)
        pairs, _coconut.operator.itemgetter((0)),  #327 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([(asError(  #330 (line in Coconut source)
                "There can Be only One field Named " + quoted(name))) for  #331 (line in Coconut source)
            [name, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3))  #330 (line in Coconut source)
        ).__fmap__)(lambda found: Object(frozendict({k: x for k, x in found.values()})))  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entries)  #325 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def _compound(parser: Parsec[Value]) -> Parsec[Value]:  #337 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3f_U3e))(((_coconut_op_U3c_U2a)(((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(_primitive, ((_coconut_op_U3c_U3f_U3e)(  #340 (line in Coconut source)
                    _collection(liftA2((_coconut_comma_op), (_coconut_op_U3c_U2a)(parseName, _colon), parser)).__bind__(  #342 (line in Coconut source)
                        _coconut_base_compose(_entries, (_lifted, 0, False))),  #343 (line in Coconut source)
                    "ObjectValue"))), ((_coconut_op_U3c_U3f_U3e)(  #345 (line in Coconut source)
                _brackets(sepBy(parser, ignoredTokens)).__fmap__(List), "List")))),  #347 (line in Coconut source)
            ignoredTokens)),  #349 (line in Coconut source)
        "Value")  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compound)  #337 (line in Coconut source)


@lazy  #355 (line in Coconut source)
@_coconut_tco  #356 (line in Coconut source)
@_coconut_lazy_annotated  #356 (line in Coconut source)
def _const_value() -> Parsec[Value]:  #356 (line in Coconut source)
    return _coconut_tail_call_of(_compound)(_const_value)  #356 (line in Coconut source)



@lazy  #359 (line in Coconut source)
@_coconut_tco  #360 (line in Coconut source)
@_coconut_lazy_annotated  #360 (line in Coconut source)
def _raw_value() -> Parsec[Value]:  #360 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U7c_U3e))(_variable.__fmap__(VariableValue), _compound(  #360 (line in Coconut source)
        _raw_value))  #361 (line in Coconut source)



_default_value: Parsec[Value] = (_coconut_op_U2a_U3e)(_equal, _const_value)  #365 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #365 (line in Coconut source)


# Arguments and directives, for requests (whose values can have variables) and for schemas:


@_coconut_tco  #371 (line in Coconut source)
def _optional_arguments(value: Parsec[Value]) -> Parsec[Arguments]:  #371 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3f_U3e))(((_coconut_op_U3c_U7c_U3e)(_tuple(  #373 (line in Coconut source)
                (_coconut_op_U3c_U3f_U3e)(((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(curried(Argument), getLocation), ((_coconut_op_U3c_U2a)(parseName, _colon))), value)),  #374 (line in Coconut source)
                "Argument"),  #375 (line in Coconut source)
                toArguments),  #376 (line in Coconut source)
            pure(frozendict()))),  #378 (line in Coconut source)
        "Arguments")  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_optional_arguments)  #371 (line in Coconut source)


@_coconut_tco  #384 (line in Coconut source)
def _directives(value: Parsec[Value]) -> Parsec[Directives]:  #384 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3f_U3e))(many(  #385 (line in Coconut source)
            (_coconut_op_U3c_U3f_U3e)(((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(  #386 (line in Coconut source)
                curried(Directive),  #387 (line in Coconut source)
                getLocation), ((_coconut_op_U2a_U3e)(  #388 (line in Coconut source)
                _at, parseName))),  #389 (line in Coconut source)
                _optional_arguments(value))),  #390 (line in Coconut source)
            "Directive")  #392 (line in Coconut source)
        ).__bind__(_coconut_base_compose(toDirectives, (_lifted, 0, False))),  #393 (line in Coconut source)
        "Directives")  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_directives)  #384 (line in Coconut source)


_raw_arguments = _optional_arguments(_raw_value)  #398 (line in Coconut source)
_raw_directives = _directives(_raw_value)  #399 (line in Coconut source)
_const_directives = _directives(_const_value)  #400 (line in Coconut source)


_operation_type: Parsec[OperationType] = (_coconut_op_U3c_U2a)(((_coconut_op_U3c_U3f_U3e)(  #403 (line in Coconut source)
    choice([(_coconut_op_U24_U3e)(string(op.encode()), op) for op in ("query", "mutation", "subscription")]),  #404 (line in Coconut source)
    "OperationType")),  #405 (line in Coconut source)
    ignoredTokens)  #406 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #403 (line in Coconut source)


# Requests:


@lazy  #412 (line in Coconut source)
@_coconut_tco  #413 (line in Coconut source)
@_coconut_lazy_annotated  #413 (line in Coconut source)
def _selection_set() -> Parsec[Selections]:  #413 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3f_U3e))(_collection(  #414 (line in Coconut source)
        (_coconut_op_U3c_U3f_U3e)(((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(try_(_inline_fragment), _spread), _selection_field)), "Selection")  #415 (line in Coconut source)
        ).__bind__(  #416 (line in Coconut source)
        lambda xs: pure(xs) if xs else _lifted(  #417 (line in Coconut source)
            failed("empty selection sets are not supported."))),  #418 (line in Coconut source)
        "SelectionSet")  #420 (line in Coconut source)



_alias: Parsec[Maybe[str]] = ((_coconut_op_U3c_U7c_U3e)(  #423 (line in Coconut source)
    try_(optional((_coconut_op_U3c_U3f_U3e)(((_coconut_op_U3c_U2a)(parseName, _colon)), "alias"))), pure(nothing)))  #424 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #423 (line in Coconut source)

_selection_field: Parsec[Selection] = (  #427 (line in Coconut source)
    (_coconut_op_U3c_U3f_U3e)(((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(  #428 (line in Coconut source)
        curried(_coconut_partial(Field, selectionOrigin=nothing)),  #429 (line in Coconut source)
        getLocation),  #430 (line in Coconut source)
        _alias),  #431 (line in Coconut source)
        parseName),  #432 (line in Coconut source)
        _raw_arguments),  #433 (line in Coconut source)
        _raw_directives), ((_coconut_op_U3c_U3f_U3e)(((_coconut_op_U3c_U7c_U3e)(  #434 (line in Coconut source)
            _selection_set.__fmap__(SelectionSet), pure(SelectionField()))),  #436 (line in Coconut source)
            "SelectionContent")))),  #437 (line in Coconut source)
    "SelectionField"))  #440 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #427 (line in Coconut source)

_spread_literal: Parsec[Position] = (_coconut_op_U3c_U2a)((_coconut_op_U3c_U2a)(getLocation, string(b"...")), ignoredTokens)  #443 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #443 (line in Coconut source)

_spread: Parsec[Selection] = (  #445 (line in Coconut source)
    (_coconut_op_U3c_U3f_U3e)(((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(  #446 (line in Coconut source)
        curried(lambda place, name, directives: Spread(directives, Ref(name, place))),  #447 (line in Coconut source)
        _spread_literal),  #448 (line in Coconut source)
        parseName),  #449 (line in Coconut source)
        _raw_directives)),  #450 (line in Coconut source)
    "FragmentSpread"))  #452 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #445 (line in Coconut source)


_fragment_body: Parsec[T.Any] = (  #456 (line in Coconut source)
    (_coconut_op_U3c_U3f_U3e)(((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(  #457 (line in Coconut source)
        curried(lambda tp, directives, selection: (tp, selection, directives)), ((_coconut_op_U2a_U3e)(  #458 (line in Coconut source)
        _keyword(b"on"), parseName))),  #459 (line in Coconut source)
        _raw_directives),  #460 (line in Coconut source)
        _selection_set)),  #461 (line in Coconut source)
    "FragmentBody"))  #463 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #456 (line in Coconut source)


@_coconut_tco  #467 (line in Coconut source)
@_coconut_match_params('3 place, name, _coconut_match_arg_2')  #467 (line in Coconut source)
def _fragment(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #467 (line in Coconut source)
    if TYPE_CHECKING:  #467 (line in Coconut source)
        _coconut_match_set_name_place = _coconut.unmatched  #467 (line in Coconut source)
        _coconut_match_set_name_name = _coconut.unmatched  #467 (line in Coconut source)
        _coconut_match_set_name_tp = _coconut.unmatched  #467 (line in Coconut source)
        _coconut_match_set_name_selection = _coconut.unmatched  #467 (line in Coconut source)
        _coconut_match_set_name_directives = _coconut.unmatched  #467 (line in Coconut source)
        place = _coconut.unmatched  #467 (line in Coconut source)
        name = _coconut.unmatched  #467 (line in Coconut source)
        tp = _coconut.unmatched  #467 (line in Coconut source)
        selection = _coconut.unmatched  #467 (line in Coconut source)
        directives = _coconut.unmatched  #467 (line in Coconut source)
    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #467 (line in Coconut source)

    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #467 (line in Coconut source)
    if not (_coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("place" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs)):  #467 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _fragment(place, name, (tp, selection, directives))', _coconut_match_args, _coconut_match_kwargs)  #467 (line in Coconut source)
    _coconut_match_set_name_place = _coconut_match_args[0]  #467 (line in Coconut source)
    _coconut_match_set_name_name = _coconut_match_args[1]  #467 (line in Coconut source)
    _coconut_match_temp_13 = _coconut_match_args[2]  #467 (line in Coconut source)
    if not (((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 3)):  #467 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _fragment(place, name, (tp, selection, directives))', _coconut_match_args, _coconut_match_kwargs)  #467 (line in Coconut source)
    _coconut_match_set_name_tp = _coconut_match_temp_13[0]  #467 (line in Coconut source)
    _coconut_match_set_name_selection = _coconut_match_temp_13[1]  #467 (line in Coconut source)
    _coconut_match_set_name_directives = _coconut_match_temp_13[2]  #467 (line in Coconut source)
    if _coconut_match_kwargs:  #467 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _fragment(place, name, (tp, selection, directives))', _coconut_match_args, _coconut_match_kwargs)  #467 (line in Coconut source)
    place = _coconut_match_set_name_place  #467 (line in Coconut source)
    name = _coconut_match_set_name_name  #467 (line in Coconut source)
    tp = _coconut_match_set_name_tp  #467 (line in Coconut source)
    selection = _coconut_match_set_name_selection  #467 (line in Coconut source)
    directives = _coconut_match_set_name_directives  #467 (line in Coconut source)
    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #467 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def _fragment(place, name, (tp, selection, directives))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #467 (line in Coconut source)

    return _coconut_tail_call_of(Fragment)(name, tp, place, selection, directives)  #468 (line in Coconut source)


if TYPE_CHECKING:  #467 (line in Coconut source)
    @_coconut_match_signature(_fragment)  # type: ignore  #467 (line in Coconut source)
    def _fragment(place: _coconut.typing.Any, name: _coconut.typing.Any, _coconut_match_arg_2: _coconut.typing.Any, /): ...  #467 (line in Coconut source)


_inline_fragment: Parsec[Selection] = ((_coconut_op_U3c_U3f_U3e)(  #471 (line in Coconut source)
    liftA2(  #472 (line in Coconut source)
        lambda place, body: InlineFragment(_fragment(place, "INLINE_FRAGMENT", body)),  #473 (line in Coconut source)
        _spread_literal,  #474 (line in Coconut source)
        _fragment_body),  #475 (line in Coconut source)
    "InlineFragment"))  #477 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #471 (line in Coconut source)

_fragment_definition: Parsec[Fragment] = (  #480 (line in Coconut source)
    (_coconut_op_U3c_U3f_U3e)(((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(  #481 (line in Coconut source)
        curried(_fragment), ((_coconut_op_U2a_U3e)(  #482 (line in Coconut source)
        _keyword(b"fragment"), getLocation))),  #483 (line in Coconut source)
        parseName),  #484 (line in Coconut source)
        _fragment_body)),  #485 (line in Coconut source)
    "Fragment"))  #487 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #480 (line in Coconut source)

_variable_definition: Parsec[Variable] = (  #490 (line in Coconut source)
    (_coconut_op_U3c_U3f_U3e)(((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(  #491 (line in Coconut source)
        curried(Variable),  #492 (line in Coconut source)
        getLocation), ((_coconut_op_U3c_U2a)(  #493 (line in Coconut source)
        _var_name, _colon))),  #494 (line in Coconut source)
        parseType),  #495 (line in Coconut source)
        optional(_default_value))),  #496 (line in Coconut source)
    "VariableDefinition"))  #498 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #490 (line in Coconut source)

_operation_definition: Parsec[Operation] = (  #501 (line in Coconut source)
    (_coconut_op_U3c_U3f_U3e)(((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(  #502 (line in Coconut source)
        curried(Operation),  #503 (line in Coconut source)
        getLocation),  #504 (line in Coconut source)
        _operation_type),  #505 (line in Coconut source)
        optional(parseName)), ((_coconut_op_U3c_U7c_U3e)(  #506 (line in Coconut source)
        _tuple(_variable_definition, toVariables), pure(frozendict())))),  #507 (line in Coconut source)
        _raw_directives),  #508 (line in Coconut source)
        _selection_set)),  #509 (line in Coconut source)
    "OperationDefinition"))  #511 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #501 (line in Coconut source)

@_coconut_tco  #514 (line in Coconut source)
def _coconut_lambda_4(place: Position, selection: Selections) -> Operation:  #516 (line in Coconut source)
    return _coconut_tail_call_of(Operation)(place, "query", nothing, frozendict(), frozendict(), selection)  #517 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4)  #514 (line in Coconut source)




_anonymous_query: Parsec[Operation] = ((_coconut_op_U3c_U3f_U3e)(  #514 (line in Coconut source)
    liftA2(  #515 (line in Coconut source)
        (_coconut_lambda_4),  #516 (line in Coconut source)
        getLocation,  #519 (line in Coconut source)
        _selection_set),  #520 (line in Coconut source)
    "AnonymousQuery"))  #522 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #514 (line in Coconut source)


@_coconut_tco  #526 (line in Coconut source)
def _document(variables: T.Mapping[str, Value]) -> Parsec[ExecutableDocument]:  #526 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3f_U3e))(((_coconut_op_U3c_U2a)((_coconut_op_U3c_U2a)(liftA2(  #528 (line in Coconut source)
                _coconut_partial(ExecutableDocument, variables), (_coconut_op_U2a_U3e)(  #529 (line in Coconut source)
                ignoredTokens, ((_coconut_op_U3c_U7c_U3e)(_anonymous_query, _operation_definition))),  #530 (line in Coconut source)
                many(_fragment_definition).__bind__(_coconut_base_compose(toFragments, (_lifted, 0, False)))),  #531 (line in Coconut source)
            ignoredTokens),  #533 (line in Coconut source)
            eof)),  #534 (line in Coconut source)
        "ExecutableDocument")  #536 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_document)  #526 (line in Coconut source)


@_coconut_tco  #540 (line in Coconut source)
def parseRequest(  #540 (line in Coconut source)
    query: str,  #541 (line in Coconut source)
    variables: Maybe[_A.Value]  #542 (line in Coconut source)
    ) -> GQLResult[ExecutableDocument]:  #543 (line in Coconut source)
    """
    parseRequest :: GQLRequest -> GQLResult ExecutableDocument
    """  #546 (line in Coconut source)
    _coconut_where_given_0 = (  #548 (line in Coconut source)
        frozendict({k: replaceValue(x) for k, x in variables.x.items.items()})  #549 (line in Coconut source)
        if (isinstance)(variables, Just) and (isinstance)(variables.x, _A.Object)  #550 (line in Coconut source)
        else frozendict())  #551 (line in Coconut source)


    # Schemas:


    return _coconut_tail_call_of(processParser)(_document(_coconut_where_given_0), query.encode("utf-8"))  #547 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRequest)  #540 (line in Coconut source)


_input_value: Parsec[FieldDefinition] = (  #558 (line in Coconut source)
    (_coconut_op_U3c_U3f_U3e)(((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(  #559 (line in Coconut source)
        curried(lambda text, name, tp, default, directives: (  #560 (line in Coconut source)
            FieldDefinition(name, tp, default, text, directives))),  #561 (line in Coconut source)
        _description),  #563 (line in Coconut source)
        parseName), ((_coconut_op_U2a_U3e)(  #564 (line in Coconut source)
        _colon, parseType))),  #565 (line in Coconut source)
        optional(_default_value.__fmap__(DefaultInputValue))),  #566 (line in Coconut source)
        _const_directives)),  #567 (line in Coconut source)
    "InputValueDefinition"))  #569 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #558 (line in Coconut source)

_arguments_definition: Parsec[ArgumentsDefinition] = ((_coconut_op_U3c_U3f_U3e)(  #572 (line in Coconut source)
    _tuple(_input_value, toArgumentsDefinition), "ArgumentsDefinition"))  #573 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #572 (line in Coconut source)

_field_definition: Parsec[FieldDefinition] = (  #576 (line in Coconut source)
    (_coconut_op_U3c_U3f_U3e)(((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(  #577 (line in Coconut source)
        curried(lambda text, name, args, tp, directives: (  #578 (line in Coconut source)
            FieldDefinition(name, tp, args, text, directives))),  #579 (line in Coconut source)
        _description),  #581 (line in Coconut source)
        parseName),  #582 (line in Coconut source)
        optional(_arguments_definition.__fmap__(FieldArgs))), ((_coconut_op_U2a_U3e)(  #583 (line in Coconut source)
        _colon, parseType))),  #584 (line in Coconut source)
        _const_directives)),  #585 (line in Coconut source)
    "FieldDefinition"))  #587 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #576 (line in Coconut source)


@_coconut_tco  #591 (line in Coconut source)
def _fields_of(field: Parsec[FieldDefinition]) -> Parsec[FieldsDefinition]:  #591 (line in Coconut source)
    return _coconut_tail_call_of(_collection(field).__bind__)(_coconut_base_compose(toFields, (_lifted, 0, False)))  #592 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fields_of)  #591 (line in Coconut source)


_enum_value: Parsec[EnumValue] = (  #595 (line in Coconut source)
    (_coconut_op_U3c_U3f_U3e)(((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(  #596 (line in Coconut source)
        curried(lambda text, name, directives: EnumValue(name, text, directives)),  #597 (line in Coconut source)
        _description),  #598 (line in Coconut source)
        parseName),  #599 (line in Coconut source)
        _const_directives)),  #600 (line in Coconut source)
    "EnumValueDefinition"))  #602 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #595 (line in Coconut source)

_implements: Parsec[_coconut.typing.Sequence[str]] = ((_coconut_op_U3c_U7c_U3e)(((_coconut_op_U3c_U3f_U3e)(((_coconut_op_U2a_U3e)(  #605 (line in Coconut source)
            _keyword(b"implements"),  #608 (line in Coconut source)
            sepBy(parseName, (_coconut_op_U2a_U3e)(optional(symbol("&")), ignoredTokens)))),  #609 (line in Coconut source)
        "ImplementsInterfaces")),  #611 (line in Coconut source)
    pure([])))  #613 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #605 (line in Coconut source)

_output_fields: Parsec[FieldsDefinition] = ((_coconut_op_U3c_U3f_U3e)(  #616 (line in Coconut source)
    _fields_of(_field_definition), "FieldsDefinition"))  #617 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #616 (line in Coconut source)


def _type_of(  #621 (line in Coconut source)
    kind: str,  #622 (line in Coconut source)
    label: str,  #623 (line in Coconut source)
    content: Parsec[TypeContent]) -> (  #624 (line in Coconut source)
    _coconut.typing.Callable[[Maybe[str]], Parsec[TypeDefinition]]):  #625 (line in Coconut source)
    """A type's definition, with the description that came before it."""  #626 (line in Coconut source)

    @_coconut_tco  #628 (line in Coconut source)
    def _coconut_lambda_5(text):  #630 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3c_U3f_U3e))(((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(curried(  #630 (line in Coconut source)
                    lambda name, directives, found: TypeDefinition(  #631 (line in Coconut source)
                        name, found, text, directives)), ((_coconut_op_U2a_U3e)(  #632 (line in Coconut source)
                _keyword(kind.encode()), parseName))),  #635 (line in Coconut source)
                _const_directives),  #636 (line in Coconut source)
                content)),  #637 (line in Coconut source)
            label)  #639 (line in Coconut source)

    return _coconut_lambda_5  #628 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_of)  #621 (line in Coconut source)


@_coconut_tco  #643 (line in Coconut source)
def _object_of(text: Maybe[str]) -> Parsec[TypeDefinition]:  #643 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3f_U3e))(((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(curried(lambda name, interfaces, directives, fields: (  #645 (line in Coconut source)
                TypeDefinition(name, DataObject(interfaces, fields), text, directives))), ((_coconut_op_U2a_U3e)(  #646 (line in Coconut source)
            _keyword(b"type"), parseName))),  #648 (line in Coconut source)
            _implements),  #649 (line in Coconut source)
            _const_directives),  #650 (line in Coconut source)
            _output_fields)),  #651 (line in Coconut source)
        "ObjectTypeDefinition")  #653 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_object_of)  #643 (line in Coconut source)


_type_parsers: _coconut.typing.Sequence[T.Any] = [  #657 (line in Coconut source)
    _object_of,  #658 (line in Coconut source)
    _type_of(  #659 (line in Coconut source)
        "input",  #660 (line in Coconut source)
        "InputObjectTypeDefinition",  #661 (line in Coconut source)
        ((_coconut_op_U3c_U3f_U3e)(_fields_of(_input_value), "InputFieldsDefinition")).__fmap__(DataInputObject)),  #662 (line in Coconut source)
    _type_of(  #664 (line in Coconut source)
        "interface", "InterfaceTypeDefinition", _output_fields.__fmap__(DataInterface)),  #665 (line in Coconut source)
    _type_of(  #667 (line in Coconut source)
        "union",  #668 (line in Coconut source)
        "UnionTypeDefinition",  #669 (line in Coconut source)
        ((_coconut_op_U2a_U3e)(_equal, _pipe(parseName.__fmap__(UnionMember))))  #670 (line in Coconut source)
        .__bind__(_coconut_base_compose(toUnionMembers, (_lifted, 0, False)))  #671 (line in Coconut source)
        .__fmap__(DataUnion)),  #672 (line in Coconut source)
    _type_of("enum", "EnumTypeDefinition", _collection(_enum_value).__fmap__(DataEnum)),  #674 (line in Coconut source)
    _type_of("scalar", "ScalarTypeDefinition", pure(mkScalar("").typeContent))]  #675 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #657 (line in Coconut source)

_root_operation: Parsec[RootOperation] = liftA2(  #678 (line in Coconut source)
    RootOperation, (_coconut_op_U3c_U2a)(_operation_type, _colon), parseName)  #679 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #678 (line in Coconut source)

_schema_definition: Parsec[SchemaDefinition] = (  #682 (line in Coconut source)
    (_coconut_op_U3c_U3f_U3e)(((_coconut_op_U2a_U3e)(  #683 (line in Coconut source)
        _keyword(b"schema"),  #684 (line in Coconut source)
        liftA2(  #685 (line in Coconut source)
            SchemaDefinition,  #686 (line in Coconut source)
            _const_directives,  #687 (line in Coconut source)
            _collection(_root_operation).__bind__(  #688 (line in Coconut source)
                lambda xs: _lifted(fromElems(xs, ((lambda _coconut_obj: _coconut_obj.rootOperationType) if TYPE_CHECKING else _coconut.operator.attrgetter("rootOperationType")), ((lambda _coconut_obj: _coconut_obj.nameCollision()) if TYPE_CHECKING else _coconut.operator.methodcaller("nameCollision")))))))),  #689 (line in Coconut source)
    "SchemaDefinition"))  #693 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #682 (line in Coconut source)

_directive_location: Parsec[DirectiveLocation] = (_coconut_op_U3c_U2a)(((_coconut_op_U3c_U3f_U3e)(  #696 (line in Coconut source)
    choice([(_coconut_op_U24_U3e)(string(place.encode()), place) for place in directiveLocations]),  #697 (line in Coconut source)
    "DirectiveLocation")),  #698 (line in Coconut source)
    ignoredTokens)  #699 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #696 (line in Coconut source)


@_coconut_tco  #702 (line in Coconut source)
def _directive_definition(text: Maybe[str]) -> Parsec[DirectiveDefinition]:  #702 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3f_U3e))(((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(curried(lambda name, args, places: DirectiveDefinition(name, text, args, places)), ((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(  #704 (line in Coconut source)
            _keyword(b"directive"), _at), parseName))), ((_coconut_op_U3c_U7c_U3e)(  #705 (line in Coconut source)
            _arguments_definition, pure(frozendict())))), ((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(  #706 (line in Coconut source)
                optional(_keyword(b"repeatable")),  #708 (line in Coconut source)
                _keyword(b"on")),  #709 (line in Coconut source)
                _pipe(_directive_location))))),  #710 (line in Coconut source)
        "DirectiveDefinition")  #713 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_directive_definition)  #702 (line in Coconut source)


_type_system_unit: Parsec[RawTypeDefinition] = (_coconut_op_U3c_U3f_U3e)(_description.__bind__(lambda text: ((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(  #717 (line in Coconut source)
    choice([tp(text) for tp in _type_parsers]).__fmap__(RawType),  #718 (line in Coconut source)
    _schema_definition.__fmap__(RawSchemaDefinition)),  #719 (line in Coconut source)
    _directive_definition(text).__fmap__(RawDirectiveDefinition)))),  #720 (line in Coconut source)
    "TypeDefinition")  #721 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #717 (line in Coconut source)

_definitions: Parsec[T.Any] = (  #723 (line in Coconut source)
    (_coconut_op_U3c_U3f_U3e)(((_coconut_op_U2a_U3e)(ignoredTokens, manyTill(_type_system_unit, eof))), "TypeSystemDefinitions"))  #724 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #723 (line in Coconut source)


@_coconut_tco  #728 (line in Coconut source)
def parseDefinitions(text: bytes) -> GQLResult[_coconut.typing.Sequence[RawTypeDefinition]]:  #728 (line in Coconut source)
    """
    parseDefinitions :: ByteString -> GQLResult [RawTypeDefinition]
    """  #731 (line in Coconut source)
    return _coconut_tail_call_of(processParser)(_definitions, text)  #732 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseDefinitions)  #728 (line in Coconut source)


@_coconut_tco  #735 (line in Coconut source)
def parseTypeDefinitions(text: bytes) -> GQLResult[_coconut.typing.Sequence[TypeDefinition]]:  #735 (line in Coconut source)
    """
    parseTypeDefinitions :: ByteString -> GQLResult [TypeDefinition ANY CONST]
    """  #738 (line in Coconut source)
    return _coconut_tail_call_of(parseDefinitions(text).__fmap__)(  #739 (line in Coconut source)
        lambda xs: [x.typeDefinition for x in xs if (isinstance)(x, RawType)])  #740 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTypeDefinitions)  #735 (line in Coconut source)


@_coconut_tco  #744 (line in Coconut source)
def _schema_of(xs: _coconut.typing.Sequence[RawTypeDefinition]) -> GQLResult[Schema]:  #744 (line in Coconut source)
    schemas = [x.schemaDefinition for x in xs if (isinstance)(x, RawSchemaDefinition)]  #745 (line in Coconut source)
    types = [x.typeDefinition for x in xs if (isinstance)(x, RawType)]  #746 (line in Coconut source)
    directives = [  #747 (line in Coconut source)
        x.directiveDefinition for x in xs if (isinstance)(x, RawDirectiveDefinition)]  #748 (line in Coconut source)
    if len(schemas) > 1:  #750 (line in Coconut source)
        return _coconut_tail_call_of(failedAll)(  #751 (line in Coconut source)
            [asError("There can Be only One SchemaDefinition.") for _ in schemas])  #752 (line in Coconut source)
    return _coconut_tail_call_of(toDirectivesDefinition(directives).__bind__)(  #754 (line in Coconut source)
        lambda found: buildSchema(listToMaybe(schemas), types, found))  #755 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_schema_of)  #744 (line in Coconut source)


@_coconut_tco  #759 (line in Coconut source)
def parseSchemaWithoutValidation(text: bytes) -> GQLResult[Schema]:  #759 (line in Coconut source)
    """
    parseSchemaWithoutValidation :: ByteString -> GQLResult (Schema CONST)
    """  #762 (line in Coconut source)
    return _coconut_tail_call_of(parseDefinitions(text).__bind__)(_schema_of)  #763 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseSchemaWithoutValidation)  #759 (line in Coconut source)
