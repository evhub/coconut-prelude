#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbd00f42

# Compiled with Coconut version 3.4.0-post_dev37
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
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #16 (line in Coconut source)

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
            _coconut_match_set_name_import_ = _coconut_sentinel  #74 (line in Coconut source)
            import_ = _coconut_sentinel  #74 (line in Coconut source)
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
                _coconut_match_set_name_import_ = _coconut_sentinel  #75 (line in Coconut source)
                import_ = _coconut_sentinel  #75 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, ReferentiallyOpaque):  #75 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is ReferentiallyOpaque and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, ReferentiallyOpaque, 'ReferentiallyOpaque', 1)  #75 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #75 (line in Coconut source)
                    _coconut_match_set_name_import_ = _coconut_match_temp_1[0]  #75 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #75 (line in Coconut source)
            if _coconut_case_match_check_0:  #75 (line in Coconut source)
                import_ = _coconut_match_set_name_import_  #75 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #75 (line in Coconut source)
                return f"Referentially opaque import: {prettyImport(import_)}"  #75 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #76 (line in Coconut source)
            if TYPE_CHECKING:  #76 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #76 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #76 (line in Coconut source)
                path = _coconut_sentinel  #76 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, MissingFile):  #76 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is MissingFile and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, MissingFile, 'MissingFile', 1)  #76 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #76 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_2[0]  #76 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #76 (line in Coconut source)
            if _coconut_case_match_check_0:  #76 (line in Coconut source)
                path = _coconut_match_set_name_path  #76 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #76 (line in Coconut source)
                return f"Missing file {path}"  #76 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #77 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #77 (line in Coconut source)
                name = _coconut_sentinel  #77 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, MissingEnvironmentVariable):  #77 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is MissingEnvironmentVariable and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, MissingEnvironmentVariable, 'MissingEnvironmentVariable', 1)  #77 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #77 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_3[0]  #77 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_case_match_check_0:  #77 (line in Coconut source)
                name = _coconut_match_set_name_name  #77 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #77 (line in Coconut source)
                return f"Missing environment variable: {name}"  #77 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #78 (line in Coconut source)
            if TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #78 (line in Coconut source)
                _coconut_match_set_name_expected = _coconut_sentinel  #78 (line in Coconut source)
                _coconut_match_set_name_actual = _coconut_sentinel  #78 (line in Coconut source)
                expected = _coconut_sentinel  #78 (line in Coconut source)
                actual = _coconut_sentinel  #78 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, HashMismatch):  #78 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is HashMismatch and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, HashMismatch, 'HashMismatch', 2)  #78 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #78 (line in Coconut source)
                    _coconut_match_set_name_expected = _coconut_match_temp_4[0]  #78 (line in Coconut source)
                    _coconut_match_set_name_actual = _coconut_match_temp_4[1]  #78 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_case_match_check_0:  #78 (line in Coconut source)
                expected = _coconut_match_set_name_expected  #78 (line in Coconut source)
                actual = _coconut_match_set_name_actual  #78 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #78 (line in Coconut source)
                return f"Import integrity check failed\n\nExpected hash:\n\n↳ {expected.hex()}\n\nActual hash:\n\n↳ {actual.hex()}"  #79 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #80 (line in Coconut source)
            if TYPE_CHECKING:  #80 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #80 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, NotCORSCompliant):  #80 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is NotCORSCompliant and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, NotCORSCompliant, 'NotCORSCompliant', 2)  #80 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #80 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #80 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #80 (line in Coconut source)
                return "Not CORS compliant"  #80 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #81 (line in Coconut source)
            if TYPE_CHECKING:  #81 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #81 (line in Coconut source)
                _coconut_match_set_name_url = _coconut_sentinel  #81 (line in Coconut source)
                _coconut_match_set_name_reason = _coconut_sentinel  #81 (line in Coconut source)
                url = _coconut_sentinel  #81 (line in Coconut source)
                reason = _coconut_sentinel  #81 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, HTTPFailure):  #81 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is HTTPFailure and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, HTTPFailure, 'HTTPFailure', 2)  #81 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #81 (line in Coconut source)
                    _coconut_match_set_name_url = _coconut_match_temp_6[0]  #81 (line in Coconut source)
                    _coconut_match_set_name_reason = _coconut_match_temp_6[1]  #81 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #81 (line in Coconut source)
            if _coconut_case_match_check_0:  #81 (line in Coconut source)
                url = _coconut_match_set_name_url  #81 (line in Coconut source)
                reason = _coconut_match_set_name_reason  #81 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #81 (line in Coconut source)
                return f"{reason}\n\nURL: {url}"  #81 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #82 (line in Coconut source)
            if TYPE_CHECKING:  #82 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #82 (line in Coconut source)
                _coconut_match_set_name_reason = _coconut_sentinel  #82 (line in Coconut source)
                reason = _coconut_sentinel  #82 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, NotDhall):  #82 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is NotDhall and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, NotDhall, 'NotDhall', 1)  #82 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #82 (line in Coconut source)
                    _coconut_match_set_name_reason = _coconut_match_temp_7[0]  #82 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #82 (line in Coconut source)
            if _coconut_case_match_check_0:  #82 (line in Coconut source)
                reason = _coconut_match_set_name_reason  #82 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #82 (line in Coconut source)
                return reason  #82 (line in Coconut source)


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
_coconut.class_named(_coconut_py_str('ImportFailure'))(_coconut_union_ImportFailure)  #60 (line in Coconut source)
class Cycle(_coconut_union_ImportFailure, _coconut.typing.NamedTuple("Cycle", [("cyclicImport", 'Import')]), _coconut.union_variant):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('cyclicImport',)  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #62 (line in Coconut source)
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
class ReferentiallyOpaque(_coconut_union_ImportFailure, _coconut.typing.NamedTuple("ReferentiallyOpaque", [("opaqueImport", 'Import')]), _coconut.union_variant):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('opaqueImport',)  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #63 (line in Coconut source)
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
class MissingFile(_coconut_union_ImportFailure, _coconut.typing.NamedTuple("MissingFile", [("path", 'str')]), _coconut.union_variant):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('path',)  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #64 (line in Coconut source)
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
class MissingEnvironmentVariable(_coconut_union_ImportFailure, _coconut.typing.NamedTuple("MissingEnvironmentVariable", [("name", 'str')]), _coconut.union_variant):  #65 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('name',)  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #65 (line in Coconut source)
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
class HashMismatch(_coconut_union_ImportFailure, _coconut.typing.NamedTuple("HashMismatch", [("expectedHash", 'bytes'), ("actualHash", 'bytes')]), _coconut.union_variant):  #66 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('expectedHash', 'actualHash')  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #66 (line in Coconut source)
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
class NotCORSCompliant(_coconut_union_ImportFailure, _coconut.typing.NamedTuple("NotCORSCompliant", [("expectedOrigins", '_coconut.typing.Sequence[str]'), ("actualOrigin", 'str')]), _coconut.union_variant):  #67 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('expectedOrigins', 'actualOrigin')  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #67 (line in Coconut source)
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
class HTTPFailure(_coconut_union_ImportFailure, _coconut.typing.NamedTuple("HTTPFailure", [("url", 'str'), ("reason", 'str')]), _coconut.union_variant):  #68 (line in Coconut source)
    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('url', 'reason')  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #68 (line in Coconut source)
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
class NotDhall(_coconut_union_ImportFailure, _coconut.typing.NamedTuple("NotDhall", [("reason", 'str')]), _coconut.union_variant):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('reason',)  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #69 (line in Coconut source)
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
    ImportFailure = Cycle | ReferentiallyOpaque | MissingFile | MissingEnvironmentVariable | HashMismatch | NotCORSCompliant | HTTPFailure | NotDhall  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    _coconut_union_ImportFailure.__union_variants__ = (Cycle, ReferentiallyOpaque, MissingFile, MissingEnvironmentVariable, HashMismatch, NotCORSCompliant, HTTPFailure, NotDhall)  #60 (line in Coconut source)
    _coconut_union_ImportFailure.__union__ = _coconut_union_ImportFailure  #60 (line in Coconut source)
    ImportFailure = _coconut_union_ImportFailure  #60 (line in Coconut source)

class Imported(_coconut.typing.NamedTuple("Imported", [("importStack", '_coconut.typing.Sequence[Import]'), ("nested", 'T.Any')])):  #85 (line in Coconut source)
    """
    data Imported e = Imported { importStack :: NonEmpty Chained, nested :: e }
    -- something that went wrong, with the imports that it was in, from the outside in
    """  #89 (line in Coconut source)

    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('importStack', 'nested')  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        importStack: _coconut.typing.Sequence[Import]  #85 (line in Coconut source)
        nested: T.Any  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (importStack, nested,) = _coconut.data_field_getters(2)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)

    def __str__(self) -> str:  #91 (line in Coconut source)
        chain_ = "\n".join((f"{'  ' * i}↳ {prettyImport(import_)}" for i, import_ in enumerate(self.importStack)))  #92 (line in Coconut source)
        return f"\n{chain_}\n\n{self.nested}" if chain_ else str(self.nested)  #93 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('importStack', 'nested'))  #93 (line in Coconut source)

class MissingImports(Exception):  #96 (line in Coconut source)
    """
    newtype MissingImports = MissingImports [SomeException]
    -- every way that something could have been imported, and why it wasn't
    """  #100 (line in Coconut source)

    def __init__(self, *errors: Imported):  #102 (line in Coconut source)
        super().__init__(*errors)  #103 (line in Coconut source)
        self.errors = errors  # NOQA (exceptions have to be mutable)  #104 (line in Coconut source)


    def __str__(self) -> str:  #106 (line in Coconut source)
        _coconut_case_match_to_1 = self.errors  #107 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #108 (line in Coconut source)
        if TYPE_CHECKING:  #108 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #108 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 0):  #108 (line in Coconut source)
            _coconut_case_match_check_1 = True  #108 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #108 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case () = "Error: No valid imports"\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #108 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #108 (line in Coconut source)
            return "Error: No valid imports"  #108 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #109 (line in Coconut source)
            if TYPE_CHECKING:  #109 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #109 (line in Coconut source)
                _coconut_match_set_name_error = _coconut_sentinel  #109 (line in Coconut source)
                error = _coconut_sentinel  #109 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 1):  #109 (line in Coconut source)
                _coconut_match_set_name_error = _coconut_case_match_to_1[0]  #109 (line in Coconut source)
                _coconut_case_match_check_1 = True  #109 (line in Coconut source)
            if _coconut_case_match_check_1:  #109 (line in Coconut source)
                error = _coconut_match_set_name_error  #109 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #109 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (error,) = str(error)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #109 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #109 (line in Coconut source)
                return str(error)  #109 (line in Coconut source)
        if TYPE_CHECKING:  #110 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #110 (line in Coconut source)
        errors = _coconut_case_match_to_1  #110 (line in Coconut source)
        return "Error: Failed to resolve imports. Error list:\n\n" + "\n\n".join(map(str, errors))  #110 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #110 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #110 (line in Coconut source)

def _is_final(err: MissingImports) -> bool:  #113 (line in Coconut source)
    """Whether this is something that ? doesn't go on from, since something was there, but it was wrong."""  #114 (line in Coconut source)
    return any(((isinstance)(error.nested, (TypeError_, ParseError, Cycle, HashMismatch)) for error in err.errors))  #115 (line in Coconut source)


# Statuses:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_final)  #113 (line in Coconut source)


class Status(T.NamedTuple):  #121 (line in Coconut source)
    """
    data Status
    -- how imports are done: where from, whether ~/.cache/dhall is used, how to
    --  get something from the web (to change that, give readRemote), and the
    --  imports that are being done, from the inside out
    """  #127 (line in Coconut source)
    stack: T.Tuple[Import, ...]  #128 (line in Coconut source)
    useCache: bool = True  #129 (line in Coconut source)
    readRemote: _coconut.typing.Optional[(_coconut.typing.Callable[[Remote, Headers], (_coconut.typing.Tuple[bytes, _coconut.typing.Sequence[str]])])] = None  #130 (line in Coconut source)
    cache: T.Dict[bytes, Expr] = {}  # (statusAt makes a new one)  #131 (line in Coconut source)
    originHeaders: T.Dict[str, T.Mapping[str, Headers]] = {}  #132 (line in Coconut source)


    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #132 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #132 (line in Coconut source)

def statusAt(directory: str, useCache: bool=True, readRemote: _coconut.typing.Optional[(_coconut.typing.Callable[[Remote, Headers], (_coconut.typing.Tuple[bytes, _coconut.typing.Sequence[str]])])]=None) -> Status:  #135 (line in Coconut source)
    """
    emptyStatus :: FilePath -> Status
    -- for importing from a directory. readRemote takes a URL and headers, and
    --  gives what's there, and any Access-Control-Allow-Origin headers
    """  #140 (line in Coconut source)
    parts = [part for part in directory.split(_os.sep) if part not in ("", ".")]  #141 (line in Coconut source)
    root = Import(Local("" if _os.path.isabs(directory) else ".", (*parts, ".")))  #142 (line in Coconut source)
    return Status((root,), useCache, readRemote, {}, {})  #143 (line in Coconut source)


# Loading:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(statusAt)  #135 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def load(e: Expr) -> IO[Expr]:  #149 (line in Coconut source)
    """
    load :: Expr Src Import -> IO (Expr Src Void)
    -- an expression without imports, which are from the current directory
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(loadWith)(statusAt("."), e)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(load)  #149 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def loadRelativeTo(directory: str, e: Expr, useCache: bool=True) -> IO[Expr]:  #157 (line in Coconut source)
    """
    loadRelativeTo :: FilePath -> SemanticCacheMode -> Expr Src Import -> IO (Expr Src Void)
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(loadWith)(statusAt(directory, useCache), e)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadRelativeTo)  #157 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def loadWith(status: Status, e: Expr) -> IO[Expr]:  #164 (line in Coconut source)
    """
    loadWith :: Expr Src Import -> StateT Status IO (Expr Src Void)
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _loaded(status, e))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadWith)  #164 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def assertNoImports(e: Expr) -> IO[Expr]:  #171 (line in Coconut source)
    """
    assertNoImports :: MonadIO io => Expr Src Import -> io (Expr Src Void)
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _without_imports(e))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertNoImports)  #171 (line in Coconut source)


def _without_imports(e: Expr) -> Expr:  #178 (line in Coconut source)
    if embeds(e):  #179 (line in Coconut source)
        raise MissingImports(Imported((), NotDhall("Import resolution is disabled")))  #180 (line in Coconut source)
    return e  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_imports)  #178 (line in Coconut source)


if TYPE_CHECKING:  #184 (line in Coconut source)
    @_coconut_tco  #184 (line in Coconut source)
    def _loaded(status: Status, e: Expr) -> Expr:  #184 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Embed, 'Embed', 1)  # type: _coconut_matched_fields  #186 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Import, 'Import', 3)  # type: _coconut_matched_fields  #186 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Op, 'Op', 3)  # type: _coconut_matched_fields  #187 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Note, 'Note', 2)  # type: _coconut_matched_fields  #194 (line in Coconut source)
        if _coconut.isinstance(e, Embed) and _coconut.bool():  #186 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(Embed)(e)[0]  #186 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Import)  #186 (line in Coconut source)
            import_ = _coconut_case_item_0  #186 (line in Coconut source)
            return _imported(status, import_)  #186 (line in Coconut source)
        if _coconut.isinstance(e, Op) and _coconut.bool():  #187 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(Op)(e)[0]  #187 (line in Coconut source)
            assert _coconut_case_item_1 == "?"  #187 (line in Coconut source)
            left = _coconut.fields_of(Op)(e)[1]  #187 (line in Coconut source)
            right = _coconut.fields_of(Op)(e)[2]  #187 (line in Coconut source)
            try:  #188 (line in Coconut source)
                return _loaded(status, left)  #189 (line in Coconut source)
            except MissingImports as err:  #190 (line in Coconut source)
                if _is_final(err):  #191 (line in Coconut source)
                    raise  #192 (line in Coconut source)
                return _alternative(status, right, err)  #193 (line in Coconut source)

            return None  #187 (line in Coconut source)
        if _coconut.isinstance(e, Note):  #194 (line in Coconut source)
            source = _coconut_sentinel  #194 (line in Coconut source)
            _coconut_case_e_0 = _coconut.fields_of(Note)(e)[1]  #194 (line in Coconut source)
            return Note(source, _loaded(status, _coconut_case_e_0))  #194 (line in Coconut source)
        _coconut_case_e_1 = _coconut_sentinel  #195 (line in Coconut source)
        return overSubExpressions(_coconut_partial(_loaded, status), _coconut_case_e_1)  #195 (line in Coconut source)


else:  #184 (line in Coconut source)
    @_coconut_tco  #184 (line in Coconut source)
    @_coconut_match_params('0 status, e', {"status": 'Status', "e": 'Expr', "return": 'Expr'})  #185 (line in Coconut source)
    def _loaded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #184 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #184 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #184 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #184 (line in Coconut source)
        if not _coconut_match_check_0:  #186 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("status" not in _coconut_match_kwargs):  #186 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_args[0]  #186 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #186 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Embed):  #186 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Embed, 'Embed', 1)  # type: _coconut_matched_fields  #186 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #186 (line in Coconut source)
                        _coconut_match_set_name_import_ = _coconut_match_temp_9[0]  #186 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[0]  #186 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_10, Import):  #186 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Import, 'Import', 3)  # type: _coconut_matched_fields  #186 (line in Coconut source)
                            if _coconut_match_temp_11 is not None:  #186 (line in Coconut source)
                                if not _coconut_match_kwargs:  #186 (line in Coconut source)
                                    _coconut_match_check_0 = True  #186 (line in Coconut source)
            if _coconut_match_check_0:  #186 (line in Coconut source)
                status = _coconut_match_set_name_status  #186 (line in Coconut source)
                import_ = _coconut_match_set_name_import_  #186 (line in Coconut source)

                return _coconut_tail_call_of(_imported)(status, import_)  #186 (line in Coconut source)

        if not _coconut_match_check_0:  #187 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("status" not in _coconut_match_kwargs):  #187 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_args[0]  #187 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #187 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Op):  #187 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Op, 'Op', 3)  # type: _coconut_matched_fields  #187 (line in Coconut source)
                    if (_coconut_match_temp_13 is not None) and (_coconut_match_temp_13[0] == "?"):  #187 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_13[1]  #187 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_13[2]  #187 (line in Coconut source)
                        if not _coconut_match_kwargs:  #187 (line in Coconut source)
                            _coconut_match_check_0 = True  #187 (line in Coconut source)
            if _coconut_match_check_0:  #187 (line in Coconut source)
                status = _coconut_match_set_name_status  #187 (line in Coconut source)
                left = _coconut_match_set_name_left  #187 (line in Coconut source)
                right = _coconut_match_set_name_right  #187 (line in Coconut source)

                try:  #188 (line in Coconut source)
                    return _loaded(status, left)  #189 (line in Coconut source)
                except MissingImports as err:  #190 (line in Coconut source)
                    if _is_final(err):  #191 (line in Coconut source)
                        raise  #192 (line in Coconut source)
                    return _coconut_tail_call_of(_alternative)(status, right, err)  #193 (line in Coconut source)

        if not _coconut_match_check_0:  #194 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("status" not in _coconut_match_kwargs):  #194 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_args[0]  #194 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #194 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Note):  #194 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Note, 'Note', 2)  # type: _coconut_matched_fields  #194 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #194 (line in Coconut source)
                        _coconut_match_set_name_source = _coconut_match_temp_15[0]  #194 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_15[1]  #194 (line in Coconut source)
                        if not _coconut_match_kwargs:  #194 (line in Coconut source)
                            _coconut_match_check_0 = True  #194 (line in Coconut source)
            if _coconut_match_check_0:  #194 (line in Coconut source)
                status = _coconut_match_set_name_status  #194 (line in Coconut source)
                source = _coconut_match_set_name_source  #194 (line in Coconut source)
                e = _coconut_match_set_name_e  #194 (line in Coconut source)

                return _coconut_tail_call_of(Note)(source, _loaded(status, e))  #194 (line in Coconut source)

        if not _coconut_match_check_0:  #195 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("status" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("e" in _coconut_match_kwargs)):  #195 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("status")  #195 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #195 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_temp_16  #195 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_17  #195 (line in Coconut source)
                if not _coconut_match_kwargs:  #195 (line in Coconut source)
                    _coconut_match_check_0 = True  #195 (line in Coconut source)
            if _coconut_match_check_0:  #195 (line in Coconut source)
                status = _coconut_match_set_name_status  #195 (line in Coconut source)
                e = _coconut_match_set_name_e  #195 (line in Coconut source)

                return _coconut_tail_call_of(overSubExpressions)(_coconut_partial(_loaded, status), e)  #195 (line in Coconut source)



        if _coconut_match_check_0 is False:  #184 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _loaded:', _coconut_match_args, _coconut_match_kwargs)  #184 (line in Coconut source)




def _alternative(status: Status, e: Expr, first: MissingImports) -> Expr:  #198 (line in Coconut source)
    """What's after a ?, if what was before it couldn't be imported."""  #199 (line in Coconut source)
    try:  #200 (line in Coconut source)
        return _loaded(status, e)  #201 (line in Coconut source)
    except MissingImports as err:  #202 (line in Coconut source)
        raise (err if _is_final(err) else MissingImports(*first.errors, *err.errors)) from None  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alternative)  #198 (line in Coconut source)


def _failed_import(status: Status, failure: T.Any) -> MissingImports:  #206 (line in Coconut source)
    return MissingImports(Imported(status.stack[-2::-1], failure))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failed_import)  #206 (line in Coconut source)


def _is_local(import_: Import) -> bool:  #210 (line in Coconut source)
    return (isinstance)(import_.type, (Local, Env))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_local)  #210 (line in Coconut source)


def _imported(status: Status, import_: Import) -> Expr:  #213 (line in Coconut source)
    parent = status.stack[0]  #214 (line in Coconut source)
    child = chain(parent, _with_headers(status, import_))  #215 (line in Coconut source)
    if import_.mode != "Location" and _is_local(child) and not _is_local(parent):  #216 (line in Coconut source)
        raise _failed_import(status, ReferentiallyOpaque(import_))  #217 (line in Coconut source)
    if child in status.stack:  #218 (line in Coconut source)
        raise _failed_import(status, Cycle(import_))  #219 (line in Coconut source)
    key = encodeExpression(Embed(child))  #220 (line in Coconut source)
    if key not in status.cache:  #221 (line in Coconut source)
        inner = status._replace(stack=(child, *status.stack))  #222 (line in Coconut source)
        status.cache[key] = _from_cache(inner, child) if child.hash is not None and child.mode != "Location" else _fetched(inner, child)  # NOQA (a cache)  #223 (line in Coconut source)
    return status.cache[key]  #224 (line in Coconut source)


# The cache of what has a hash:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_imported)  #213 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def _cache_file(hash_: bytes) -> str:  #230 (line in Coconut source)
    return _coconut_tail_call_of(_os.path.join)(_os.environ.get("XDG_CACHE_HOME") or _os.path.expanduser("~/.cache"), "dhall", f"1220{hash_.hex()}")  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cache_file)  #230 (line in Coconut source)


def _from_cache(status: Status, child: Import) -> Expr:  #234 (line in Coconut source)
    """What an import with a hash is, from the cache if it's there."""  #235 (line in Coconut source)
    expected = T.cast(bytes, child.hash)  #236 (line in Coconut source)
    cached = _read_cache(status, expected)  #237 (line in Coconut source)
    if cached is not None:  #238 (line in Coconut source)
        return cached  #239 (line in Coconut source)
    e = alphaNormalize(_fetched(status, child))  #240 (line in Coconut source)
    actual = hashExpression(e)  #241 (line in Coconut source)
    if actual != expected:  #242 (line in Coconut source)
        raise _failed_import(status, HashMismatch(expected, actual))  #243 (line in Coconut source)
    if status.useCache:  #244 (line in Coconut source)
        _write_cache(_cache_file(expected), encodeExpression(e))  #245 (line in Coconut source)
    return e  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_cache)  #234 (line in Coconut source)


def _read_cache(status: Status, hash_: bytes) -> _coconut.typing.Optional[Expr]:  #249 (line in Coconut source)
    path = _cache_file(hash_)  #250 (line in Coconut source)
    if not status.useCache or not _os.path.isfile(path):  #251 (line in Coconut source)
        return None  #252 (line in Coconut source)
    with open(path, "rb") as file:  #253 (line in Coconut source)
        encoded = file.read()  #254 (line in Coconut source)
    if _sha256(encoded).digest() != hash_:  #255 (line in Coconut source)
        return None  #256 (line in Coconut source)
    _coconut_case_match_to_2 = decodeExpression(encoded)  #257 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #258 (line in Coconut source)
    if TYPE_CHECKING:  #258 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #258 (line in Coconut source)
        _coconut_match_set_name_e = _coconut_sentinel  #258 (line in Coconut source)
        e = _coconut_sentinel  #258 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Right):  #258 (line in Coconut source)
        _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #258 (line in Coconut source)
        if _coconut_match_temp_18 is not None:  #258 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_match_temp_18[0]  #258 (line in Coconut source)
            _coconut_case_match_check_2 = True  #258 (line in Coconut source)
    if _coconut_case_match_check_2:  #258 (line in Coconut source)
        e = _coconut_match_set_name_e  #258 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #258 (line in Coconut source)
        return e  #259 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #260 (line in Coconut source)
        if TYPE_CHECKING:  #260 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #260 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #260 (line in Coconut source)
            err = _coconut_sentinel  #260 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Left):  #260 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #260 (line in Coconut source)
            if _coconut_match_temp_19 is not None:  #260 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_19[0]  #260 (line in Coconut source)
                _coconut_case_match_check_2 = True  #260 (line in Coconut source)
        if _coconut_case_match_check_2:  #260 (line in Coconut source)
            err = _coconut_match_set_name_err  #260 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #260 (line in Coconut source)
            raise _failed_import(status, NotDhall(err))  #261 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #257 (line in Coconut source)
        if TYPE_CHECKING:  #257 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #257 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #257 (line in Coconut source)
                _coconut.match_already_handled()  #257 (line in Coconut source)
            else:  #257 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #257 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #257 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_cache)  #249 (line in Coconut source)


def cacheExpression(e: Expr) -> bytes:  #264 (line in Coconut source)
    """
    writeExpressionToSemanticCache :: Expr Void Void -> IO ()
    -- puts an expression that's in alpha-normal form in ~/.cache/dhall, and
    --  gives its hash
    """  #269 (line in Coconut source)
    encoded = encodeExpression(e)  #270 (line in Coconut source)
    hash_ = _sha256(encoded).digest()  #271 (line in Coconut source)
    _write_cache(_cache_file(hash_), encoded)  #272 (line in Coconut source)
    return hash_  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cacheExpression)  #264 (line in Coconut source)


def _write_cache(path: str, encoded: bytes) -> None:  #276 (line in Coconut source)
    """Writes to the cache, if that's possible."""  #277 (line in Coconut source)
    temporary = f"{path}.{_os.getpid()}"  #278 (line in Coconut source)
    try:  #279 (line in Coconut source)
        _os.makedirs(_os.path.dirname(path), exist_ok=True)  #280 (line in Coconut source)
        with open(temporary, "wb") as file:  #281 (line in Coconut source)
            file.write(encoded)  #282 (line in Coconut source)
        _os.replace(temporary, path)  #283 (line in Coconut source)
    except OSError:  #284 (line in Coconut source)
        return None  #285 (line in Coconut source)


# What an import is:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_cache)  #276 (line in Coconut source)


_LOCATION = Union({"Environment": Text, "Local": Text, "Missing": None, "Remote": Text})  #291 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def _fetched(status: Status, child: Import) -> Expr:  #294 (line in Coconut source)
    _coconut_case_match_to_3 = child.mode  #295 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #296 (line in Coconut source)
    if TYPE_CHECKING:  #296 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #296 (line in Coconut source)
    if _coconut_case_match_to_3 == "Text":  #296 (line in Coconut source)
        _coconut_case_match_check_3 = True  #296 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #296 (line in Coconut source)
        return _coconut_tail_call_of(TextLit)((), _text_of(status, child.type))  #297 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #298 (line in Coconut source)
        if TYPE_CHECKING:  #298 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #298 (line in Coconut source)
        if _coconut_case_match_to_3 == "Bytes":  #298 (line in Coconut source)
            _coconut_case_match_check_3 = True  #298 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #298 (line in Coconut source)
            return _coconut_tail_call_of(BytesLit)(_bytes_of(status, child.type))  #299 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #300 (line in Coconut source)
        if TYPE_CHECKING:  #300 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #300 (line in Coconut source)
        if _coconut_case_match_to_3 == "Location":  #300 (line in Coconut source)
            _coconut_case_match_check_3 = True  #300 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #300 (line in Coconut source)
            return _coconut_tail_call_of(_location)(child.type)  #301 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #302 (line in Coconut source)
        return _coconut_tail_call_of(_evaluated)(status, child.type)  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fetched)  #294 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def _evaluated(status: Status, tp: ImportType) -> Expr:  #306 (line in Coconut source)
    """The normal form of the code that's somewhere, once it has a type."""  #307 (line in Coconut source)
    _coconut_case_match_to_4 = exprFromText(_name_of(tp), _text_of(status, tp))  #308 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #309 (line in Coconut source)
    if TYPE_CHECKING:  #309 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #309 (line in Coconut source)
        _coconut_match_set_name_err = _coconut_sentinel  #309 (line in Coconut source)
        err = _coconut_sentinel  #309 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Left):  #309 (line in Coconut source)
        _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_4, Left, 'Left', 1)  # type: _coconut_matched_fields  #309 (line in Coconut source)
        if _coconut_match_temp_20 is not None:  #309 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_20[0]  #309 (line in Coconut source)
            _coconut_case_match_check_4 = True  #309 (line in Coconut source)
    if _coconut_case_match_check_4:  #309 (line in Coconut source)
        err = _coconut_match_set_name_err  #309 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #309 (line in Coconut source)
        raise _failed_import(status, err)  #310 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #311 (line in Coconut source)
        if TYPE_CHECKING:  #311 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #311 (line in Coconut source)
            _coconut_match_set_name_parsed = _coconut_sentinel  #311 (line in Coconut source)
            parsed = _coconut_sentinel  #311 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Right):  #311 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_4, Right, 'Right', 1)  # type: _coconut_matched_fields  #311 (line in Coconut source)
            if _coconut_match_temp_21 is not None:  #311 (line in Coconut source)
                _coconut_match_set_name_parsed = _coconut_match_temp_21[0]  #311 (line in Coconut source)
                _coconut_case_match_check_4 = True  #311 (line in Coconut source)
        if _coconut_case_match_check_4:  #311 (line in Coconut source)
            parsed = _coconut_match_set_name_parsed  #311 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #311 (line in Coconut source)
            e = _loaded(status, parsed)  #312 (line in Coconut source)
            if (isinstance)(shallowDenote(parsed), Embed):  #313 (line in Coconut source)
                return _coconut_tail_call_of(denote)(e)  #314 (line in Coconut source)
            _coconut_case_match_to_5 = typeOf(e)  #315 (line in Coconut source)
            _coconut_case_match_check_5 = False  # type: _coconut.bool  #316 (line in Coconut source)
            if TYPE_CHECKING:  #316 (line in Coconut source)
                _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #316 (line in Coconut source)
                _coconut_match_set_name_type_error = _coconut_sentinel  #316 (line in Coconut source)
                type_error = _coconut_sentinel  #316 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, Left):  #316 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_5, Left, 'Left', 1)  # type: _coconut_matched_fields  #316 (line in Coconut source)
                if _coconut_match_temp_22 is not None:  #316 (line in Coconut source)
                    _coconut_match_set_name_type_error = _coconut_match_temp_22[0]  #316 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #316 (line in Coconut source)
            if _coconut_case_match_check_5:  #316 (line in Coconut source)
                type_error = _coconut_match_set_name_type_error  #316 (line in Coconut source)
            if _coconut_case_match_check_5 is True:  #316 (line in Coconut source)
                raise _failed_import(status, type_error)  #317 (line in Coconut source)
            if _coconut_case_match_check_5 is False:  #318 (line in Coconut source)
                if TYPE_CHECKING:  #318 (line in Coconut source)
                    _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #318 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_5, Right):  #318 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_5, Right, 'Right', 1)  # type: _coconut_matched_fields  #318 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #318 (line in Coconut source)
                        _coconut_case_match_check_5 = True  #318 (line in Coconut source)
                if _coconut_case_match_check_5 is True:  #318 (line in Coconut source)
                    return _coconut_tail_call_of(normalize)(e)  #319 (line in Coconut source)


            if _coconut_case_match_check_5 is False:  #315 (line in Coconut source)
                if TYPE_CHECKING:  #315 (line in Coconut source)
                    _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #315 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #315 (line in Coconut source)
                        _coconut.match_already_handled()  #315 (line in Coconut source)
                    else:  #315 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_5)  #315 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_5)  #315 (line in Coconut source)

        else:  #308 (line in Coconut source)
            if TYPE_CHECKING:  #308 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #308 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #308 (line in Coconut source)
                    _coconut.match_already_handled()  #308 (line in Coconut source)
                else:  #308 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_4)  #308 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_4)  #308 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_evaluated)  #306 (line in Coconut source)


if TYPE_CHECKING:  #322 (line in Coconut source)
    @_coconut_tco  #322 (line in Coconut source)
    def _name_of(tp: ImportType) -> str:  #322 (line in Coconut source)
        """What an import is called in a message."""  #322 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, Env, 'Env', 1)  # type: _coconut_matched_fields  #325 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Local, 'Local', 2)  # type: _coconut_matched_fields  #326 (line in Coconut source)
        if _coconut.isinstance(tp, Env):  #325 (line in Coconut source)
            name = _coconut.fields_of(Env)(tp)[0]  #325 (line in Coconut source)
            return name  #325 (line in Coconut source)
        if _coconut.isinstance(tp, Local):  #326 (line in Coconut source)
            _coconut_case_tp_0 = tp  #326 (line in Coconut source)
            return _os.path.abspath(_path_of(_coconut_case_tp_0))  #326 (line in Coconut source)
        return prettyImport(Import(_without_headers(tp)))  #327 (line in Coconut source)


else:  #322 (line in Coconut source)
    @_coconut_tco  #322 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'ImportType', "return": 'str'})  #323 (line in Coconut source)
    def _name_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #322 (line in Coconut source)
        """What an import is called in a message."""  #322 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #322 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #322 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #322 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #322 (line in Coconut source)
        if not _coconut_match_check_1:  #325 (line in Coconut source)
            if _coconut_match_args_len == 1:  #325 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #325 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Env):  #325 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Env, 'Env', 1)  # type: _coconut_matched_fields  #325 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #325 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_25[0]  #325 (line in Coconut source)
                        if not _coconut_match_kwargs:  #325 (line in Coconut source)
                            _coconut_match_check_1 = True  #325 (line in Coconut source)
            if _coconut_match_check_1:  #325 (line in Coconut source)
                name = _coconut_match_set_name_name  #325 (line in Coconut source)

                return name  #325 (line in Coconut source)

        if not _coconut_match_check_1:  #326 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #326 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #326 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #326 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, Local):  #326 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_26  #326 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Local, 'Local', 2)  # type: _coconut_matched_fields  #326 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #326 (line in Coconut source)
                        if not _coconut_match_kwargs:  #326 (line in Coconut source)
                            _coconut_match_check_1 = True  #326 (line in Coconut source)
            if _coconut_match_check_1:  #326 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #326 (line in Coconut source)

                return _coconut_tail_call_of(_os.path.abspath)(_path_of(tp))  #326 (line in Coconut source)

        if not _coconut_match_check_1:  #327 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #327 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #327 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #327 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_28  #327 (line in Coconut source)
                if not _coconut_match_kwargs:  #327 (line in Coconut source)
                    _coconut_match_check_1 = True  #327 (line in Coconut source)
            if _coconut_match_check_1:  #327 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #327 (line in Coconut source)

                return _coconut_tail_call_of(prettyImport)(Import(_without_headers(tp)))  #327 (line in Coconut source)



        if _coconut_match_check_1 is False:  #322 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _name_of:', _coconut_match_args, _coconut_match_kwargs)  #322 (line in Coconut source)




if TYPE_CHECKING:  #330 (line in Coconut source)
    @_coconut_tco  #330 (line in Coconut source)
    def _without_headers(tp: ImportType) -> ImportType:  #330 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, Remote, 'Remote', 5)  # type: _coconut_matched_fields  #332 (line in Coconut source)
        if _coconut.isinstance(tp, Remote):  #332 (line in Coconut source)
            url = tp  #332 (line in Coconut source)
            return url._replace(headers=None)  #332 (line in Coconut source)
        return tp  #333 (line in Coconut source)


else:  #330 (line in Coconut source)
    @_coconut_tco  #330 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'ImportType', "return": 'ImportType'})  #331 (line in Coconut source)
    def _without_headers(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #330 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #330 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #330 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #330 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #330 (line in Coconut source)
        if not _coconut_match_check_2:  #332 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #332 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("url" in _coconut_match_kwargs)):  #332 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("url")  #332 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Remote):  #332 (line in Coconut source)
                    _coconut_match_set_name_url = _coconut_match_temp_29  #332 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, Remote, 'Remote', 5)  # type: _coconut_matched_fields  #332 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #332 (line in Coconut source)
                        if not _coconut_match_kwargs:  #332 (line in Coconut source)
                            _coconut_match_check_2 = True  #332 (line in Coconut source)
            if _coconut_match_check_2:  #332 (line in Coconut source)
                url = _coconut_match_set_name_url  #332 (line in Coconut source)

                return _coconut_tail_call_of(url._replace)(headers=None)  #332 (line in Coconut source)

        if not _coconut_match_check_2:  #333 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #333 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #333 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #333 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_31  #333 (line in Coconut source)
                if not _coconut_match_kwargs:  #333 (line in Coconut source)
                    _coconut_match_check_2 = True  #333 (line in Coconut source)
            if _coconut_match_check_2:  #333 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #333 (line in Coconut source)

                return tp  #333 (line in Coconut source)



        if _coconut_match_check_2 is False:  #330 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _without_headers:', _coconut_match_args, _coconut_match_kwargs)  #330 (line in Coconut source)




if TYPE_CHECKING:  #336 (line in Coconut source)
    @_coconut_tco  #336 (line in Coconut source)
    def _location(tp: ImportType) -> Expr:  #336 (line in Coconut source)

        _coconut_case_fields_7 = _coconut_match_fields(None, Missing, 'Missing', 0)  # type: _coconut_matched_fields  #338 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Env, 'Env', 1)  # type: _coconut_matched_fields  #339 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Missing, _coconut.typing.cast(Missing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #338 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_0):  #338 (line in Coconut source)
            return Field(_LOCATION, "Missing")  #338 (line in Coconut source)
        if _coconut.isinstance(tp, Env):  #339 (line in Coconut source)
            name = _coconut.fields_of(Env)(tp)[0]  #339 (line in Coconut source)
            return App(Field(_LOCATION, "Environment"), TextLit((), name))  #339 (line in Coconut source)
        return App(  #340 (line in Coconut source)
            Field(_LOCATION, "Local" if (isinstance)(tp, Local) else "Remote"), TextLit((), prettyImport(Import(tp))))  #341 (line in Coconut source)


else:  #336 (line in Coconut source)
    @_coconut_tco  #336 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'ImportType', "return": 'Expr'})  #337 (line in Coconut source)
    def _location(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #336 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #336 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #336 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #336 (line in Coconut source)
        if not _coconut_match_check_3:  #338 (line in Coconut source)
            if _coconut_match_args_len == 1:  #338 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #338 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Missing):  #338 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, Missing, 'Missing', 0)  # type: _coconut_matched_fields  #338 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #338 (line in Coconut source)
                        if not _coconut_match_kwargs:  #338 (line in Coconut source)
                            _coconut_match_check_3 = True  #338 (line in Coconut source)
            if _coconut_match_check_3:  #338 (line in Coconut source)

                return _coconut_tail_call_of(Field)(_LOCATION, "Missing")  #338 (line in Coconut source)

        if not _coconut_match_check_3:  #339 (line in Coconut source)
            if _coconut_match_args_len == 1:  #339 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #339 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, Env):  #339 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, Env, 'Env', 1)  # type: _coconut_matched_fields  #339 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #339 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_35[0]  #339 (line in Coconut source)
                        if not _coconut_match_kwargs:  #339 (line in Coconut source)
                            _coconut_match_check_3 = True  #339 (line in Coconut source)
            if _coconut_match_check_3:  #339 (line in Coconut source)
                name = _coconut_match_set_name_name  #339 (line in Coconut source)

                return _coconut_tail_call_of(App)(Field(_LOCATION, "Environment"), TextLit((), name))  #339 (line in Coconut source)

        if not _coconut_match_check_3:  #340 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #340 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #340 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_36  #340 (line in Coconut source)
                if not _coconut_match_kwargs:  #340 (line in Coconut source)
                    _coconut_match_check_3 = True  #340 (line in Coconut source)
            if _coconut_match_check_3:  #340 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #340 (line in Coconut source)

                return _coconut_tail_call_of(App)(  #340 (line in Coconut source)
                    Field(_LOCATION, "Local" if (isinstance)(tp, Local) else "Remote"), TextLit((), prettyImport(Import(tp))))  #341 (line in Coconut source)



        if _coconut_match_check_3 is False:  #336 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _location:', _coconut_match_args, _coconut_match_kwargs)  #336 (line in Coconut source)




@_coconut_tco  #345 (line in Coconut source)
def _path_of(tp: Local) -> str:  #345 (line in Coconut source)
    """The path of a file."""  #346 (line in Coconut source)
    return _coconut_tail_call_of(_os.path.join)(_os.path.expanduser("~") if tp.prefix == "~" else tp.prefix or _os.sep, *tp.path)  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path_of)  #345 (line in Coconut source)


def _text_of(status: Status, tp: ImportType) -> str:  #350 (line in Coconut source)
    try:  #351 (line in Coconut source)
        return _bytes_of(status, tp).decode("utf-8")  #352 (line in Coconut source)
    except UnicodeDecodeError as err:  #353 (line in Coconut source)
        raise _failed_import(status, NotDhall(str(err))) from None  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text_of)  #350 (line in Coconut source)


if TYPE_CHECKING:  #357 (line in Coconut source)
    @_coconut_tco  #357 (line in Coconut source)
    def _bytes_of(status: Status, tp: ImportType) -> bytes:  #357 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #357 (line in Coconut source)
            if _coconut.isinstance(tp, _coconut.unhandled_data_type(Local, 2)[0] or Local) or _coconut.isinstance(tp, _coconut.unhandled_data_type(Env, 1)[0] or Env) or _coconut.isinstance(tp, _coconut.unhandled_data_type(Remote, 5)[0] or Remote) or _coconut.isinstance(tp, _coconut.unhandled_data_type(Missing, 0)[0] or Missing):  #357 (line in Coconut source)
                pass  #357 (line in Coconut source)
            else:  #357 (line in Coconut source)
                _coconut.match_must_be_total(tp)  #357 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Local, 'Local', 2)  # type: _coconut_matched_fields  #359 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Env, 'Env', 1)  # type: _coconut_matched_fields  #365 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Remote, 'Remote', 5)  # type: _coconut_matched_fields  #369 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Missing, 'Missing', 0)  # type: _coconut_matched_fields  #370 (line in Coconut source)
        if _coconut.isinstance(tp, Local):  #359 (line in Coconut source)
            _coconut_case_tp_1 = tp  #359 (line in Coconut source)
            path = _path_of(_coconut_case_tp_1)  #360 (line in Coconut source)
            if not _os.path.isfile(path):  #361 (line in Coconut source)
                raise _failed_import(status, MissingFile(path))  #362 (line in Coconut source)
            with open(path, "rb") as file:  #363 (line in Coconut source)
                return file.read()  #364 (line in Coconut source)

            return None  #359 (line in Coconut source)
        if _coconut.isinstance(tp, Env):  #365 (line in Coconut source)
            name = _coconut.fields_of(Env)(tp)[0]  #365 (line in Coconut source)
            if name not in _os.environ:  #366 (line in Coconut source)
                raise _failed_import(status, MissingEnvironmentVariable(name))  #367 (line in Coconut source)
            return _os.environb[name.encode("utf-8")] if _os.supports_bytes_environ else _os.environ[name].encode("utf-8")  #368 (line in Coconut source)
        if _coconut.isinstance(tp, Remote):  #369 (line in Coconut source)
            url = tp  #369 (line in Coconut source)
            return _remote(status, url)  #369 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Missing, _coconut.typing.cast(Missing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #370 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_1):  #370 (line in Coconut source)
            raise MissingImports()  #371 (line in Coconut source)


# The web:


        raise _coconut.NotImplementedError  #357 (line in Coconut source)
else:  #357 (line in Coconut source)
    @_coconut_tco  #357 (line in Coconut source)
    @_coconut_match_params('0 status, tp', {"status": 'Status', "tp": 'ImportType', "return": 'bytes'})  #358 (line in Coconut source)
    def _bytes_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #357 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #357 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #357 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #357 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #357 (line in Coconut source)
        if not _coconut_match_check_4:  #359 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #359 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("status" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tp" in _coconut_match_kwargs)):  #359 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("status")  #359 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp")  #359 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, Local):  #359 (line in Coconut source)
                    _coconut_match_set_name_status = _coconut_match_temp_37  #359 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_38  #359 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, Local, 'Local', 2)  # type: _coconut_matched_fields  #359 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #359 (line in Coconut source)
                        if not _coconut_match_kwargs:  #359 (line in Coconut source)
                            _coconut_match_check_4 = True  #359 (line in Coconut source)
            if _coconut_match_check_4:  #359 (line in Coconut source)
                status = _coconut_match_set_name_status  #359 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #359 (line in Coconut source)

                path = _path_of(tp)  #360 (line in Coconut source)
                if not _os.path.isfile(path):  #361 (line in Coconut source)
                    raise _failed_import(status, MissingFile(path))  #362 (line in Coconut source)
                with open(path, "rb") as file:  #363 (line in Coconut source)
                    return file.read()  #364 (line in Coconut source)

        if not _coconut_match_check_4:  #365 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #365 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("status" not in _coconut_match_kwargs):  #365 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_args[0]  #365 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1]  #365 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, Env):  #365 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, Env, 'Env', 1)  # type: _coconut_matched_fields  #365 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #365 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_41[0]  #365 (line in Coconut source)
                        if not _coconut_match_kwargs:  #365 (line in Coconut source)
                            _coconut_match_check_4 = True  #365 (line in Coconut source)
            if _coconut_match_check_4:  #365 (line in Coconut source)
                status = _coconut_match_set_name_status  #365 (line in Coconut source)
                name = _coconut_match_set_name_name  #365 (line in Coconut source)

                if name not in _os.environ:  #366 (line in Coconut source)
                    raise _failed_import(status, MissingEnvironmentVariable(name))  #367 (line in Coconut source)
                if _os.supports_bytes_environ:  #368 (line in Coconut source)
                    return _os.environb[name.encode("utf-8")]  #368 (line in Coconut source)
                return _coconut_tail_call_of(_os.environ[name].encode)("utf-8")  #368 (line in Coconut source)

        if not _coconut_match_check_4:  #369 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #369 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("status" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("url" in _coconut_match_kwargs)):  #369 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("status")  #369 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("url")  #369 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Remote):  #369 (line in Coconut source)
                    _coconut_match_set_name_status = _coconut_match_temp_42  #369 (line in Coconut source)
                    _coconut_match_set_name_url = _coconut_match_temp_43  #369 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, Remote, 'Remote', 5)  # type: _coconut_matched_fields  #369 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #369 (line in Coconut source)
                        if not _coconut_match_kwargs:  #369 (line in Coconut source)
                            _coconut_match_check_4 = True  #369 (line in Coconut source)
            if _coconut_match_check_4:  #369 (line in Coconut source)
                status = _coconut_match_set_name_status  #369 (line in Coconut source)
                url = _coconut_match_set_name_url  #369 (line in Coconut source)

                return _coconut_tail_call_of(_remote)(status, url)  #369 (line in Coconut source)

        if not _coconut_match_check_4:  #370 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #370 (line in Coconut source)
            if _coconut_match_args_len == 2:  #370 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1]  #370 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, Missing):  #370 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, Missing, 'Missing', 0)  # type: _coconut_matched_fields  #370 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #370 (line in Coconut source)
                        if not _coconut_match_kwargs:  #370 (line in Coconut source)
                            _coconut_match_check_4 = True  #370 (line in Coconut source)
            if _coconut_match_check_4:  #370 (line in Coconut source)

                raise MissingImports()  #371 (line in Coconut source)






        if _coconut_match_check_4 is False:  #357 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bytes_of:', _coconut_match_args, _coconut_match_kwargs)  #357 (line in Coconut source)




def _remote(status: Status, url: Remote) -> bytes:  #377 (line in Coconut source)
    headers = dict((_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: _header_list(url.headers), lambda: _origin_headers(status).get(_host(url), ()))))))  #378 (line in Coconut source)
    fetch = status.readRemote if status.readRemote is not None else _coconut_partial(_read_http, status)  #379 (line in Coconut source)
    body, allowed = fetch(url, [*headers.items(),])  #380 (line in Coconut source)
    parent = status.stack[1].type  #381 (line in Coconut source)
    if (isinstance)(parent, Remote) and not _may_import(allowed, _origin(parent), _origin(url)):  #382 (line in Coconut source)
        raise _failed_import(status, NotCORSCompliant(allowed, _origin(parent)))  #383 (line in Coconut source)
    return body  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_remote)  #377 (line in Coconut source)


def _may_import(allowed: _coconut.typing.Sequence[str], parent: str, child: str) -> bool:  #387 (line in Coconut source)
    return parent == child or [*allowed,] in (["*",], [parent,])  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_may_import)  #387 (line in Coconut source)


def _origin(url: Remote) -> str:  #390 (line in Coconut source)
    return f"{url.scheme}://{url.authority}"  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_origin)  #390 (line in Coconut source)


def _host(url: Remote) -> str:  #393 (line in Coconut source)
    """The host and port that headers are for."""  #394 (line in Coconut source)
    host = url.authority.rpartition("@")[2]  #395 (line in Coconut source)
    return host if host.rpartition("]")[2].count(":") else f"{host}:{(443 if url.scheme == 'https' else 80)}"  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_host)  #393 (line in Coconut source)


def _read_http(status: Status, url: Remote, headers: Headers) -> (_coconut.typing.Tuple[bytes, _coconut.typing.Sequence[str]]):  #399 (line in Coconut source)
    from prelude.Network.HTTP.Client import HttpException  #400 (line in Coconut source)
    from prelude.Network.HTTP.Client import parseRequest  #400 (line in Coconut source)
    from prelude.Network.HTTP.Simple import addRequestHeader  #401 (line in Coconut source)
    from prelude.Network.HTTP.Simple import httpBS  #401 (line in Coconut source)

    where = prettyImport(Import(_without_headers(url)))  #403 (line in Coconut source)
    try:  #404 (line in Coconut source)
        req = reduce(lambda req, header: addRequestHeader(*header, req), headers, unIO(parseRequest(where)))  #405 (line in Coconut source)
        res = unIO(httpBS(req))  #406 (line in Coconut source)
    except (HttpException, OSError) as err:  #407 (line in Coconut source)
        raise _failed_import(status, HTTPFailure(where, str(err))) from None  #408 (line in Coconut source)
    if res.responseStatus.statusCode >= 300:  #409 (line in Coconut source)
        raise _failed_import(status, HTTPFailure(where, f"HTTP status {res.responseStatus.statusCode}"))  #410 (line in Coconut source)
    return (res.responseBody, [x.decode() for name, x in res.responseHeaders if name == "Access-Control-Allow-Origin"])  #411 (line in Coconut source)


# Headers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_http)  #399 (line in Coconut source)


@_coconut_tco  #417 (line in Coconut source)
def _entries_type(key: str, value: str) -> Expr:  #417 (line in Coconut source)
    return _coconut_tail_call_of(App)(List, Record({key: Text, value: Text}))  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entries_type)  #417 (line in Coconut source)


_HEADERS_TYPE = _entries_type("mapKey", "mapValue")  #420 (line in Coconut source)
_LEGACY_HEADERS_TYPE = _entries_type("header", "value")  #421 (line in Coconut source)
_ORIGIN_HEADERS_TYPE = App(List, Record({"mapKey": Text, "mapValue": _HEADERS_TYPE}))  #422 (line in Coconut source)


@_coconut_tco  #425 (line in Coconut source)
def _with_headers(status: Status, import_: Import) -> Import:  #425 (line in Coconut source)
    """An import whose headers are known."""  #426 (line in Coconut source)
    url = import_.type  #427 (line in Coconut source)
    if not (isinstance)(url, Remote) or url.headers is None:  #428 (line in Coconut source)
        return import_  #429 (line in Coconut source)
    headers = _loaded(status, url.headers)  #430 (line in Coconut source)
    _coconut_case_match_to_6 = typeOf(Annot(headers, _HEADERS_TYPE))  #431 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #432 (line in Coconut source)
    if TYPE_CHECKING:  #432 (line in Coconut source)
        _coconut_match_set_name_err = _coconut_sentinel  #432 (line in Coconut source)
        err = _coconut_sentinel  #432 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, Left):  #432 (line in Coconut source)
        _coconut_match_temp_47 = _coconut_match_fields(_coconut_case_match_to_6, Left, 'Left', 1)  # type: _coconut_matched_fields  #432 (line in Coconut source)
        if _coconut_match_temp_47 is not None:  #432 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_47[0]  #432 (line in Coconut source)
            _coconut_case_match_check_6 = True  #432 (line in Coconut source)
    if _coconut_case_match_check_6:  #432 (line in Coconut source)
        err = _coconut_match_set_name_err  #432 (line in Coconut source)
    if _coconut_case_match_check_6 and not ((isinstance)(typeOf(Annot(headers, _LEGACY_HEADERS_TYPE)), Left)):  #432 (line in Coconut source)
        _coconut_case_match_check_6 = False  #432 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #432 (line in Coconut source)
        if TYPE_CHECKING:  #432 (line in Coconut source)
            assert (isinstance)(typeOf(Annot(headers, _LEGACY_HEADERS_TYPE)), Left)  #432 (line in Coconut source)
        raise _failed_import(status, err)  #433 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #434 (line in Coconut source)
        return _coconut_tail_call_of(import_._replace)(type=url._replace(headers=normalize(headers)))  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_headers)  #425 (line in Coconut source)


def _entries(e: T.Any) -> _coconut.typing.Sequence[((_coconut.typing.Tuple[str, Expr]))]:  #438 (line in Coconut source)
    """The entries of a list of records, in its normal form."""  #439 (line in Coconut source)
    fields = [[*x.fields.values(),] for x in T.cast(T.Any, e).items] if (isinstance)(e, ListLit) else []  #440 (line in Coconut source)
    return [(key.end, value) for key, value in fields if (isinstance)(key, TextLit)]  #441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entries)  #438 (line in Coconut source)


def _header_list(e: _coconut.typing.Optional[Expr]) -> Headers:  #444 (line in Coconut source)
    return [(name, value.end) for name, value in _entries(e) if (isinstance)(value, TextLit)]  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_header_list)  #444 (line in Coconut source)


def _origin_headers(status: Status) -> T.Mapping[str, Headers]:  #449 (line in Coconut source)
    """The headers for each host, from DHALL_HEADERS or from ~/.config/dhall/headers.dhall."""  #450 (line in Coconut source)
    if "headers" not in status.originHeaders:  #451 (line in Coconut source)
        outside = status._replace(stack=status.stack[1:])  #452 (line in Coconut source)
        config = _os.environ.get("XDG_CONFIG_HOME") or _os.path.expanduser("~/.config")  #453 (line in Coconut source)
        file = canonicalized(Local("", (*config.strip("/").split("/"), "dhall", "headers.dhall")))  #454 (line in Coconut source)
        e = _loaded(outside, reduce(_coconut_partial(Op, "?"), [  #455 (line in Coconut source)
            Embed(Import(Env("DHALL_HEADERS"))), Embed(Import(file)), ListLit(_ORIGIN_HEADERS_TYPE, ())]))  #456 (line in Coconut source)
        _coconut_case_match_to_7 = typeOf(Annot(e, _ORIGIN_HEADERS_TYPE))  #458 (line in Coconut source)
        _coconut_case_match_check_7 = False  # type: _coconut.bool  #459 (line in Coconut source)
        if TYPE_CHECKING:  #459 (line in Coconut source)
            _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #459 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #459 (line in Coconut source)
            err = _coconut_sentinel  #459 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Left):  #459 (line in Coconut source)
            _coconut_match_temp_48 = _coconut_match_fields(_coconut_case_match_to_7, Left, 'Left', 1)  # type: _coconut_matched_fields  #459 (line in Coconut source)
            if _coconut_match_temp_48 is not None:  #459 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_48[0]  #459 (line in Coconut source)
                _coconut_case_match_check_7 = True  #459 (line in Coconut source)
        if _coconut_case_match_check_7:  #459 (line in Coconut source)
            err = _coconut_match_set_name_err  #459 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #459 (line in Coconut source)
            raise _failed_import(status, err)  #460 (line in Coconut source)
        if _coconut_case_match_check_7 is False:  #461 (line in Coconut source)
            if TYPE_CHECKING:  #461 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #461 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, Right):  #461 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_fields(_coconut_case_match_to_7, Right, 'Right', 1)  # type: _coconut_matched_fields  #461 (line in Coconut source)
                if _coconut_match_temp_49 is not None:  #461 (line in Coconut source)
                    _coconut_case_match_check_7 = True  #461 (line in Coconut source)
            if _coconut_case_match_check_7 is True:  #461 (line in Coconut source)
                status.originHeaders["headers"] = {host: _header_list(x) for host, x in _entries(normalize(e))}  # NOQA (a cache)  #462 (line in Coconut source)
        if _coconut_case_match_check_7 is False:  #458 (line in Coconut source)
            if TYPE_CHECKING:  #458 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #458 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #458 (line in Coconut source)
                    _coconut.match_already_handled()  #458 (line in Coconut source)
                else:  #458 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_7)  #458 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_7)  #458 (line in Coconut source)

    return status.originHeaders["headers"]  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_origin_headers)  #449 (line in Coconut source)


def hashExpressionToCode(e: Expr) -> str:  #466 (line in Coconut source)
    """
    hashExpressionToCode :: Expr Void Void -> Text
    -- the hash of an expression that's in alpha-normal form, as it is in an import
    """  #470 (line in Coconut source)
    return f"sha256:{hashExpression(e).hex()}"  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hashExpressionToCode)  #466 (line in Coconut source)


__all__ = [  #474 (line in Coconut source)
    "Headers",  #475 (line in Coconut source)
    "ImportFailure",  #476 (line in Coconut source)
    "Cycle",  #477 (line in Coconut source)
    "ReferentiallyOpaque",  #478 (line in Coconut source)
    "MissingFile",  #479 (line in Coconut source)
    "MissingEnvironmentVariable",  #480 (line in Coconut source)
    "HashMismatch",  #481 (line in Coconut source)
    "NotCORSCompliant",  #482 (line in Coconut source)
    "HTTPFailure",  #483 (line in Coconut source)
    "NotDhall",  #484 (line in Coconut source)
    "Imported",  #485 (line in Coconut source)
    "MissingImports",  #486 (line in Coconut source)
    "Status",  #487 (line in Coconut source)
    "statusAt",  #488 (line in Coconut source)
    "load",  #489 (line in Coconut source)
    "loadRelativeTo",  #490 (line in Coconut source)
    "loadWith",  #491 (line in Coconut source)
    "assertNoImports",  #492 (line in Coconut source)
    "cacheExpression",  #493 (line in Coconut source)
    "hashExpressionToCode"]  #494 (line in Coconut source)
