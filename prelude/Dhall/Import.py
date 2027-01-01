#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x322c891c

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Dhall/Import.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Dhall.Import (the dhall package): replaces the imports in an expression with
what they import.

    load(exprFromText("(input)", "./config.dhall").x)       # an IO of the whole expression
    loadRelativeTo("some/directory", expr)

An import can be a file, a URL (whose headers can come from ~/.config/dhall or
DHALL_HEADERS), an environment variable, or missing. Its normal form is kept in
~/.cache/dhall if it has a hash, and an import from the web can't have one that
isn't from the web. If something can't be imported, a MissingImports is raised.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



from hashlib import sha256 as _sha256  #14 (line in Coconut source)
import os as _os  #15 (line in Coconut source)
if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

from prelude.base.io import IO  #18 (line in Coconut source)
from prelude.base.io import unIO  #18 (line in Coconut source)
from prelude.base.types import Left  #19 (line in Coconut source)
from prelude.base.types import Right  #19 (line in Coconut source)
from prelude.Dhall.Binary import decodeExpression  #20 (line in Coconut source)
from prelude.Dhall.Binary import encodeExpression  #20 (line in Coconut source)
from prelude.Dhall.Binary import hashExpression  #20 (line in Coconut source)
from prelude.Dhall.Eval import alphaNormalize  #21 (line in Coconut source)
from prelude.Dhall.Eval import normalize  #21 (line in Coconut source)
from prelude.Dhall.Parser import exprFromText  #22 (line in Coconut source)
from prelude.Dhall.Parser import ParseError  #22 (line in Coconut source)
from prelude.Dhall.Pretty import prettyImport  #23 (line in Coconut source)
from prelude.Dhall.Syntax import Annot  #24 (line in Coconut source)
from prelude.Dhall.Syntax import App  #24 (line in Coconut source)
from prelude.Dhall.Syntax import BytesLit  #24 (line in Coconut source)
from prelude.Dhall.Syntax import chain  #24 (line in Coconut source)
from prelude.Dhall.Syntax import canonicalized  #24 (line in Coconut source)
from prelude.Dhall.Syntax import denote  #24 (line in Coconut source)
from prelude.Dhall.Syntax import Embed  #24 (line in Coconut source)
from prelude.Dhall.Syntax import embeds  #24 (line in Coconut source)
from prelude.Dhall.Syntax import Env  #24 (line in Coconut source)
from prelude.Dhall.Syntax import Expr  #24 (line in Coconut source)
from prelude.Dhall.Syntax import Field  #24 (line in Coconut source)
from prelude.Dhall.Syntax import Import  #24 (line in Coconut source)
from prelude.Dhall.Syntax import ImportType  #24 (line in Coconut source)
from prelude.Dhall.Syntax import List  #24 (line in Coconut source)
from prelude.Dhall.Syntax import ListLit  #24 (line in Coconut source)
from prelude.Dhall.Syntax import Local  #24 (line in Coconut source)
from prelude.Dhall.Syntax import Missing  #24 (line in Coconut source)
from prelude.Dhall.Syntax import Note  #24 (line in Coconut source)
from prelude.Dhall.Syntax import Op  #24 (line in Coconut source)
from prelude.Dhall.Syntax import overSubExpressions  #24 (line in Coconut source)
from prelude.Dhall.Syntax import Record  #24 (line in Coconut source)
from prelude.Dhall.Syntax import Remote  #24 (line in Coconut source)
from prelude.Dhall.Syntax import shallowDenote  #24 (line in Coconut source)
from prelude.Dhall.Syntax import Text  #24 (line in Coconut source)
from prelude.Dhall.Syntax import TextLit  #24 (line in Coconut source)
from prelude.Dhall.Syntax import Union  #24 (line in Coconut source)
from prelude.Dhall.TypeCheck import typeOf  #52 (line in Coconut source)
from prelude.Dhall.TypeCheck import TypeError_  #52 (line in Coconut source)

if TYPE_CHECKING:  #54 (line in Coconut source)
    Headers = _coconut.TypeAliasType("Headers", '_coconut.typing.Sequence[((_coconut.typing.Tuple[str, str]))]')  # type: _coconut.typing.TypeAlias  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    Headers = _coconut_type_alias('Headers', '_coconut.typing.Sequence[((_coconut.typing.Tuple[str, str]))]', _coconut.globals())  #54 (line in Coconut source)



# What can go wrong:


class _coconut_union_ImportFailure(_coconut.union_base):  #60 (line in Coconut source)
    """Why something couldn't be imported (which can also be a TypeError_, or a ParseError)."""  #61 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    if TYPE_CHECKING:  #60 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Cycle], _coconut.typing.Type[ReferentiallyOpaque], _coconut.typing.Type[MissingFile], _coconut.typing.Type[MissingEnvironmentVariable], _coconut.typing.Type[HashMismatch], _coconut.typing.Type[NotCORSCompliant], _coconut.typing.Type[HTTPFailure], _coconut.typing.Type[NotDhall]], ...]]'  #60 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ImportFailure]]'  #60 (line in Coconut source)
    else:  #60 (line in Coconut source)
        _coconut_union_variants = ('Cycle', 'ReferentiallyOpaque', 'MissingFile', 'MissingEnvironmentVariable', 'HashMismatch', 'NotCORSCompliant', 'HTTPFailure', 'NotDhall')  #60 (line in Coconut source)

    def __str__(self: ImportFailure) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #72 (line in Coconut source)
        _coconut_case_match_to_0 = self  #73 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #74 (line in Coconut source)
        if TYPE_CHECKING:  #74 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #74 (line in Coconut source)
            _coconut_match_set_name_import_ = _coconut.unmatched  #74 (line in Coconut source)
            import_ = _coconut.unmatched  #74 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Cycle):  #74 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Cycle and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Cycle, 'Cycle', 1)  #74 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #74 (line in Coconut source)
                _coconut_match_set_name_import_ = _coconut_match_temp_0[0]  #74 (line in Coconut source)
                _coconut_case_match_check_0 = True  #74 (line in Coconut source)
        if _coconut_case_match_check_0:  #74 (line in Coconut source)
            import_ = _coconut_match_set_name_import_  #74 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #74 (line in Coconut source)
            return f"Cyclic import: {prettyImport(import_)}"  #74 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #75 (line in Coconut source)
            if TYPE_CHECKING:  #75 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #75 (line in Coconut source)
                _coconut_match_set_name_import_ = _coconut.unmatched  #75 (line in Coconut source)
                import_ = _coconut.unmatched  #75 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, ReferentiallyOpaque):  #75 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is ReferentiallyOpaque and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, ReferentiallyOpaque, 'ReferentiallyOpaque', 1)  #75 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #75 (line in Coconut source)
                    _coconut_match_set_name_import_ = _coconut_match_temp_1[0]  #75 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #75 (line in Coconut source)
            if _coconut_case_match_check_0:  #75 (line in Coconut source)
                import_ = _coconut_match_set_name_import_  #75 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #75 (line in Coconut source)
                return (f"Referentially opaque import: {prettyImport(import_)}")  #76 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #78 (line in Coconut source)
            if TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #78 (line in Coconut source)
                _coconut_match_set_name_path = _coconut.unmatched  #78 (line in Coconut source)
                path = _coconut.unmatched  #78 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, MissingFile):  #78 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is MissingFile and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, MissingFile, 'MissingFile', 1)  #78 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #78 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_2[0]  #78 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_case_match_check_0:  #78 (line in Coconut source)
                path = _coconut_match_set_name_path  #78 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #78 (line in Coconut source)
                return f"Missing file {path}"  #78 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #79 (line in Coconut source)
            if TYPE_CHECKING:  #79 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #79 (line in Coconut source)
                _coconut_match_set_name_name = _coconut.unmatched  #79 (line in Coconut source)
                name = _coconut.unmatched  #79 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, MissingEnvironmentVariable):  #79 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is MissingEnvironmentVariable and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, MissingEnvironmentVariable, 'MissingEnvironmentVariable', 1)  #79 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #79 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_3[0]  #79 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #79 (line in Coconut source)
            if _coconut_case_match_check_0:  #79 (line in Coconut source)
                name = _coconut_match_set_name_name  #79 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #79 (line in Coconut source)
                return (f"Missing environment variable: {name}")  #80 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #82 (line in Coconut source)
            if TYPE_CHECKING:  #82 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #82 (line in Coconut source)
                _coconut_match_set_name_expected = _coconut.unmatched  #82 (line in Coconut source)
                _coconut_match_set_name_actual = _coconut.unmatched  #82 (line in Coconut source)
                expected = _coconut.unmatched  #82 (line in Coconut source)
                actual = _coconut.unmatched  #82 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, HashMismatch):  #82 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is HashMismatch and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, HashMismatch, 'HashMismatch', 2)  #82 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #82 (line in Coconut source)
                    _coconut_match_set_name_expected = _coconut_match_temp_4[0]  #82 (line in Coconut source)
                    _coconut_match_set_name_actual = _coconut_match_temp_4[1]  #82 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #82 (line in Coconut source)
            if _coconut_case_match_check_0:  #82 (line in Coconut source)
                expected = _coconut_match_set_name_expected  #82 (line in Coconut source)
                actual = _coconut_match_set_name_actual  #82 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #82 (line in Coconut source)
                return f"Import integrity check failed\n\nExpected hash:\n\n↳ {expected.hex()}\n\nActual hash:\n\n↳ {actual.hex()}"  #83 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #84 (line in Coconut source)
            if TYPE_CHECKING:  #84 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #84 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, NotCORSCompliant):  #84 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is NotCORSCompliant and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, NotCORSCompliant, 'NotCORSCompliant', 2)  #84 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #84 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #84 (line in Coconut source)
                return "Not CORS compliant"  #84 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #85 (line in Coconut source)
            if TYPE_CHECKING:  #85 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #85 (line in Coconut source)
                _coconut_match_set_name_url = _coconut.unmatched  #85 (line in Coconut source)
                _coconut_match_set_name_reason = _coconut.unmatched  #85 (line in Coconut source)
                url = _coconut.unmatched  #85 (line in Coconut source)
                reason = _coconut.unmatched  #85 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, HTTPFailure):  #85 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is HTTPFailure and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, HTTPFailure, 'HTTPFailure', 2)  #85 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #85 (line in Coconut source)
                    _coconut_match_set_name_url = _coconut_match_temp_6[0]  #85 (line in Coconut source)
                    _coconut_match_set_name_reason = _coconut_match_temp_6[1]  #85 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_case_match_check_0:  #85 (line in Coconut source)
                url = _coconut_match_set_name_url  #85 (line in Coconut source)
                reason = _coconut_match_set_name_reason  #85 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #85 (line in Coconut source)
                return f"{reason}\n\nURL: {url}"  #85 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #86 (line in Coconut source)
            if TYPE_CHECKING:  #86 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #86 (line in Coconut source)
                _coconut_match_set_name_reason = _coconut.unmatched  #86 (line in Coconut source)
                reason = _coconut.unmatched  #86 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, NotDhall):  #86 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is NotDhall and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, NotDhall, 'NotDhall', 1)  #86 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #86 (line in Coconut source)
                    _coconut_match_set_name_reason = _coconut_match_temp_7[0]  #86 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_case_match_check_0:  #86 (line in Coconut source)
                reason = _coconut_match_set_name_reason  #86 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #86 (line in Coconut source)
                return reason  #86 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #73 (line in Coconut source)
            if TYPE_CHECKING:  #73 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #73 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Cycle) or _coconut.isinstance(_coconut_case_match_to_0, ReferentiallyOpaque) or _coconut.isinstance(_coconut_case_match_to_0, MissingFile) or _coconut.isinstance(_coconut_case_match_to_0, MissingEnvironmentVariable) or _coconut.isinstance(_coconut_case_match_to_0, HashMismatch) or _coconut.isinstance(_coconut_case_match_to_0, NotCORSCompliant) or _coconut.isinstance(_coconut_case_match_to_0, HTTPFailure) or _coconut.isinstance(_coconut_case_match_to_0, NotDhall):  #73 (line in Coconut source)
                    _coconut.match_already_handled()  #73 (line in Coconut source)
                else:  #73 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #73 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #73 (line in Coconut source)

        raise _coconut_MatchError('match self:', _coconut_case_match_to_0)  #73 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #60 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ImportFailure = _coconut.class_named(_coconut_py_str('ImportFailure'))(_coconut_union_ImportFailure)  #60 (line in Coconut source)
class Cycle(_coconut_union_ImportFailure, _coconut.NamedTuple("Cycle", [("cyclicImport", 'Import')]), _coconut.union_variant):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('cyclicImport',)  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        cyclicImport: Import  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cyclicImport,) = _coconut.data_field_getters(1)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cyclicImport',))  #62 (line in Coconut source)
class ReferentiallyOpaque(_coconut_union_ImportFailure, _coconut.NamedTuple("ReferentiallyOpaque", [("opaqueImport", 'Import')]), _coconut.union_variant):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('opaqueImport',)  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        opaqueImport: Import  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (opaqueImport,) = _coconut.data_field_getters(1)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('opaqueImport',))  #63 (line in Coconut source)
class MissingFile(_coconut_union_ImportFailure, _coconut.NamedTuple("MissingFile", [("path", 'str')]), _coconut.union_variant):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('path',)  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        path: str  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #64 (line in Coconut source)
class MissingEnvironmentVariable(_coconut_union_ImportFailure, _coconut.NamedTuple("MissingEnvironmentVariable", [("name", 'str')]), _coconut.union_variant):  #65 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('name',)  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        name: str  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #65 (line in Coconut source)
class HashMismatch(_coconut_union_ImportFailure, _coconut.NamedTuple("HashMismatch", [("expectedHash", 'bytes'), ("actualHash", 'bytes')]), _coconut.union_variant):  #66 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('expectedHash', 'actualHash')  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        expectedHash: bytes  #66 (line in Coconut source)
        actualHash: bytes  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (expectedHash, actualHash,) = _coconut.data_field_getters(2)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('expectedHash', 'actualHash'))  #66 (line in Coconut source)
class NotCORSCompliant(_coconut_union_ImportFailure, _coconut.NamedTuple("NotCORSCompliant", [("expectedOrigins", '_coconut.typing.Sequence[str]'), ("actualOrigin", 'str')]), _coconut.union_variant):  #67 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('expectedOrigins', 'actualOrigin')  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        expectedOrigins: _coconut.typing.Sequence[str]  #67 (line in Coconut source)
        actualOrigin: str  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (expectedOrigins, actualOrigin,) = _coconut.data_field_getters(2)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('expectedOrigins', 'actualOrigin'))  #67 (line in Coconut source)
class HTTPFailure(_coconut_union_ImportFailure, _coconut.NamedTuple("HTTPFailure", [("url", 'str'), ("reason", 'str')]), _coconut.union_variant):  #68 (line in Coconut source)
    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('url', 'reason')  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        url: str  #68 (line in Coconut source)
        reason: str  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (url, reason,) = _coconut.data_field_getters(2)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('url', 'reason'))  #68 (line in Coconut source)
class NotDhall(_coconut_union_ImportFailure, _coconut.NamedTuple("NotDhall", [("reason", 'str')]), _coconut.union_variant):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('reason',)  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        reason: str  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reason,) = _coconut.data_field_getters(1)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reason',))  #69 (line in Coconut source)

if TYPE_CHECKING:  #60 (line in Coconut source)
    ImportFailure: _coconut.typing.TypeAlias = Cycle | ReferentiallyOpaque | MissingFile | MissingEnvironmentVariable | HashMismatch | NotCORSCompliant | HTTPFailure | NotDhall  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    _coconut_union_ImportFailure.__union_variants__ = (Cycle, ReferentiallyOpaque, MissingFile, MissingEnvironmentVariable, HashMismatch, NotCORSCompliant, HTTPFailure, NotDhall)  #60 (line in Coconut source)
    _coconut_union_ImportFailure.__union__ = _coconut_union_ImportFailure  #60 (line in Coconut source)
    ImportFailure = _coconut_union_ImportFailure  #60 (line in Coconut source)

class Imported(_coconut.NamedTuple("Imported", [("importStack", '_coconut.typing.Sequence[Import]'), ("nested", 'T.Any')])):  #89 (line in Coconut source)
    """
    data Imported e = Imported { importStack :: NonEmpty Chained, nested :: e }
    -- something that went wrong, with the imports that it was in, from the outside in
    """  #93 (line in Coconut source)

    __slots__ = ()  #89 (line in Coconut source)
    _coconut_is_data = True  #89 (line in Coconut source)
    __match_args__ = ('importStack', 'nested')  #89 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #89 (line in Coconut source)
    def __eq__(self, other):  #89 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #89 (line in Coconut source)
    def __hash__(self):  #89 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        importStack: _coconut.typing.Sequence[Import]  #89 (line in Coconut source)
        nested: T.Any  #89 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #89 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #89 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #89 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #89 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #89 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (importStack, nested,) = _coconut.data_field_getters(2)  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)

    def __str__(self) -> str:  #95 (line in Coconut source)
        chain_ = "\n".join(  #96 (line in Coconut source)
            [f"{'  ' * i}↳ {prettyImport(import_)}"  #97 (line in Coconut source)
            for i, import_ in enumerate(self.importStack)])  #98 (line in Coconut source)
        return f"\n{chain_}\n\n{self.nested}" if chain_ else str(self.nested)  #100 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('importStack', 'nested'))  #100 (line in Coconut source)

class MissingImports(Exception):  #103 (line in Coconut source)
    """
    newtype MissingImports = MissingImports [SomeException]
    -- every way that something could have been imported, and why it wasn't
    """  #107 (line in Coconut source)

    def __init__(self, *errors: Imported):  #109 (line in Coconut source)
        super().__init__(*errors)  #110 (line in Coconut source)
        self.errors = errors  # NOQA (exceptions have to be mutable)  #111 (line in Coconut source)


    def __str__(self) -> str:  #113 (line in Coconut source)
        _coconut_case_match_to_1 = self.errors  #114 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #115 (line in Coconut source)
        if not TYPE_CHECKING:  #115 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_1) if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0)) else -1  #115 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #115 (line in Coconut source)
            if TYPE_CHECKING:  #115 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #115 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #115 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 0):  #115 (line in Coconut source)
                _coconut_case_match_check_1 = True  #115 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #115 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ()\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #115 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #115 (line in Coconut source)
            return "Error: No valid imports"  #115 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #116 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #116 (line in Coconut source)
                if TYPE_CHECKING:  #116 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #116 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #116 (line in Coconut source)
                    _coconut_match_set_name_error = _coconut.unmatched  #116 (line in Coconut source)
                    error = _coconut.unmatched  #116 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 1):  #116 (line in Coconut source)
                    _coconut_match_set_name_error = _coconut_case_match_to_1[0]  #116 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #116 (line in Coconut source)
                if _coconut_case_match_check_1:  #116 (line in Coconut source)
                    error = _coconut_match_set_name_error  #116 (line in Coconut source)
                if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #116 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (error,)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #116 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #116 (line in Coconut source)
                return str(error)  #116 (line in Coconut source)
        if TYPE_CHECKING:  #117 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #117 (line in Coconut source)
        errors = _coconut_case_match_to_1  #117 (line in Coconut source)
        return ("Error: Failed to resolve imports. Error list:\n\n"  #118 (line in Coconut source)
            + "\n\n".join(_coconut.map(str, errors)))  #119 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #117 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #117 (line in Coconut source)

def _is_final(err: MissingImports) -> bool:  #123 (line in Coconut source)
    """Whether this is something that ? doesn't go on from, since something was there, but it was wrong."""  #124 (line in Coconut source)
    return any(  #125 (line in Coconut source)
        ((isinstance)(error.nested, (TypeError_, ParseError, Cycle, HashMismatch))  #126 (line in Coconut source)
        for error in err.errors))  #127 (line in Coconut source)


# Statuses:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_final)  #123 (line in Coconut source)


class Status(T.NamedTuple):  #134 (line in Coconut source)
    """
    data Status
    -- how imports are done: where from, whether ~/.cache/dhall is used, how to
    --  get something from the web (to change that, give readRemote), and the
    --  imports that are being done, from the inside out
    """  #140 (line in Coconut source)
    stack: T.Tuple[Import, ...]  #141 (line in Coconut source)
    useCache: bool = True  #142 (line in Coconut source)
    readRemote: _coconut.typing.Optional[(_coconut.typing.Callable[[Remote, Headers], (_coconut.typing.Tuple[bytes, _coconut.typing.Sequence[str]])])] = None  #143 (line in Coconut source)
    cache: T.Dict[bytes, Expr] = {}  # (statusAt makes a new one)  #144 (line in Coconut source)
    originHeaders: T.Dict[str, T.Mapping[str, Headers]] = {}  #145 (line in Coconut source)


    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #145 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #145 (line in Coconut source)

def statusAt(  #148 (line in Coconut source)
    directory: str,  #149 (line in Coconut source)
    useCache: bool=True,  #150 (line in Coconut source)
    readRemote: _coconut.typing.Optional[(_coconut.typing.Callable[[Remote, Headers], (_coconut.typing.Tuple[bytes, _coconut.typing.Sequence[str]])])]=None  #151 (line in Coconut source)
    ) -> Status:  #152 (line in Coconut source)
    """
    emptyStatus :: FilePath -> Status
    -- for importing from a directory. readRemote takes a URL and headers, and
    --  gives what's there, and any Access-Control-Allow-Origin headers
    """  #157 (line in Coconut source)
    parts = [part for part in directory.split(_os.sep) if part not in ("", ".")]  #158 (line in Coconut source)
    root = Import(Local("" if _os.path.isabs(directory) else ".", (*parts, ".")))  #159 (line in Coconut source)
    return Status((root,), useCache, readRemote, {}, {})  #160 (line in Coconut source)


# Loading:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(statusAt)  #148 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def load(e: Expr) -> IO[Expr]:  #166 (line in Coconut source)
    """
    load :: Expr Src Import -> IO (Expr Src Void)
    -- an expression without imports, which are from the current directory
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(loadWith)(statusAt("."), e)  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(load)  #166 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def loadRelativeTo(directory: str, e: Expr, useCache: bool=True) -> IO[Expr]:  #174 (line in Coconut source)
    """
    loadRelativeTo :: FilePath -> SemanticCacheMode -> Expr Src Import -> IO (Expr Src Void)
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(loadWith)(statusAt(directory, useCache), e)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadRelativeTo)  #174 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def loadWith(status: Status, e: Expr) -> IO[Expr]:  #181 (line in Coconut source)
    """
    loadWith :: Expr Src Import -> StateT Status IO (Expr Src Void)
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _loaded(status, e))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadWith)  #181 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def assertNoImports(e: Expr) -> IO[Expr]:  #188 (line in Coconut source)
    """
    assertNoImports :: MonadIO io => Expr Src Import -> io (Expr Src Void)
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _without_imports(e))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertNoImports)  #188 (line in Coconut source)


def _without_imports(e: Expr) -> Expr:  #195 (line in Coconut source)
    if embeds(e):  #196 (line in Coconut source)
        raise MissingImports(Imported((), NotDhall("Import resolution is disabled")))  #197 (line in Coconut source)
    return e  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_imports)  #195 (line in Coconut source)


if TYPE_CHECKING:  #201 (line in Coconut source)
    @_coconut_tco  #201 (line in Coconut source)
    def _loaded(status: Status, e: Expr) -> Expr:  #201 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Embed, 'Embed', 1)  # type: _coconut_matched_fields  #203 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Import, 'Import', 3)  # type: _coconut_matched_fields  #203 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Op, 'Op', 3)  # type: _coconut_matched_fields  #204 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Note, 'Note', 2)  # type: _coconut_matched_fields  #211 (line in Coconut source)
        if _coconut.isinstance(e, Embed) and _coconut.bool():  #203 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Embed)(e))[0]  #203 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Import)  #203 (line in Coconut source)
            import_ = _coconut_case_item_0  #203 (line in Coconut source)
            return _imported(status, import_)  #203 (line in Coconut source)
        if _coconut.isinstance(e, Op) and _coconut.bool():  #204 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Op)(e))[0]  #204 (line in Coconut source)
            assert _coconut_case_item_1 == "?"  #204 (line in Coconut source)
            left = _coconut.data_fields_tuple(_coconut.fields_of(Op)(e))[1]  #204 (line in Coconut source)
            right = _coconut.data_fields_tuple(_coconut.fields_of(Op)(e))[2]  #204 (line in Coconut source)
            try:  #205 (line in Coconut source)
                return _loaded(status, left)  #206 (line in Coconut source)
            except MissingImports as err:  #207 (line in Coconut source)
                if _is_final(err):  #208 (line in Coconut source)
                    raise  #209 (line in Coconut source)
                return _alternative(status, right, err)  #210 (line in Coconut source)

            return None  #204 (line in Coconut source)
        if _coconut.isinstance(e, Note):  #211 (line in Coconut source)
            source = _coconut_sentinel  #211 (line in Coconut source)
            _coconut_case_e_0 = _coconut.data_fields_tuple(_coconut.fields_of(Note)(e))[1]  #211 (line in Coconut source)
            return Note(source, _loaded(status, _coconut_case_e_0))  #211 (line in Coconut source)
        _coconut_case_e_1 = _coconut_sentinel  #212 (line in Coconut source)
        return overSubExpressions(_coconut_partial(_loaded, status), _coconut_case_e_1)  #212 (line in Coconut source)


else:  #201 (line in Coconut source)
    @_coconut_tco  #201 (line in Coconut source)
    @_coconut_match_params('0 status, e', {"status": 'Status', "e": 'Expr', "return": 'Expr'})  #201 (line in Coconut source)
    def _loaded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #201 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #201 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #201 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #201 (line in Coconut source)
        if not _coconut_match_check_0:  #203 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("status" not in _coconut_match_kwargs):  #203 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_args[0]  #203 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #203 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Embed if TYPE_CHECKING or _coconut_type(Embed) is _coconut_type else _coconut_checkable(Embed)):  #203 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Embed, 'Embed', 1)  # type: _coconut_matched_fields  #203 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #203 (line in Coconut source)
                        _coconut_match_set_name_import_ = _coconut_match_temp_9[0]  #203 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[0]  #203 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_10, Import if TYPE_CHECKING or _coconut_type(Import) is _coconut_type else _coconut_checkable(Import)):  #203 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Import, 'Import', 3)  # type: _coconut_matched_fields  #203 (line in Coconut source)
                            if _coconut_match_temp_11 is not None:  #203 (line in Coconut source)
                                if not _coconut_match_kwargs:  #203 (line in Coconut source)
                                    _coconut_match_check_0 = True  #203 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #203 (line in Coconut source)
                                _coconut_match_check_0 = None  #203 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_10, Import, 'Import', 3, ())  #203 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #203 (line in Coconut source)
                        _coconut_match_check_0 = None  #203 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, Embed, 'Embed', 1, ())  #203 (line in Coconut source)
            if _coconut_match_check_0:  #203 (line in Coconut source)
                status = _coconut_match_set_name_status  #203 (line in Coconut source)
                import_ = _coconut_match_set_name_import_  #203 (line in Coconut source)

                return _coconut_tail_call_of(_imported)(status, import_)  #203 (line in Coconut source)

        if not _coconut_match_check_0:  #204 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("status" not in _coconut_match_kwargs):  #204 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_args[0]  #204 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #204 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Op if TYPE_CHECKING or _coconut_type(Op) is _coconut_type else _coconut_checkable(Op)):  #204 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Op, 'Op', 3)  # type: _coconut_matched_fields  #204 (line in Coconut source)
                    if (_coconut_match_temp_13 is not None) and (_coconut_match_temp_13[0] == "?"):  #204 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_13[1]  #204 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_13[2]  #204 (line in Coconut source)
                        if not _coconut_match_kwargs:  #204 (line in Coconut source)
                            _coconut_match_check_0 = True  #204 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #204 (line in Coconut source)
                        _coconut_match_check_0 = None  #204 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, Op, 'Op', 3, ())  #204 (line in Coconut source)
            if _coconut_match_check_0:  #204 (line in Coconut source)
                status = _coconut_match_set_name_status  #204 (line in Coconut source)
                left = _coconut_match_set_name_left  #204 (line in Coconut source)
                right = _coconut_match_set_name_right  #204 (line in Coconut source)

                try:  #205 (line in Coconut source)
                    return _loaded(status, left)  #206 (line in Coconut source)
                except MissingImports as err:  #207 (line in Coconut source)
                    if _is_final(err):  #208 (line in Coconut source)
                        raise  #209 (line in Coconut source)
                    return _coconut_tail_call_of(_alternative)(status, right, err)  #210 (line in Coconut source)

        if not _coconut_match_check_0:  #211 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("status" not in _coconut_match_kwargs):  #211 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_args[0]  #211 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #211 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Note if TYPE_CHECKING or _coconut_type(Note) is _coconut_type else _coconut_checkable(Note)):  #211 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Note, 'Note', 2)  # type: _coconut_matched_fields  #211 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #211 (line in Coconut source)
                        _coconut_match_set_name_source = _coconut_match_temp_15[0]  #211 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_15[1]  #211 (line in Coconut source)
                        if not _coconut_match_kwargs:  #211 (line in Coconut source)
                            _coconut_match_check_0 = True  #211 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #211 (line in Coconut source)
                        _coconut_match_check_0 = None  #211 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_14, Note, 'Note', 2, ())  #211 (line in Coconut source)
            if _coconut_match_check_0:  #211 (line in Coconut source)
                status = _coconut_match_set_name_status  #211 (line in Coconut source)
                source = _coconut_match_set_name_source  #211 (line in Coconut source)
                e = _coconut_match_set_name_e  #211 (line in Coconut source)

                return _coconut_tail_call_of(Note)(source, _loaded(status, e))  #211 (line in Coconut source)

        if not _coconut_match_check_0:  #212 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("status" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("e" in _coconut_match_kwargs)):  #212 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("status")  #212 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #212 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_temp_16  #212 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_17  #212 (line in Coconut source)
                if not _coconut_match_kwargs:  #212 (line in Coconut source)
                    _coconut_match_check_0 = True  #212 (line in Coconut source)
            if _coconut_match_check_0:  #212 (line in Coconut source)
                status = _coconut_match_set_name_status  #212 (line in Coconut source)
                e = _coconut_match_set_name_e  #212 (line in Coconut source)

                return _coconut_tail_call_of(overSubExpressions)(_coconut_partial(_loaded, status), e)  #212 (line in Coconut source)



        if not _coconut_match_check_0:  #201 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _loaded', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #201 (line in Coconut source)




def _alternative(status: Status, e: Expr, first: MissingImports) -> Expr:  #215 (line in Coconut source)
    """What's after a ?, if what was before it couldn't be imported."""  #216 (line in Coconut source)
    try:  #217 (line in Coconut source)
        return _loaded(status, e)  #218 (line in Coconut source)
    except MissingImports as err:  #219 (line in Coconut source)
        raise (  #220 (line in Coconut source)
            err if _is_final(err) else MissingImports(*first.errors, *err.errors)  #221 (line in Coconut source)
            ) from None  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alternative)  #215 (line in Coconut source)


def _failed_import(status: Status, failure: T.Any) -> MissingImports:  #225 (line in Coconut source)
    return MissingImports(Imported(status.stack[-2::-1], failure))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failed_import)  #225 (line in Coconut source)


def _is_local(import_: Import) -> bool:  #229 (line in Coconut source)
    return (isinstance)(import_.type, (Local, Env))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_local)  #229 (line in Coconut source)


def _imported(status: Status, import_: Import) -> Expr:  #232 (line in Coconut source)
    parent = status.stack[0]  #233 (line in Coconut source)
    child = chain(parent, _with_headers(status, import_))  #234 (line in Coconut source)
    if import_.mode != "Location" and _is_local(child) and not _is_local(parent):  #235 (line in Coconut source)
        raise _failed_import(status, ReferentiallyOpaque(import_))  #236 (line in Coconut source)
    if child in status.stack:  #237 (line in Coconut source)
        raise _failed_import(status, Cycle(import_))  #238 (line in Coconut source)
    key = encodeExpression(Embed(child))  #239 (line in Coconut source)
    if key not in status.cache:  #240 (line in Coconut source)
        inner = status._replace(stack=(child, *status.stack))  #241 (line in Coconut source)
        status.cache[key] = _from_cache(inner, child) if child.hash is not None and child.mode != "Location" else _fetched(inner, child)  # NOQA (a cache)  #242 (line in Coconut source)
    return status.cache[key]  #243 (line in Coconut source)


# The cache of what has a hash:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_imported)  #232 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def _cache_file(hash_: bytes) -> str:  #249 (line in Coconut source)
    return _coconut_tail_call_of(_os.path.join)(  #250 (line in Coconut source)
        _os.environ.get("XDG_CACHE_HOME") or _os.path.expanduser("~/.cache"),  #251 (line in Coconut source)
        "dhall",  #252 (line in Coconut source)
        f"1220{hash_.hex()}")  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cache_file)  #249 (line in Coconut source)


def _from_cache(status: Status, child: Import) -> Expr:  #257 (line in Coconut source)
    """What an import with a hash is, from the cache if it's there."""  #258 (line in Coconut source)
    expected = T.cast(bytes, child.hash)  #259 (line in Coconut source)
    cached = _read_cache(status, expected)  #260 (line in Coconut source)
    if cached is not None:  #261 (line in Coconut source)
        return cached  #262 (line in Coconut source)
    e = alphaNormalize(_fetched(status, child))  #263 (line in Coconut source)
    actual = hashExpression(e)  #264 (line in Coconut source)
    if actual != expected:  #265 (line in Coconut source)
        raise _failed_import(status, HashMismatch(expected, actual))  #266 (line in Coconut source)
    if status.useCache:  #267 (line in Coconut source)
        _write_cache(_cache_file(expected), encodeExpression(e))  #268 (line in Coconut source)
    return e  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_cache)  #257 (line in Coconut source)


def _read_cache(status: Status, hash_: bytes) -> _coconut.typing.Optional[Expr]:  #272 (line in Coconut source)
    path = _cache_file(hash_)  #273 (line in Coconut source)
    if not status.useCache or not _os.path.isfile(path):  #274 (line in Coconut source)
        return None  #275 (line in Coconut source)
    with open(path, "rb") as file:  #276 (line in Coconut source)
        encoded = file.read()  #277 (line in Coconut source)
    if _sha256(encoded).digest() != hash_:  #278 (line in Coconut source)
        return None  #279 (line in Coconut source)
    _coconut_case_match_to_2 = decodeExpression(encoded)  #280 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #281 (line in Coconut source)
    if TYPE_CHECKING:  #281 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #281 (line in Coconut source)
        _coconut_match_set_name_e = _coconut.unmatched  #281 (line in Coconut source)
        e = _coconut.unmatched  #281 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #281 (line in Coconut source)
        _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #281 (line in Coconut source)
        if _coconut_match_temp_18 is not None:  #281 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_match_temp_18[0]  #281 (line in Coconut source)
            _coconut_case_match_check_2 = True  #281 (line in Coconut source)
    if _coconut_case_match_check_2:  #281 (line in Coconut source)
        e = _coconut_match_set_name_e  #281 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #281 (line in Coconut source)
        return e  #282 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #283 (line in Coconut source)
        if TYPE_CHECKING:  #283 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #283 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #283 (line in Coconut source)
            err = _coconut.unmatched  #283 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #283 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #283 (line in Coconut source)
            if _coconut_match_temp_19 is not None:  #283 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_19[0]  #283 (line in Coconut source)
                _coconut_case_match_check_2 = True  #283 (line in Coconut source)
        if _coconut_case_match_check_2:  #283 (line in Coconut source)
            err = _coconut_match_set_name_err  #283 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #283 (line in Coconut source)
            raise _failed_import(status, NotDhall(err))  #284 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #280 (line in Coconut source)
        if TYPE_CHECKING:  #280 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #280 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #280 (line in Coconut source)
                _coconut.match_already_handled()  #280 (line in Coconut source)
            else:  #280 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #280 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #280 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_cache)  #272 (line in Coconut source)


def cacheExpression(e: Expr) -> bytes:  #287 (line in Coconut source)
    """
    writeExpressionToSemanticCache :: Expr Void Void -> IO ()
    -- puts an expression that's in alpha-normal form in ~/.cache/dhall, and
    --  gives its hash
    """  #292 (line in Coconut source)
    encoded = encodeExpression(e)  #293 (line in Coconut source)
    hash_ = _sha256(encoded).digest()  #294 (line in Coconut source)
    _write_cache(_cache_file(hash_), encoded)  #295 (line in Coconut source)
    return hash_  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cacheExpression)  #287 (line in Coconut source)


def _write_cache(path: str, encoded: bytes) -> None:  #299 (line in Coconut source)
    """Writes to the cache, if that's possible."""  #300 (line in Coconut source)
    temporary = f"{path}.{_os.getpid()}"  #301 (line in Coconut source)
    try:  #302 (line in Coconut source)
        _os.makedirs(_os.path.dirname(path), exist_ok=True)  #303 (line in Coconut source)
        with open(temporary, "wb") as file:  #304 (line in Coconut source)
            file.write(encoded)  #305 (line in Coconut source)
        _os.replace(temporary, path)  #306 (line in Coconut source)
    except OSError:  #307 (line in Coconut source)
        return None  #308 (line in Coconut source)


# What an import is:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_cache)  #299 (line in Coconut source)


_LOCATION = Union({"Environment": Text, "Local": Text, "Missing": None, "Remote": Text})  #314 (line in Coconut source)


@_coconut_tco  #317 (line in Coconut source)
def _fetched(status: Status, child: Import) -> Expr:  #317 (line in Coconut source)
    _coconut_case_match_to_3 = child.mode  #318 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #319 (line in Coconut source)
    if TYPE_CHECKING:  #319 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #319 (line in Coconut source)
    if _coconut_case_match_to_3 == "Text":  #319 (line in Coconut source)
        _coconut_case_match_check_3 = True  #319 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #319 (line in Coconut source)
        return _coconut_tail_call_of(TextLit)((), _text_of(status, child.type))  #320 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #321 (line in Coconut source)
        if TYPE_CHECKING:  #321 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #321 (line in Coconut source)
        if _coconut_case_match_to_3 == "Bytes":  #321 (line in Coconut source)
            _coconut_case_match_check_3 = True  #321 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #321 (line in Coconut source)
            return _coconut_tail_call_of(BytesLit)(_bytes_of(status, child.type))  #322 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #323 (line in Coconut source)
        if TYPE_CHECKING:  #323 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #323 (line in Coconut source)
        if _coconut_case_match_to_3 == "Location":  #323 (line in Coconut source)
            _coconut_case_match_check_3 = True  #323 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #323 (line in Coconut source)
            return _coconut_tail_call_of(_location)(child.type)  #324 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #325 (line in Coconut source)
        return _coconut_tail_call_of(_evaluated)(status, child.type)  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fetched)  #317 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def _evaluated(status: Status, tp: ImportType) -> Expr:  #329 (line in Coconut source)
    """The normal form of the code that's somewhere, once it has a type."""  #330 (line in Coconut source)
    _coconut_case_match_to_4 = exprFromText(_name_of(tp), _text_of(status, tp))  #331 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #332 (line in Coconut source)
    if TYPE_CHECKING:  #332 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #332 (line in Coconut source)
        _coconut_match_set_name_err = _coconut.unmatched  #332 (line in Coconut source)
        err = _coconut.unmatched  #332 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #332 (line in Coconut source)
        _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_4, Left, 'Left', 1)  # type: _coconut_matched_fields  #332 (line in Coconut source)
        if _coconut_match_temp_20 is not None:  #332 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_20[0]  #332 (line in Coconut source)
            _coconut_case_match_check_4 = True  #332 (line in Coconut source)
    if _coconut_case_match_check_4:  #332 (line in Coconut source)
        err = _coconut_match_set_name_err  #332 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #332 (line in Coconut source)
        raise _failed_import(status, err)  #333 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #334 (line in Coconut source)
        if TYPE_CHECKING:  #334 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #334 (line in Coconut source)
            _coconut_match_set_name_parsed = _coconut.unmatched  #334 (line in Coconut source)
            parsed = _coconut.unmatched  #334 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #334 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_4, Right, 'Right', 1)  # type: _coconut_matched_fields  #334 (line in Coconut source)
            if _coconut_match_temp_21 is not None:  #334 (line in Coconut source)
                _coconut_match_set_name_parsed = _coconut_match_temp_21[0]  #334 (line in Coconut source)
                _coconut_case_match_check_4 = True  #334 (line in Coconut source)
        if _coconut_case_match_check_4:  #334 (line in Coconut source)
            parsed = _coconut_match_set_name_parsed  #334 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #334 (line in Coconut source)
            e = _loaded(status, parsed)  #335 (line in Coconut source)
            if (isinstance)(shallowDenote(parsed), Embed):  #336 (line in Coconut source)
                return _coconut_tail_call_of(denote)(e)  #337 (line in Coconut source)
            _coconut_case_match_to_5 = typeOf(e)  #338 (line in Coconut source)
            _coconut_case_match_check_5 = False  # type: _coconut.bool  #339 (line in Coconut source)
            if TYPE_CHECKING:  #339 (line in Coconut source)
                _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #339 (line in Coconut source)
                _coconut_match_set_name_type_error = _coconut.unmatched  #339 (line in Coconut source)
                type_error = _coconut.unmatched  #339 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #339 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_5, Left, 'Left', 1)  # type: _coconut_matched_fields  #339 (line in Coconut source)
                if _coconut_match_temp_22 is not None:  #339 (line in Coconut source)
                    _coconut_match_set_name_type_error = _coconut_match_temp_22[0]  #339 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #339 (line in Coconut source)
            if _coconut_case_match_check_5:  #339 (line in Coconut source)
                type_error = _coconut_match_set_name_type_error  #339 (line in Coconut source)
            if _coconut_case_match_check_5 is True:  #339 (line in Coconut source)
                raise _failed_import(status, type_error)  #340 (line in Coconut source)
            if _coconut_case_match_check_5 is False:  #341 (line in Coconut source)
                if TYPE_CHECKING:  #341 (line in Coconut source)
                    _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #341 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_5, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #341 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_5, Right, 'Right', 1)  # type: _coconut_matched_fields  #341 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #341 (line in Coconut source)
                        _coconut_case_match_check_5 = True  #341 (line in Coconut source)
                if _coconut_case_match_check_5 is True:  #341 (line in Coconut source)
                    return _coconut_tail_call_of(normalize)(e)  #342 (line in Coconut source)


            if _coconut_case_match_check_5 is False:  #338 (line in Coconut source)
                if TYPE_CHECKING:  #338 (line in Coconut source)
                    _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #338 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #338 (line in Coconut source)
                        _coconut.match_already_handled()  #338 (line in Coconut source)
                    else:  #338 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_5)  #338 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_5)  #338 (line in Coconut source)

        else:  #331 (line in Coconut source)
            if TYPE_CHECKING:  #331 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #331 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #331 (line in Coconut source)
                    _coconut.match_already_handled()  #331 (line in Coconut source)
                else:  #331 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_4)  #331 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_4)  #331 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_evaluated)  #329 (line in Coconut source)


if TYPE_CHECKING:  #345 (line in Coconut source)
    @_coconut_tco  #345 (line in Coconut source)
    def _name_of(tp: ImportType) -> str:  #345 (line in Coconut source)
        """What an import is called in a message."""  #345 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, Env, 'Env', 1)  # type: _coconut_matched_fields  #348 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Local, 'Local', 2)  # type: _coconut_matched_fields  #349 (line in Coconut source)
        if _coconut.isinstance(tp, Env):  #348 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(Env)(tp))[0]  #348 (line in Coconut source)
            return name  #348 (line in Coconut source)
        if _coconut.isinstance(tp, Local):  #349 (line in Coconut source)
            _coconut_case_tp_0 = tp  #349 (line in Coconut source)
            return _os.path.abspath(_path_of(_coconut_case_tp_0))  #349 (line in Coconut source)
        return prettyImport(Import(_without_headers(tp)))  #350 (line in Coconut source)


else:  #345 (line in Coconut source)
    @_coconut_tco  #345 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'ImportType', "return": 'str'})  #345 (line in Coconut source)
    def _name_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #345 (line in Coconut source)
        """What an import is called in a message."""  #345 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #345 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #345 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #345 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #345 (line in Coconut source)
        if not _coconut_match_check_1:  #348 (line in Coconut source)
            if _coconut_match_args_len == 1:  #348 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #348 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Env if TYPE_CHECKING or _coconut_type(Env) is _coconut_type else _coconut_checkable(Env)):  #348 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Env, 'Env', 1)  # type: _coconut_matched_fields  #348 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #348 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_25[0]  #348 (line in Coconut source)
                        if not _coconut_match_kwargs:  #348 (line in Coconut source)
                            _coconut_match_check_1 = True  #348 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #348 (line in Coconut source)
                        _coconut_match_check_1 = None  #348 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_24, Env, 'Env', 1, ())  #348 (line in Coconut source)
            if _coconut_match_check_1:  #348 (line in Coconut source)
                name = _coconut_match_set_name_name  #348 (line in Coconut source)

                return name  #348 (line in Coconut source)

        if not _coconut_match_check_1:  #349 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #349 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #349 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #349 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, Local if TYPE_CHECKING or _coconut_type(Local) is _coconut_type else _coconut_checkable(Local)):  #349 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_26  #349 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Local, 'Local', 2)  # type: _coconut_matched_fields  #349 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #349 (line in Coconut source)
                        if not _coconut_match_kwargs:  #349 (line in Coconut source)
                            _coconut_match_check_1 = True  #349 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #349 (line in Coconut source)
                        _coconut_match_check_1 = None  #349 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_26, Local, 'Local', 2, ())  #349 (line in Coconut source)
            if _coconut_match_check_1:  #349 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #349 (line in Coconut source)

                return _coconut_tail_call_of(_os.path.abspath)(_path_of(tp))  #349 (line in Coconut source)

        if not _coconut_match_check_1:  #350 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #350 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #350 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #350 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_28  #350 (line in Coconut source)
                if not _coconut_match_kwargs:  #350 (line in Coconut source)
                    _coconut_match_check_1 = True  #350 (line in Coconut source)
            if _coconut_match_check_1:  #350 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #350 (line in Coconut source)

                return _coconut_tail_call_of(prettyImport)(Import(_without_headers(tp)))  #350 (line in Coconut source)



        if not _coconut_match_check_1:  #345 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _name_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #345 (line in Coconut source)




if TYPE_CHECKING:  #353 (line in Coconut source)
    @_coconut_tco  #353 (line in Coconut source)
    def _without_headers(tp: ImportType) -> ImportType:  #353 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, Remote, 'Remote', 5)  # type: _coconut_matched_fields  #355 (line in Coconut source)
        if _coconut.isinstance(tp, Remote):  #355 (line in Coconut source)
            url = tp  #355 (line in Coconut source)
            return url._replace(headers=None)  #355 (line in Coconut source)
        return tp  #356 (line in Coconut source)


else:  #353 (line in Coconut source)
    @_coconut_tco  #353 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'ImportType', "return": 'ImportType'})  #353 (line in Coconut source)
    def _without_headers(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #353 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #353 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #353 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #353 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #353 (line in Coconut source)
        if not _coconut_match_check_2:  #355 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #355 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("url" in _coconut_match_kwargs)):  #355 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("url")  #355 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Remote if TYPE_CHECKING or _coconut_type(Remote) is _coconut_type else _coconut_checkable(Remote)):  #355 (line in Coconut source)
                    _coconut_match_set_name_url = _coconut_match_temp_29  #355 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, Remote, 'Remote', 5)  # type: _coconut_matched_fields  #355 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #355 (line in Coconut source)
                        if not _coconut_match_kwargs:  #355 (line in Coconut source)
                            _coconut_match_check_2 = True  #355 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #355 (line in Coconut source)
                        _coconut_match_check_2 = None  #355 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_29, Remote, 'Remote', 5, ())  #355 (line in Coconut source)
            if _coconut_match_check_2:  #355 (line in Coconut source)
                url = _coconut_match_set_name_url  #355 (line in Coconut source)

                return _coconut_tail_call_of(url._replace)(headers=None)  #355 (line in Coconut source)

        if not _coconut_match_check_2:  #356 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #356 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #356 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #356 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_31  #356 (line in Coconut source)
                if not _coconut_match_kwargs:  #356 (line in Coconut source)
                    _coconut_match_check_2 = True  #356 (line in Coconut source)
            if _coconut_match_check_2:  #356 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #356 (line in Coconut source)

                return tp  #356 (line in Coconut source)



        if not _coconut_match_check_2:  #353 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _without_headers', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #353 (line in Coconut source)




if TYPE_CHECKING:  #359 (line in Coconut source)
    @_coconut_tco  #359 (line in Coconut source)
    def _location(tp: ImportType) -> Expr:  #359 (line in Coconut source)

        _coconut_case_fields_7 = _coconut_match_fields(None, Missing, 'Missing', 0)  # type: _coconut_matched_fields  #361 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Env, 'Env', 1)  # type: _coconut_matched_fields  #362 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Missing, _coconut.typing.cast(Missing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #361 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_0):  #361 (line in Coconut source)
            return Field(_LOCATION, "Missing")  #361 (line in Coconut source)
        if _coconut.isinstance(tp, Env):  #362 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(Env)(tp))[0]  #362 (line in Coconut source)
            return App(Field(_LOCATION, "Environment"), TextLit((), name))  #362 (line in Coconut source)
        return App(  #363 (line in Coconut source)
            Field(_LOCATION, "Local" if (isinstance)(tp, Local) else "Remote"),  #364 (line in Coconut source)
            TextLit((), prettyImport(Import(tp))))  #365 (line in Coconut source)


else:  #359 (line in Coconut source)
    @_coconut_tco  #359 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'ImportType', "return": 'Expr'})  #359 (line in Coconut source)
    def _location(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #359 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #359 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #359 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #359 (line in Coconut source)
        if not _coconut_match_check_3:  #361 (line in Coconut source)
            if _coconut_match_args_len == 1:  #361 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #361 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Missing if TYPE_CHECKING or _coconut_type(Missing) is _coconut_type else _coconut_checkable(Missing)):  #361 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, Missing, 'Missing', 0)  # type: _coconut_matched_fields  #361 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #361 (line in Coconut source)
                        if not _coconut_match_kwargs:  #361 (line in Coconut source)
                            _coconut_match_check_3 = True  #361 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #361 (line in Coconut source)
                        _coconut_match_check_3 = None  #361 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_32, Missing, 'Missing', 0, ())  #361 (line in Coconut source)
            if _coconut_match_check_3:  #361 (line in Coconut source)

                return _coconut_tail_call_of(Field)(_LOCATION, "Missing")  #361 (line in Coconut source)

        if not _coconut_match_check_3:  #362 (line in Coconut source)
            if _coconut_match_args_len == 1:  #362 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #362 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, Env if TYPE_CHECKING or _coconut_type(Env) is _coconut_type else _coconut_checkable(Env)):  #362 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, Env, 'Env', 1)  # type: _coconut_matched_fields  #362 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #362 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_35[0]  #362 (line in Coconut source)
                        if not _coconut_match_kwargs:  #362 (line in Coconut source)
                            _coconut_match_check_3 = True  #362 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #362 (line in Coconut source)
                        _coconut_match_check_3 = None  #362 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_34, Env, 'Env', 1, ())  #362 (line in Coconut source)
            if _coconut_match_check_3:  #362 (line in Coconut source)
                name = _coconut_match_set_name_name  #362 (line in Coconut source)

                return _coconut_tail_call_of(App)(Field(_LOCATION, "Environment"), TextLit((), name))  #362 (line in Coconut source)

        if not _coconut_match_check_3:  #363 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #363 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #363 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_36  #363 (line in Coconut source)
                if not _coconut_match_kwargs:  #363 (line in Coconut source)
                    _coconut_match_check_3 = True  #363 (line in Coconut source)
            if _coconut_match_check_3:  #363 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #363 (line in Coconut source)

                return _coconut_tail_call_of(App)(  #363 (line in Coconut source)
                    Field(_LOCATION, "Local" if (isinstance)(tp, Local) else "Remote"),  #364 (line in Coconut source)
                    TextLit((), prettyImport(Import(tp))))  #365 (line in Coconut source)



        if not _coconut_match_check_3:  #359 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _location', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #359 (line in Coconut source)




@_coconut_tco  #369 (line in Coconut source)
def _path_of(tp: Local) -> str:  #369 (line in Coconut source)
    """The path of a file."""  #370 (line in Coconut source)
    return _coconut_tail_call_of(_os.path.join)(  #371 (line in Coconut source)
        _os.path.expanduser("~") if tp.prefix == "~" else tp.prefix or _os.sep,  #372 (line in Coconut source)
        # (on Windows, what comes after a drive without a separator is relative to where that drive is)
        *(part + _os.sep if _os.path.splitdrive(part)[0] else part for part in tp.path))  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path_of)  #369 (line in Coconut source)


def _text_of(status: Status, tp: ImportType) -> str:  #378 (line in Coconut source)
    try:  #379 (line in Coconut source)
        return _bytes_of(status, tp).decode("utf-8")  #380 (line in Coconut source)
    except UnicodeDecodeError as err:  #381 (line in Coconut source)
        raise _failed_import(status, NotDhall(str(err))) from None  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text_of)  #378 (line in Coconut source)


if TYPE_CHECKING:  #385 (line in Coconut source)
    @_coconut_tco  #385 (line in Coconut source)
    def _bytes_of(status: Status, tp: ImportType) -> bytes:  #385 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #385 (line in Coconut source)
            if _coconut.isinstance(tp, _coconut.unhandled_data_type(Local, 2)[0] or Local) or _coconut.isinstance(tp, _coconut.unhandled_data_type(Env, 1)[0] or Env) or _coconut.isinstance(tp, _coconut.unhandled_data_type(Remote, 5)[0] or Remote) or _coconut.isinstance(tp, _coconut.unhandled_data_type(Missing, 0)[0] or Missing):  #385 (line in Coconut source)
                pass  #385 (line in Coconut source)
            else:  #385 (line in Coconut source)
                _coconut.match_must_be_total(tp)  #385 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Local, 'Local', 2)  # type: _coconut_matched_fields  #387 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Env, 'Env', 1)  # type: _coconut_matched_fields  #393 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Remote, 'Remote', 5)  # type: _coconut_matched_fields  #401 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Missing, 'Missing', 0)  # type: _coconut_matched_fields  #402 (line in Coconut source)
        if _coconut.isinstance(tp, Local):  #387 (line in Coconut source)
            _coconut_case_tp_1 = tp  #387 (line in Coconut source)
            path = _path_of(_coconut_case_tp_1)  #388 (line in Coconut source)
            if not _os.path.isfile(path):  #389 (line in Coconut source)
                raise _failed_import(status, MissingFile(path))  #390 (line in Coconut source)
            with open(path, "rb") as file:  #391 (line in Coconut source)
                return file.read()  #392 (line in Coconut source)

            return None  #387 (line in Coconut source)
        if _coconut.isinstance(tp, Env):  #393 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(Env)(tp))[0]  #393 (line in Coconut source)
            if name not in _os.environ:  #394 (line in Coconut source)
                raise _failed_import(status, MissingEnvironmentVariable(name))  #395 (line in Coconut source)
            return (  #396 (line in Coconut source)
                _os.environb[name.encode("utf-8")]  #397 (line in Coconut source)
                if _os.supports_bytes_environ  #398 (line in Coconut source)
                else _os.environ[name].encode("utf-8"))  #399 (line in Coconut source)
        if _coconut.isinstance(tp, Remote):  #401 (line in Coconut source)
            url = tp  #401 (line in Coconut source)
            return _remote(status, url)  #401 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Missing, _coconut.typing.cast(Missing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #402 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_1):  #402 (line in Coconut source)
            raise MissingImports()  #403 (line in Coconut source)


        # The web:


        raise _coconut.NotImplementedError  #385 (line in Coconut source)
else:  #385 (line in Coconut source)
    @_coconut_tco  #385 (line in Coconut source)
    @_coconut_match_params('0 status, tp', {"status": 'Status', "tp": 'ImportType', "return": 'bytes'})  #385 (line in Coconut source)
    def _bytes_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #385 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #385 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #385 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #385 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #385 (line in Coconut source)
        if not _coconut_match_check_4:  #387 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #387 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("status" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tp" in _coconut_match_kwargs)):  #387 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("status")  #387 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp")  #387 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, Local if TYPE_CHECKING or _coconut_type(Local) is _coconut_type else _coconut_checkable(Local)):  #387 (line in Coconut source)
                    _coconut_match_set_name_status = _coconut_match_temp_37  #387 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_38  #387 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, Local, 'Local', 2)  # type: _coconut_matched_fields  #387 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #387 (line in Coconut source)
                        if not _coconut_match_kwargs:  #387 (line in Coconut source)
                            _coconut_match_check_4 = True  #387 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_39 is None:  #387 (line in Coconut source)
                        _coconut_match_check_4 = None  #387 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_38, Local, 'Local', 2, ())  #387 (line in Coconut source)
            if _coconut_match_check_4:  #387 (line in Coconut source)
                status = _coconut_match_set_name_status  #387 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #387 (line in Coconut source)

                path = _path_of(tp)  #388 (line in Coconut source)
                if not _os.path.isfile(path):  #389 (line in Coconut source)
                    raise _failed_import(status, MissingFile(path))  #390 (line in Coconut source)
                with open(path, "rb") as file:  #391 (line in Coconut source)
                    return file.read()  #392 (line in Coconut source)

        if not _coconut_match_check_4:  #393 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #393 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("status" not in _coconut_match_kwargs):  #393 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_args[0]  #393 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1]  #393 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, Env if TYPE_CHECKING or _coconut_type(Env) is _coconut_type else _coconut_checkable(Env)):  #393 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, Env, 'Env', 1)  # type: _coconut_matched_fields  #393 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #393 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_41[0]  #393 (line in Coconut source)
                        if not _coconut_match_kwargs:  #393 (line in Coconut source)
                            _coconut_match_check_4 = True  #393 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_41 is None:  #393 (line in Coconut source)
                        _coconut_match_check_4 = None  #393 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_40, Env, 'Env', 1, ())  #393 (line in Coconut source)
            if _coconut_match_check_4:  #393 (line in Coconut source)
                status = _coconut_match_set_name_status  #393 (line in Coconut source)
                name = _coconut_match_set_name_name  #393 (line in Coconut source)

                if name not in _os.environ:  #394 (line in Coconut source)
                    raise _failed_import(status, MissingEnvironmentVariable(name))  #395 (line in Coconut source)
                if _os.supports_bytes_environ:  #398 (line in Coconut source)
                    return _os.environb[name.encode("utf-8")]  #397 (line in Coconut source)
                return _coconut_tail_call_of(_os.environ[name].encode)("utf-8")  #399 (line in Coconut source)

        if not _coconut_match_check_4:  #401 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #401 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("status" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("url" in _coconut_match_kwargs)):  #401 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("status")  #401 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("url")  #401 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Remote if TYPE_CHECKING or _coconut_type(Remote) is _coconut_type else _coconut_checkable(Remote)):  #401 (line in Coconut source)
                    _coconut_match_set_name_status = _coconut_match_temp_42  #401 (line in Coconut source)
                    _coconut_match_set_name_url = _coconut_match_temp_43  #401 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, Remote, 'Remote', 5)  # type: _coconut_matched_fields  #401 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #401 (line in Coconut source)
                        if not _coconut_match_kwargs:  #401 (line in Coconut source)
                            _coconut_match_check_4 = True  #401 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_44 is None:  #401 (line in Coconut source)
                        _coconut_match_check_4 = None  #401 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_43, Remote, 'Remote', 5, ())  #401 (line in Coconut source)
            if _coconut_match_check_4:  #401 (line in Coconut source)
                status = _coconut_match_set_name_status  #401 (line in Coconut source)
                url = _coconut_match_set_name_url  #401 (line in Coconut source)

                return _coconut_tail_call_of(_remote)(status, url)  #401 (line in Coconut source)

        if not _coconut_match_check_4:  #402 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #402 (line in Coconut source)
            if _coconut_match_args_len == 2:  #402 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1]  #402 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, Missing if TYPE_CHECKING or _coconut_type(Missing) is _coconut_type else _coconut_checkable(Missing)):  #402 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, Missing, 'Missing', 0)  # type: _coconut_matched_fields  #402 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #402 (line in Coconut source)
                        if not _coconut_match_kwargs:  #402 (line in Coconut source)
                            _coconut_match_check_4 = True  #402 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_46 is None:  #402 (line in Coconut source)
                        _coconut_match_check_4 = None  #402 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_45, Missing, 'Missing', 0, ())  #402 (line in Coconut source)
            if _coconut_match_check_4:  #402 (line in Coconut source)

                raise MissingImports()  #403 (line in Coconut source)






        if not _coconut_match_check_4:  #385 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bytes_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #385 (line in Coconut source)




def _remote(status: Status, url: Remote) -> bytes:  #409 (line in Coconut source)
    headers = dict(  #410 (line in Coconut source)
        (_coconut.itertools.chain.from_iterable(_coconut_func() for _coconut_func in (lambda: _header_list(url.headers), lambda: _origin_headers(status).get(_host(url), ())))))  #411 (line in Coconut source)
    fetch = status.readRemote if status.readRemote is not None else _coconut_partial(_read_http, status)  #413 (line in Coconut source)
    body, allowed = fetch(url, [*headers.items(),])  #414 (line in Coconut source)
    parent = status.stack[1].type  #415 (line in Coconut source)
    if (isinstance)(parent, Remote) and not _may_import(  #416 (line in Coconut source)
        allowed, _origin(parent), _origin(url)):  #417 (line in Coconut source)
        raise _failed_import(status, NotCORSCompliant(allowed, _origin(parent)))  #419 (line in Coconut source)
    return body  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_remote)  #409 (line in Coconut source)


def _may_import(allowed: _coconut.typing.Sequence[str], parent: str, child: str) -> bool:  #423 (line in Coconut source)
    return (parent == child or [*allowed,] in (["*",], [parent,]))  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_may_import)  #423 (line in Coconut source)


def _origin(url: Remote) -> str:  #428 (line in Coconut source)
    return f"{url.scheme}://{url.authority}"  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_origin)  #428 (line in Coconut source)


def _host(url: Remote) -> str:  #431 (line in Coconut source)
    """The host and port that headers are for."""  #432 (line in Coconut source)
    host = url.authority.rpartition("@")[2]  #433 (line in Coconut source)
    return (  #434 (line in Coconut source)
        host  #435 (line in Coconut source)
        if host.rpartition("]")[2].count(":")  #436 (line in Coconut source)
        else f"{host}:{(443 if url.scheme == 'https' else 80)}")  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_host)  #431 (line in Coconut source)


def _read_http(status: Status, url: Remote, headers: Headers) -> (_coconut.typing.Tuple[bytes, _coconut.typing.Sequence[str]]):  #441 (line in Coconut source)
    from prelude.Network.HTTP.Client import HttpException  #442 (line in Coconut source)
    from prelude.Network.HTTP.Client import parseRequest  #442 (line in Coconut source)
    from prelude.Network.HTTP.Simple import addRequestHeader  #443 (line in Coconut source)
    from prelude.Network.HTTP.Simple import httpBS  #443 (line in Coconut source)

    where = prettyImport(Import(_without_headers(url)))  #445 (line in Coconut source)
    try:  #446 (line in Coconut source)
        req = reduce(  #447 (line in Coconut source)
            lambda req, header: addRequestHeader(*header, req),  #448 (line in Coconut source)
            headers,  #449 (line in Coconut source)
            unIO(parseRequest(where)))  #450 (line in Coconut source)
        res = unIO(httpBS(req))  #452 (line in Coconut source)
    except (HttpException, OSError) as err:  #453 (line in Coconut source)
        raise _failed_import(status, HTTPFailure(where, str(err))) from None  #454 (line in Coconut source)
    if res.responseStatus.statusCode >= 300:  #455 (line in Coconut source)
        raise _failed_import(  #456 (line in Coconut source)
            status, HTTPFailure(where, f"HTTP status {res.responseStatus.statusCode}"))  #457 (line in Coconut source)
    return (  #459 (line in Coconut source)
        res.responseBody, [  #460 (line in Coconut source)
            x.decode()  #462 (line in Coconut source)
            for name, x in res.responseHeaders  #463 (line in Coconut source)
            if name == "Access-Control-Allow-Origin"])  #464 (line in Coconut source)


# Headers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_http)  #441 (line in Coconut source)


@_coconut_tco  #472 (line in Coconut source)
def _entries_type(key: str, value: str) -> Expr:  #472 (line in Coconut source)
    return _coconut_tail_call_of(App)(  #472 (line in Coconut source)
        List, Record({key: Text, value: Text}))  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entries_type)  #472 (line in Coconut source)


_HEADERS_TYPE = _entries_type("mapKey", "mapValue")  #477 (line in Coconut source)
_LEGACY_HEADERS_TYPE = _entries_type("header", "value")  #478 (line in Coconut source)
_ORIGIN_HEADERS_TYPE = App(List, Record({"mapKey": Text, "mapValue": _HEADERS_TYPE}))  #479 (line in Coconut source)


@_coconut_tco  #482 (line in Coconut source)
def _with_headers(status: Status, import_: Import) -> Import:  #482 (line in Coconut source)
    """An import whose headers are known."""  #483 (line in Coconut source)
    url = import_.type  #484 (line in Coconut source)
    if not (isinstance)(url, Remote) or url.headers is None:  #485 (line in Coconut source)
        return import_  #486 (line in Coconut source)
    headers = _loaded(status, url.headers)  #487 (line in Coconut source)
    _coconut_case_match_to_6 = typeOf(Annot(headers, _HEADERS_TYPE))  #488 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #489 (line in Coconut source)
    if TYPE_CHECKING:  #489 (line in Coconut source)
        _coconut_match_set_name_err = _coconut.unmatched  #489 (line in Coconut source)
        err = _coconut.unmatched  #489 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #489 (line in Coconut source)
        _coconut_match_temp_47 = _coconut_match_fields(_coconut_case_match_to_6, Left, 'Left', 1)  # type: _coconut_matched_fields  #489 (line in Coconut source)
        if _coconut_match_temp_47 is not None:  #489 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_47[0]  #489 (line in Coconut source)
            _coconut_case_match_check_6 = True  #489 (line in Coconut source)
    if _coconut_case_match_check_6:  #489 (line in Coconut source)
        err = _coconut_match_set_name_err  #489 (line in Coconut source)
    if _coconut_case_match_check_6 and not ((isinstance)(typeOf(Annot(headers, _LEGACY_HEADERS_TYPE)), Left)):  #489 (line in Coconut source)
        _coconut_case_match_check_6 = False  #489 (line in Coconut source)

    if _coconut_case_match_check_6 is True:  #489 (line in Coconut source)
        if TYPE_CHECKING:  #489 (line in Coconut source)
            assert (isinstance)(typeOf(Annot(headers, _LEGACY_HEADERS_TYPE)), Left)  #489 (line in Coconut source)
        raise _failed_import(status, err)  #490 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #491 (line in Coconut source)
        return _coconut_tail_call_of(import_._replace)(type=url._replace(headers=normalize(headers)))  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_headers)  #482 (line in Coconut source)


def _entries(e: T.Any) -> _coconut.typing.Sequence[((_coconut.typing.Tuple[str, Expr]))]:  #495 (line in Coconut source)
    """The entries of a list of records, in its normal form."""  #496 (line in Coconut source)
    fields = (  #497 (line in Coconut source)
        [[*x.fields.values(),] for x in T.cast(T.Any, e).items]  #498 (line in Coconut source)
        if (isinstance)(e, ListLit)  #499 (line in Coconut source)
        else [])  #500 (line in Coconut source)
    return [(key.end, value) for key, value in fields if (isinstance)(key, TextLit)]  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entries)  #495 (line in Coconut source)


def _header_list(e: _coconut.typing.Optional[Expr]) -> Headers:  #505 (line in Coconut source)
    return [(name, value.end) for name, value in _entries(e) if (isinstance)(value, TextLit)]  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_header_list)  #505 (line in Coconut source)


def _origin_headers(status: Status) -> T.Mapping[str, Headers]:  #510 (line in Coconut source)
    """The headers for each host, from DHALL_HEADERS or from ~/.config/dhall/headers.dhall."""  #511 (line in Coconut source)
    if "headers" not in status.originHeaders:  #512 (line in Coconut source)
        outside = status._replace(stack=status.stack[1:])  #513 (line in Coconut source)
        config = _os.environ.get("XDG_CONFIG_HOME") or _os.path.expanduser("~/.config")  #514 (line in Coconut source)
        file = canonicalized(  #515 (line in Coconut source)
            Local("", (*config.strip("/").split("/"), "dhall", "headers.dhall")))  #516 (line in Coconut source)
        e = _loaded(outside, reduce(_coconut_partial(Op, "?"), [  #518 (line in Coconut source)
            Embed(Import(Env("DHALL_HEADERS"))),  #519 (line in Coconut source)
            Embed(Import(file)),  #520 (line in Coconut source)
            ListLit(_ORIGIN_HEADERS_TYPE, ())]))  #521 (line in Coconut source)
        _coconut_case_match_to_7 = typeOf(Annot(e, _ORIGIN_HEADERS_TYPE))  #523 (line in Coconut source)
        _coconut_case_match_check_7 = False  # type: _coconut.bool  #524 (line in Coconut source)
        if TYPE_CHECKING:  #524 (line in Coconut source)
            _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #524 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #524 (line in Coconut source)
            err = _coconut.unmatched  #524 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #524 (line in Coconut source)
            _coconut_match_temp_48 = _coconut_match_fields(_coconut_case_match_to_7, Left, 'Left', 1)  # type: _coconut_matched_fields  #524 (line in Coconut source)
            if _coconut_match_temp_48 is not None:  #524 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_48[0]  #524 (line in Coconut source)
                _coconut_case_match_check_7 = True  #524 (line in Coconut source)
        if _coconut_case_match_check_7:  #524 (line in Coconut source)
            err = _coconut_match_set_name_err  #524 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #524 (line in Coconut source)
            raise _failed_import(status, err)  #525 (line in Coconut source)
        if _coconut_case_match_check_7 is False:  #526 (line in Coconut source)
            if TYPE_CHECKING:  #526 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #526 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #526 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_fields(_coconut_case_match_to_7, Right, 'Right', 1)  # type: _coconut_matched_fields  #526 (line in Coconut source)
                if _coconut_match_temp_49 is not None:  #526 (line in Coconut source)
                    _coconut_case_match_check_7 = True  #526 (line in Coconut source)
            if _coconut_case_match_check_7 is True:  #526 (line in Coconut source)
                status.originHeaders["headers"] = {host: _header_list(x) for host, x in _entries(normalize(e))}  # NOQA (a cache)  #527 (line in Coconut source)
        if _coconut_case_match_check_7 is False:  #523 (line in Coconut source)
            if TYPE_CHECKING:  #523 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #523 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #523 (line in Coconut source)
                    _coconut.match_already_handled()  #523 (line in Coconut source)
                else:  #523 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_7)  #523 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_7)  #523 (line in Coconut source)

    return status.originHeaders["headers"]  #528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_origin_headers)  #510 (line in Coconut source)


def hashExpressionToCode(e: Expr) -> str:  #531 (line in Coconut source)
    """
    hashExpressionToCode :: Expr Void Void -> Text
    -- the hash of an expression that's in alpha-normal form, as it is in an import
    """  #535 (line in Coconut source)
    return f"sha256:{hashExpression(e).hex()}"  #536 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hashExpressionToCode)  #531 (line in Coconut source)


__all__ = [  #539 (line in Coconut source)
    "Headers",  #540 (line in Coconut source)
    "ImportFailure",  #541 (line in Coconut source)
    "Cycle",  #542 (line in Coconut source)
    "ReferentiallyOpaque",  #543 (line in Coconut source)
    "MissingFile",  #544 (line in Coconut source)
    "MissingEnvironmentVariable",  #545 (line in Coconut source)
    "HashMismatch",  #546 (line in Coconut source)
    "NotCORSCompliant",  #547 (line in Coconut source)
    "HTTPFailure",  #548 (line in Coconut source)
    "NotDhall",  #549 (line in Coconut source)
    "Imported",  #550 (line in Coconut source)
    "MissingImports",  #551 (line in Coconut source)
    "Status",  #552 (line in Coconut source)
    "statusAt",  #553 (line in Coconut source)
    "load",  #554 (line in Coconut source)
    "loadRelativeTo",  #555 (line in Coconut source)
    "loadWith",  #556 (line in Coconut source)
    "assertNoImports",  #557 (line in Coconut source)
    "cacheExpression",  #558 (line in Coconut source)
    "hashExpressionToCode"]  #559 (line in Coconut source)
