#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8bfae5dc

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Text/LaTeX/Packages/AMSSymb.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.LaTeX.Packages.AMSSymb (the HaTeX package): more symbols.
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



from prelude.Text.LaTeX.Base.Class import comm0  #5 (line in Coconut source)


#: amssymb :: PackageName
amssymb = "amssymb"  #9 (line in Coconut source)

#: vartriangleleft, ... :: LaTeXC l => l
vartriangleleft = comm0("vartriangleleft")  #12 (line in Coconut source)
vartriangleright = comm0("vartriangleright")  #13 (line in Coconut source)
leftleftarrows = comm0("leftleftarrows")  #14 (line in Coconut source)
rightrightarrows = comm0("rightrightarrows")  #15 (line in Coconut source)
rightleftarrows = comm0("rightleftarrows")  #16 (line in Coconut source)
leftrightarrows = comm0("leftrightarrows")  #17 (line in Coconut source)
upuparrows = comm0("upuparrows")  #18 (line in Coconut source)
downdownarrows = comm0("downdownarrows")  #19 (line in Coconut source)
lll = comm0("lll")  #20 (line in Coconut source)
ggg = comm0("ggg")  #21 (line in Coconut source)
leftarrowtail = comm0("leftarrowtail")  #22 (line in Coconut source)
rightarrowtail = comm0("rightarrowtail")  #23 (line in Coconut source)
curvearrowleft = comm0("curvearrowleft")  #24 (line in Coconut source)
curvearrowright = comm0("curvearrowright")  #25 (line in Coconut source)
twoheadleftarrow = comm0("twoheadleftarrow")  #26 (line in Coconut source)
twoheadrightarrow = comm0("twoheadrightarrow")  #27 (line in Coconut source)
checkmark = comm0("checkmark")  #28 (line in Coconut source)
lozenge = comm0("lozenge")  #29 (line in Coconut source)
blacklozenge = comm0("blacklozenge")  #30 (line in Coconut source)
nexists = comm0("nexists")  #31 (line in Coconut source)
lessdot = comm0("lessdot")  #32 (line in Coconut source)
gtrdot = comm0("gtrdot")  #33 (line in Coconut source)
square = comm0("square")  #34 (line in Coconut source)
blacksquare = comm0("blacksquare")  #35 (line in Coconut source)
rightleftharpoons = comm0("rightleftharpoons")  #36 (line in Coconut source)
lsh2 = comm0("Lsh")  #37 (line in Coconut source)
rsh2 = comm0("Rsh")  #38 (line in Coconut source)
leftarrow3 = comm0("Lleftarrow")  #39 (line in Coconut source)
rightarrow3 = comm0("Rrightarrow")  #40 (line in Coconut source)
rightsquigarrow = comm0("rightsquigarrow")  #41 (line in Coconut source)
leftrightsquigarrow = comm0("leftrightsquigarrow")  #42 (line in Coconut source)
looparrowleft = comm0("looparrowleft")  #43 (line in Coconut source)
looparrowright = comm0("looparrowright")  #44 (line in Coconut source)
circlearrowleft = comm0("circlearrowleft")  #45 (line in Coconut source)
circlearrowright = comm0("circlearrowright")  #46 (line in Coconut source)
upharpoonleft = comm0("upharpoonleft")  #47 (line in Coconut source)
upharpoonright = comm0("upharpoonright")  #48 (line in Coconut source)
downharpoonleft = comm0("downharpoonleft")  #49 (line in Coconut source)
downharpoonright = comm0("downharpoonright")  #50 (line in Coconut source)
nleftarrow = comm0("nleftarrow")  #51 (line in Coconut source)
nrightarrow = comm0("nrightarrow")  #52 (line in Coconut source)
nleftarrow2 = comm0("nLeftarrow")  #53 (line in Coconut source)
nrightarrow2 = comm0("nRightarrow")  #54 (line in Coconut source)
nleftrightarrow = comm0("nleftrightarrow")  #55 (line in Coconut source)
nleftrightarrow2 = comm0("nLeftrightarrow")  #56 (line in Coconut source)


__all__ = [  #59 (line in Coconut source)
    "amssymb",  #60 (line in Coconut source)
    "blacklozenge",  #61 (line in Coconut source)
    "blacksquare",  #62 (line in Coconut source)
    "checkmark",  #63 (line in Coconut source)
    "circlearrowleft",  #64 (line in Coconut source)
    "circlearrowright",  #65 (line in Coconut source)
    "curvearrowleft",  #66 (line in Coconut source)
    "curvearrowright",  #67 (line in Coconut source)
    "downdownarrows",  #68 (line in Coconut source)
    "downharpoonleft",  #69 (line in Coconut source)
    "downharpoonright",  #70 (line in Coconut source)
    "ggg",  #71 (line in Coconut source)
    "gtrdot",  #72 (line in Coconut source)
    "leftarrow3",  #73 (line in Coconut source)
    "leftarrowtail",  #74 (line in Coconut source)
    "leftleftarrows",  #75 (line in Coconut source)
    "leftrightarrows",  #76 (line in Coconut source)
    "leftrightsquigarrow",  #77 (line in Coconut source)
    "lessdot",  #78 (line in Coconut source)
    "lll",  #79 (line in Coconut source)
    "looparrowleft",  #80 (line in Coconut source)
    "looparrowright",  #81 (line in Coconut source)
    "lozenge",  #82 (line in Coconut source)
    "lsh2",  #83 (line in Coconut source)
    "nexists",  #84 (line in Coconut source)
    "nleftarrow",  #85 (line in Coconut source)
    "nleftarrow2",  #86 (line in Coconut source)
    "nleftrightarrow",  #87 (line in Coconut source)
    "nleftrightarrow2",  #88 (line in Coconut source)
    "nrightarrow",  #89 (line in Coconut source)
    "nrightarrow2",  #90 (line in Coconut source)
    "rightarrow3",  #91 (line in Coconut source)
    "rightarrowtail",  #92 (line in Coconut source)
    "rightleftarrows",  #93 (line in Coconut source)
    "rightleftharpoons",  #94 (line in Coconut source)
    "rightrightarrows",  #95 (line in Coconut source)
    "rightsquigarrow",  #96 (line in Coconut source)
    "rsh2",  #97 (line in Coconut source)
    "square",  #98 (line in Coconut source)
    "twoheadleftarrow",  #99 (line in Coconut source)
    "twoheadrightarrow",  #100 (line in Coconut source)
    "upharpoonleft",  #101 (line in Coconut source)
    "upharpoonright",  #102 (line in Coconut source)
    "upuparrows",  #103 (line in Coconut source)
    "vartriangleleft",  #104 (line in Coconut source)
    "vartriangleright"]  #105 (line in Coconut source)
