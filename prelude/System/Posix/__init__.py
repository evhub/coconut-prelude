#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9d0ab491

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/System/Posix/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Posix: what POSIX systems (Linux, macOS, and BSDs) offer, as in GHC's
unix package: processes, signals, files, terminals, users, and more. This has
all of the modules below it, except for System.Posix.DynamicLinker's Default,
System.Posix.DynamicLinker.Module, and those for bytes. On Windows, everything
can be imported, but what Windows doesn't have raises an IOError,
"unsupported operation".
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



import prelude.System.Posix.Types as _Types  #10 (line in Coconut source)
import prelude.System.Posix.Signals as _Signals  #11 (line in Coconut source)
import prelude.System.Posix.Directory as _Directory  #12 (line in Coconut source)
import prelude.System.Posix.Files as _Files  #13 (line in Coconut source)
import prelude.System.Posix.Unistd as _Unistd  #14 (line in Coconut source)
import prelude.System.Posix.IO as _IO  #15 (line in Coconut source)
import prelude.System.Posix.Env as _Env  #16 (line in Coconut source)
import prelude.System.Posix.Process as _Process  #17 (line in Coconut source)
import prelude.System.Posix.Temp as _Temp  #18 (line in Coconut source)
import prelude.System.Posix.Terminal as _Terminal  #19 (line in Coconut source)
import prelude.System.Posix.Time as _Time  #20 (line in Coconut source)
import prelude.System.Posix.User as _User  #21 (line in Coconut source)
import prelude.System.Posix.Resource as _Resource  #22 (line in Coconut source)
import prelude.System.Posix.Semaphore as _Semaphore  #23 (line in Coconut source)
import prelude.System.Posix.SharedMem as _SharedMem  #24 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.System.Posix.Types")  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.System.Posix.Types import *  # NOQA (re-exported)  #25 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #25 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.System.Posix.Signals")  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.System.Posix.Signals import *  # NOQA (re-exported)  #26 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (re-exported)  #26 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.System.Posix.Directory")  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.System.Posix.Directory import *  # NOQA (re-exported)  #27 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA (re-exported)  #27 (line in Coconut source)
_coconut_star_import_3 = _coconut_star_import(_coconut.globals(), "prelude.System.Posix.Files")  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.System.Posix.Files import *  # NOQA (re-exported)  #28 (line in Coconut source)
_coconut_star_import_3.finish()  # NOQA (re-exported)  #28 (line in Coconut source)
_coconut_star_import_4 = _coconut_star_import(_coconut.globals(), "prelude.System.Posix.Unistd")  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.System.Posix.Unistd import *  # NOQA (re-exported)  #29 (line in Coconut source)
_coconut_star_import_4.finish()  # NOQA (re-exported)  #29 (line in Coconut source)
_coconut_star_import_5 = _coconut_star_import(_coconut.globals(), "prelude.System.Posix.IO")  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.System.Posix.IO import *  # NOQA (re-exported)  #30 (line in Coconut source)
_coconut_star_import_5.finish()  # NOQA (re-exported)  #30 (line in Coconut source)
_coconut_star_import_6 = _coconut_star_import(_coconut.globals(), "prelude.System.Posix.Env")  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.System.Posix.Env import *  # NOQA (re-exported)  #31 (line in Coconut source)
_coconut_star_import_6.finish()  # NOQA (re-exported)  #31 (line in Coconut source)
_coconut_star_import_7 = _coconut_star_import(_coconut.globals(), "prelude.System.Posix.Process")  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.Posix.Process import *  # NOQA (re-exported)  #32 (line in Coconut source)
_coconut_star_import_7.finish()  # NOQA (re-exported)  #32 (line in Coconut source)
_coconut_star_import_8 = _coconut_star_import(_coconut.globals(), "prelude.System.Posix.Temp")  # NOQA (re-exported)  #33 (line in Coconut source)
from prelude.System.Posix.Temp import *  # NOQA (re-exported)  #33 (line in Coconut source)
_coconut_star_import_8.finish()  # NOQA (re-exported)  #33 (line in Coconut source)
_coconut_star_import_9 = _coconut_star_import(_coconut.globals(), "prelude.System.Posix.Terminal")  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.System.Posix.Terminal import *  # NOQA (re-exported)  #34 (line in Coconut source)
_coconut_star_import_9.finish()  # NOQA (re-exported)  #34 (line in Coconut source)
_coconut_star_import_10 = _coconut_star_import(_coconut.globals(), "prelude.System.Posix.Time")  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.System.Posix.Time import *  # NOQA (re-exported)  #35 (line in Coconut source)
_coconut_star_import_10.finish()  # NOQA (re-exported)  #35 (line in Coconut source)
_coconut_star_import_11 = _coconut_star_import(_coconut.globals(), "prelude.System.Posix.User")  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.System.Posix.User import *  # NOQA (re-exported)  #36 (line in Coconut source)
_coconut_star_import_11.finish()  # NOQA (re-exported)  #36 (line in Coconut source)
_coconut_star_import_12 = _coconut_star_import(_coconut.globals(), "prelude.System.Posix.Resource")  # NOQA (re-exported)  #37 (line in Coconut source)
from prelude.System.Posix.Resource import *  # NOQA (re-exported)  #37 (line in Coconut source)
_coconut_star_import_12.finish()  # NOQA (re-exported)  #37 (line in Coconut source)
_coconut_star_import_13 = _coconut_star_import(_coconut.globals(), "prelude.System.Posix.Semaphore")  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.System.Posix.Semaphore import *  # NOQA (re-exported)  #38 (line in Coconut source)
_coconut_star_import_13.finish()  # NOQA (re-exported)  #38 (line in Coconut source)
_coconut_star_import_14 = _coconut_star_import(_coconut.globals(), "prelude.System.Posix.SharedMem")  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.System.Posix.SharedMem import *  # NOQA (re-exported)  #39 (line in Coconut source)
_coconut_star_import_14.finish()  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.System.Posix.DynamicLinker import DL  #40 (line in Coconut source)
from prelude.System.Posix.DynamicLinker import DLHandle  #40 (line in Coconut source)
from prelude.System.Posix.DynamicLinker import Next  #40 (line in Coconut source)
from prelude.System.Posix.DynamicLinker import Null  #40 (line in Coconut source)
from prelude.System.Posix.DynamicLinker import RTLD_GLOBAL  #40 (line in Coconut source)
from prelude.System.Posix.DynamicLinker import RTLD_LAZY  #40 (line in Coconut source)
from prelude.System.Posix.DynamicLinker import RTLD_LOCAL  #40 (line in Coconut source)
from prelude.System.Posix.DynamicLinker import RTLD_NOW  #40 (line in Coconut source)
from prelude.System.Posix.DynamicLinker import RTLDFlags  #40 (line in Coconut source)
from prelude.System.Posix.DynamicLinker import dlclose  #40 (line in Coconut source)
from prelude.System.Posix.DynamicLinker import dlerror  #40 (line in Coconut source)
from prelude.System.Posix.DynamicLinker import dlopen  #40 (line in Coconut source)
from prelude.System.Posix.DynamicLinker import dlsym  #40 (line in Coconut source)
from prelude.System.Posix.DynamicLinker import undl  #40 (line in Coconut source)
from prelude.System.Posix.DynamicLinker import withDL  #40 (line in Coconut source)
from prelude.System.Posix.DynamicLinker import withDL_  #40 (line in Coconut source)

__all__ = [  #59 (line in Coconut source)
    "DL",  #60 (line in Coconut source)
    "DLHandle",  #61 (line in Coconut source)
    "Next",  #62 (line in Coconut source)
    "Null",  #63 (line in Coconut source)
    "RTLD_GLOBAL",  #64 (line in Coconut source)
    "RTLD_LAZY",  #65 (line in Coconut source)
    "RTLD_LOCAL",  #66 (line in Coconut source)
    "RTLD_NOW",  #67 (line in Coconut source)
    "RTLDFlags",  #68 (line in Coconut source)
    "dlclose",  #69 (line in Coconut source)
    "dlerror",  #70 (line in Coconut source)
    "dlopen",  #71 (line in Coconut source)
    "dlsym",  #72 (line in Coconut source)
    "undl",  #73 (line in Coconut source)
    "withDL",  #74 (line in Coconut source)
    "withDL_"]  #75 (line in Coconut source)
__all__.extend(_Types.__all__)  # NOQA (re-exported; pyright reads this form)  #77 (line in Coconut source)
__all__.extend(_Signals.__all__)  # NOQA (re-exported; pyright reads this form)  #78 (line in Coconut source)
__all__.extend(_Directory.__all__)  # NOQA (re-exported; pyright reads this form)  #79 (line in Coconut source)
__all__.extend(_Files.__all__)  # NOQA (re-exported; pyright reads this form)  #80 (line in Coconut source)
__all__.extend(_Unistd.__all__)  # NOQA (re-exported; pyright reads this form)  #81 (line in Coconut source)
__all__.extend(_IO.__all__)  # NOQA (re-exported; pyright reads this form)  #82 (line in Coconut source)
__all__.extend(_Env.__all__)  # NOQA (re-exported; pyright reads this form)  #83 (line in Coconut source)
__all__.extend(_Process.__all__)  # NOQA (re-exported; pyright reads this form)  #84 (line in Coconut source)
__all__.extend(_Temp.__all__)  # NOQA (re-exported; pyright reads this form)  #85 (line in Coconut source)
__all__.extend(_Terminal.__all__)  # NOQA (re-exported; pyright reads this form)  #86 (line in Coconut source)
__all__.extend(_Time.__all__)  # NOQA (re-exported; pyright reads this form)  #87 (line in Coconut source)
__all__.extend(_User.__all__)  # NOQA (re-exported; pyright reads this form)  #88 (line in Coconut source)
__all__.extend(_Resource.__all__)  # NOQA (re-exported; pyright reads this form)  #89 (line in Coconut source)
__all__.extend(_Semaphore.__all__)  # NOQA (re-exported; pyright reads this form)  #90 (line in Coconut source)
__all__.extend(_SharedMem.__all__)  # NOQA (re-exported; pyright reads this form)  #91 (line in Coconut source)
