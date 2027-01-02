#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf2a5e9be

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Copilot/Language/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Copilot.Language: streams, specifications, and trying them out (the copilot-language package).

Types are Python's: bool, Int8 and the others of Data.Int and Data.Word, Float, float,
Array[T.Literal[3], Word8], and data types with Struct as a base class.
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



from prelude.base.do_notation import do  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.io import putStr  #9 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Copilot.Core import Array  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Copilot.Core import array  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Copilot.Core import arrayElems  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Copilot.Core import arrayUpdate  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Copilot.Core import CopilotError  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Copilot.Core import Float  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Copilot.Core import Struct  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Copilot.Interpret import Format  #14 (line in Coconut source)
from prelude.Copilot.Interpret import CSV  #14 (line in Coconut source)
from prelude.Copilot.Interpret import interpret as _interpret  #14 (line in Coconut source)
from prelude.Copilot.Interpret import Table  #14 (line in Coconut source)
from prelude.Copilot.Language import Operators as _Operators  #15 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Copilot.Language.Operators")  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Copilot.Language.Operators import *  # NOQA (re-exported)  #16 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Copilot.Language.Operators import _coconut_op_U2b_U2b  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Copilot.Language.Operators import _coconut_op_U26_U26  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Copilot.Language.Operators import _coconut_op_U7c_U7c  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Copilot.Language.Operators import _coconut_op_U3d_U3d_U3e  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Copilot.Language.Operators import _coconut_op_U21_U21  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Copilot.Language.Operators import _coconut_op_U3d_U2e  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Copilot.Language.Operators import _coconut_op_U3d_U24  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Copilot.Language.Reify import reified  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Copilot.Language.Reify import reify  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Copilot.Language.Spec import Arg  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Copilot.Language.Spec import arg  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Copilot.Language.Spec import exists  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Copilot.Language.Spec import extractProp  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Copilot.Language.Spec import forAll  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Copilot.Language.Spec import notProp  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Copilot.Language.Spec import observer  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Copilot.Language.Spec import Prop  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Copilot.Language.Spec import prop  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Copilot.Language.Spec import PropRef  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Copilot.Language.Spec import Spec  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Copilot.Language.Spec import trigger  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Int import Int16  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Data.Int import Int32  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Data.Int import Int64  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Data.Int import Int8  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Data.Word import Word16  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Data.Word import Word32  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Data.Word import Word64  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Data.Word import Word8  # NOQA (re-exported)  #36 (line in Coconut source)


@_coconut_tco  #39 (line in Coconut source)
def _interpreted(form: Format, steps: int, spec: Spec) -> IO[Unit]:  #39 (line in Coconut source)
    return _coconut_tail_call_of(IO(lambda: reified(spec)).__bind__)(lambda found: putStr(_interpret(form, steps, found)))  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interpreted)  #39 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def interpret(steps: int, spec: Spec) -> IO[Unit]:  #43 (line in Coconut source)
    """
    interpret :: Integer -> Spec -> IO ()
    -- prints a table of what it does in some steps
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of(_interpreted)(Table(), steps, spec)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpret)  #43 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def csv(steps: int, spec: Spec) -> IO[Unit]:  #51 (line in Coconut source)
    """
    csv :: Integer -> Spec -> IO ()
    """  #54 (line in Coconut source)
    return _coconut_tail_call_of(putStr("Note: CSV format does not output observers.\n").__bind__)(  #55 (line in Coconut source)
        lambda _: _interpreted(CSV(), steps, spec))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(csv)  #51 (line in Coconut source)


__all__ = [  #60 (line in Coconut source)
    "do",  #61 (line in Coconut source)
    "Array",  #62 (line in Coconut source)
    "array",  #63 (line in Coconut source)
    "arrayElems",  #64 (line in Coconut source)
    "arrayUpdate",  #65 (line in Coconut source)
    "CopilotError",  #66 (line in Coconut source)
    "Float",  #67 (line in Coconut source)
    "Struct",  #68 (line in Coconut source)
    "reified",  #69 (line in Coconut source)
    "reify",  #70 (line in Coconut source)
    "Arg",  #71 (line in Coconut source)
    "arg",  #72 (line in Coconut source)
    "exists",  #73 (line in Coconut source)
    "extractProp",  #74 (line in Coconut source)
    "forAll",  #75 (line in Coconut source)
    "notProp",  #76 (line in Coconut source)
    "observer",  #77 (line in Coconut source)
    "Prop",  #78 (line in Coconut source)
    "prop",  #79 (line in Coconut source)
    "PropRef",  #80 (line in Coconut source)
    "Spec",  #81 (line in Coconut source)
    "trigger",  #82 (line in Coconut source)
    "Int16",  #83 (line in Coconut source)
    "Int32",  #84 (line in Coconut source)
    "Int64",  #85 (line in Coconut source)
    "Int8",  #86 (line in Coconut source)
    "Word16",  #87 (line in Coconut source)
    "Word32", "Word64", "Word8", "interpret", "csv"]  #88 (line in Coconut source)
__all__.extend(_Operators.__all__)  # NOQA (re-exported; pyright reads this form)  #90 (line in Coconut source)
