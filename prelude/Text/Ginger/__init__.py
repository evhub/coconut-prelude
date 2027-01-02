#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe0c350b3

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Text/Ginger/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Ginger (the ginger package): templates in the language of Jinja2, for
HTML or any other text.

    from prelude.base.io import IO, unIO
    from prelude.base.types import Left, nothing, Right
    from prelude.Text.Ginger import easyRender, formatParserError, htmlSource, Html, parseGinger

    source = "{% for name in names %}Hello, {{ name }}!\\n{% endfor %}"
    match unIO(parseGinger(_ => IO.pure(nothing), nothing, source)):
        case Left(err):
            print(formatParserError(nothing, err))
        case Right(template):
            print(htmlSource(easyRender(Html, {"names": ["Ada", "<Grace>"]}, template)))

The parser's first argument finds the source of a template by its name, which
{% include %} and {% extends %} need; parseGingerFile reads files. It can work
in any monad.

Variables can be anything that toGVal knows: numbers, text, dates, lists,
dicts, records, whatever can be JSON, and functions made with fromFunction.
Values are escaped as HTML, unless they're HTML already; `easyRender(str, …)`
makes text, where nothing is. Operators, from the tightest: . [] () | and
calls; * / // %; + - ~; == != < <= > >= in is; not; and, or; if.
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



# (modules with the names of types, which have to come before those)
import prelude.Text.Ginger.AST as _AST  #28 (line in Coconut source)
import prelude.Text.Ginger.GVal as _GVal  #29 (line in Coconut source)
import prelude.Text.Ginger.Html as _Html  #30 (line in Coconut source)
import prelude.Text.Ginger.Optimizer as _Optimizer  #31 (line in Coconut source)
import prelude.Text.Ginger.Parse as _Parse  #32 (line in Coconut source)
import prelude.Text.Ginger.Run as _Run  #33 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Text.Ginger.AST")  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Text.Ginger.AST import *  # NOQA (re-exported)  #34 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #34 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Text.Ginger.GVal")  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Text.Ginger.GVal import *  # NOQA (re-exported)  #35 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Text.Ginger.GVal import _coconut_op_U7e_U21  # NOQA (re-exported)  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Text.Ginger.GVal import _coconut_op_U7e_U3e  # NOQA (re-exported)  # NOQA (re-exported)  #36 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Text.Ginger.Html")  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Text.Ginger.Html import *  # NOQA (re-exported)  #40 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA (re-exported)  #40 (line in Coconut source)
_coconut_star_import_3 = _coconut_star_import(_coconut.globals(), "prelude.Text.Ginger.Optimizer")  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Text.Ginger.Optimizer import *  # NOQA (re-exported)  #41 (line in Coconut source)
_coconut_star_import_3.finish()  # NOQA (re-exported)  #41 (line in Coconut source)
_coconut_star_import_4 = _coconut_star_import(_coconut.globals(), "prelude.Text.Ginger.Parse")  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Ginger.Parse import *  # NOQA (re-exported)  #42 (line in Coconut source)
_coconut_star_import_4.finish()  # NOQA (re-exported)  #42 (line in Coconut source)
_coconut_star_import_5 = _coconut_star_import(_coconut.globals(), "prelude.Text.Ginger.Run")  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Text.Ginger.Run import *  # NOQA (re-exported)  #43 (line in Coconut source)
_coconut_star_import_5.finish()  # NOQA (re-exported)  #43 (line in Coconut source)

__all__ = []  #45 (line in Coconut source)
__all__.extend(_AST.__all__)  # NOQA (re-exported; pyright reads this form)  #46 (line in Coconut source)
__all__.extend(_GVal.__all__)  # NOQA (re-exported; pyright reads this form)  #47 (line in Coconut source)
__all__.extend(_Html.__all__)  # NOQA (re-exported; pyright reads this form)  #48 (line in Coconut source)
__all__.extend(_Optimizer.__all__)  # NOQA (re-exported; pyright reads this form)  #49 (line in Coconut source)
__all__.extend(_Parse.__all__)  # NOQA (re-exported; pyright reads this form)  #50 (line in Coconut source)
__all__.extend(_Run.__all__)  # NOQA (re-exported; pyright reads this form)  #51 (line in Coconut source)
