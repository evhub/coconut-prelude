#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcd816599

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Ersatz/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Ersatz: solving puzzles and other problems by describing their solutions (the
ersatz package).

A problem makes variables with exists, says what has to be true of them with
assert_, and returns them; solveWith then gives a SAT solver the problem, and
decodes its solution:

    from prelude import do, pure, unIO
    from prelude.Control.Monad.State import State
    from prelude.Ersatz import (
        assert_, Bit4, bits, cdcl, exists, SAT, solveWith, operator ===, operator <?, operator <=?
    )

    @do
    async def factors(n: int) -> State[SAT, (Bit4; Bit4)]:
        x = await exists(Bit4)
        y = await exists(Bit4)
        await assert_(1 <? x)
        await assert_(x <=? y)
        await assert_(bits(x) * bits(y) === n)
        return pure((x, y))

    unIO(solveWith(cdcl, factors(143)))  # (Satisfied(), Just((11, 13)))

cdcl is a solver of the prelude's own, and minisat, cryptominisat5, kissat, and
others run programs, if they're installed. Problems with forall_ are for
expansion or depqbf, and their state is a QSAT.

What takes the type of its result in Haskell takes it as its first argument
here: exists(Bit), forall_(type (Bit; Bit8)), encode(Bits, 5). In Ersatz.Relation
are finite relations, in Ersatz.Counting limits on how many Bits are true, and in
Ersatz.BitChar characters.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import prelude.Ersatz.Bit as _Bit  #36 (line in Coconut source)
import prelude.Ersatz.Bits as _Bits  #37 (line in Coconut source)
import prelude.Ersatz.Codec as _Codec  #38 (line in Coconut source)
import prelude.Ersatz.Equatable as _Equatable  #39 (line in Coconut source)
import prelude.Ersatz.Orderable as _Orderable  #40 (line in Coconut source)
import prelude.Ersatz.Problem as _Problem  #41 (line in Coconut source)
import prelude.Ersatz.Solution as _Solution  #42 (line in Coconut source)
import prelude.Ersatz.Solver as _Solver  #43 (line in Coconut source)
import prelude.Ersatz.Variable as _Variable  #44 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Ersatz.Bit")  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Ersatz.Bit import *  # NOQA (re-exported)  #45 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #45 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Ersatz.Bits")  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.Ersatz.Bits import *  # NOQA (re-exported)  #46 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (re-exported)  #46 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Ersatz.Codec")  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Ersatz.Codec import *  # NOQA (re-exported)  #47 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA (re-exported)  #47 (line in Coconut source)
_coconut_star_import_3 = _coconut_star_import(_coconut.globals(), "prelude.Ersatz.Equatable")  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.Ersatz.Equatable import *  # NOQA (re-exported)  #48 (line in Coconut source)
_coconut_star_import_3.finish()  # NOQA (re-exported)  #48 (line in Coconut source)
_coconut_star_import_4 = _coconut_star_import(_coconut.globals(), "prelude.Ersatz.Orderable")  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Ersatz.Orderable import *  # NOQA (re-exported)  #49 (line in Coconut source)
_coconut_star_import_4.finish()  # NOQA (re-exported)  #49 (line in Coconut source)
_coconut_star_import_5 = _coconut_star_import(_coconut.globals(), "prelude.Ersatz.Problem")  # NOQA (re-exported)  #50 (line in Coconut source)
from prelude.Ersatz.Problem import *  # NOQA (re-exported)  #50 (line in Coconut source)
_coconut_star_import_5.finish()  # NOQA (re-exported)  #50 (line in Coconut source)
_coconut_star_import_6 = _coconut_star_import(_coconut.globals(), "prelude.Ersatz.Solution")  # NOQA (re-exported)  #51 (line in Coconut source)
from prelude.Ersatz.Solution import *  # NOQA (re-exported)  #51 (line in Coconut source)
_coconut_star_import_6.finish()  # NOQA (re-exported)  #51 (line in Coconut source)
_coconut_star_import_7 = _coconut_star_import(_coconut.globals(), "prelude.Ersatz.Solver")  # NOQA (re-exported)  #52 (line in Coconut source)
from prelude.Ersatz.Solver import *  # NOQA (re-exported)  #52 (line in Coconut source)
_coconut_star_import_7.finish()  # NOQA (re-exported)  #52 (line in Coconut source)
_coconut_star_import_8 = _coconut_star_import(_coconut.globals(), "prelude.Ersatz.Variable")  # NOQA (re-exported)  #53 (line in Coconut source)
from prelude.Ersatz.Variable import *  # NOQA (re-exported)  #53 (line in Coconut source)
_coconut_star_import_8.finish()  # NOQA (re-exported)  #53 (line in Coconut source)


__all__ = []  #56 (line in Coconut source)
__all__.extend(_Bit.__all__)  # NOQA (re-exported; pyright reads this form)  #57 (line in Coconut source)
__all__.extend(_Bits.__all__)  # NOQA (re-exported; pyright reads this form)  #58 (line in Coconut source)
__all__.extend(_Codec.__all__)  # NOQA (re-exported; pyright reads this form)  #59 (line in Coconut source)
__all__.extend(_Equatable.__all__)  # NOQA (re-exported; pyright reads this form)  #60 (line in Coconut source)
__all__.extend(_Orderable.__all__)  # NOQA (re-exported; pyright reads this form)  #61 (line in Coconut source)
__all__.extend(_Problem.__all__)  # NOQA (re-exported; pyright reads this form)  #62 (line in Coconut source)
__all__.extend(_Solution.__all__)  # NOQA (re-exported; pyright reads this form)  #63 (line in Coconut source)
__all__.extend(_Solver.__all__)  # NOQA (re-exported; pyright reads this form)  #64 (line in Coconut source)
__all__.extend(_Variable.__all__)  # NOQA (re-exported; pyright reads this form)  #65 (line in Coconut source)
