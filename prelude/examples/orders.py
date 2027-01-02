#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xee1a581d

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/examples/orders.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
What a shop sells: a report from a CSV file of its orders, with tables and charts in
the terminal.

    python -m prelude.examples.orders orders.csv

The file has a line for each order, like

    day,region,product,price,amount
    2026-01-02,north,tea,4.5,3
    2026-01-02,south,coffee,,2

where a price that's missing is taken to be what the product usually costs.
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


import prelude.DataFrame as D  #15 (line in Coconut source)
import prelude.DataFrame.Functions as F  #16 (line in Coconut source)
from prelude import IO  #17 (line in Coconut source)
from prelude import Just  #17 (line in Coconut source)
from prelude import Unit  #17 (line in Coconut source)
from prelude import do  #17 (line in Coconut source)
from prelude import putStrLn  #17 (line in Coconut source)
from prelude.base.io import unIO  #18 (line in Coconut source)
from prelude.DataFrame.Operators import as_  #19 (line in Coconut source)
from prelude.Granite import defPlot  #20 (line in Coconut source)
from prelude.System.Environment import getArgs  #21 (line in Coconut source)
from prelude.System.Exit import die  #22 (line in Coconut source)


price, amount, earned = F.maybeDouble("price"), F.int("amount"), F.double("earned")  #25 (line in Coconut source)
product, region = F.text("product"), F.text("region")  #26 (line in Coconut source)
usual = F.over(["product",], F.fromMaybe(0.0, F.medianMaybe(price)))  #27 (line in Coconut source)


@_coconut_tco  #30 (line in Coconut source)
def completed(orders: D.DataFrame) -> D.DataFrame:  #30 (line in Coconut source)
    """Orders with all of their prices, and what each earned."""  #31 (line in Coconut source)
    return _coconut_tail_call_of((D.derive))("earned", F.double("price") * F.toDouble(amount),  #32 (line in Coconut source)
        (D.derive)("price", F.ifThenElse(F.isJust(price), F.fromJust(price), usual), orders))  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(completed)  #30 (line in Coconut source)


@_coconut_tco  #39 (line in Coconut source)
def by_product(orders: D.DataFrame) -> D.DataFrame:  #39 (line in Coconut source)
    """The products that earned the most, and their shares of it all."""  #40 (line in Coconut source)
    return _coconut_tail_call_of((D.sortBy))([D.Desc(earned),],  #41 (line in Coconut source)
        (D.derive)("share", earned / F.sum(earned),  #48 (line in Coconut source)
        (D.aggregate)(  #44 (line in Coconut source)
            [(as_)(F.sum(amount), "sold"),  #45 (line in Coconut source)
            (as_)(F.sum(earned), "earned")],  #46 (line in Coconut source)
        (D.groupBy)(["product",], orders))))  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(by_product)  #39 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def best_by_region(orders: D.DataFrame) -> D.DataFrame:  #53 (line in Coconut source)
    """What earned the most in each region."""  #54 (line in Coconut source)
    return _coconut_tail_call_of((D.sortBy))([D.Asc(region),],  #55 (line in Coconut source)
        (D.filter)((F.eq)(earned, F.over(["region",], F.maximum(earned))),  #59 (line in Coconut source)
        (D.aggregate)([(as_)(F.sum(earned), "earned"),],  #58 (line in Coconut source)
        (D.groupBy)(["region", "product"], orders))))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(best_by_region)  #53 (line in Coconut source)


def report(orders: D.DataFrame) -> str:  #64 (line in Coconut source)
    """All of it, as text."""  #65 (line in Coconut source)
    complete = completed(orders)  #66 (line in Coconut source)
    money = [  #67 (line in Coconut source)
        D.formatColFloat("earned", D.Fixed(2)),  #68 (line in Coconut source)
        D.formatColFloat("share", D.Percent(0))]  #69 (line in Coconut source)
    chart = D.mkBar("product")._replace(  #71 (line in Coconut source)
        y=Just("earned"), topN=Just(5), plot=defPlot._replace(heightChars=8))  #72 (line in Coconut source)
    return "\n\n".join([  #74 (line in Coconut source)
        D.toTextWith(money, by_product(complete)),  #75 (line in Coconut source)
        D.toTextWith(money, best_by_region(complete)),  #76 (line in Coconut source)
        D.barChart(chart, complete)])  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(report)  #64 (line in Coconut source)


@do  #81 (line in Coconut source)
@_coconut_lazy_annotated  #82 (line in Coconut source)
async def main() -> IO[Unit]:  #82 (line in Coconut source)
    args = await getArgs  #83 (line in Coconut source)
    if len(args) != 1:  #84 (line in Coconut source)
        return die("Which file? (python -m prelude.examples.orders orders.csv)")  #85 (line in Coconut source)
    orders = await D.readCsv(args[0])  #86 (line in Coconut source)
    missing = {"region", "product", "price", "amount"} - {*D.columnNames(orders)}  #87 (line in Coconut source)
    if missing:  #88 (line in Coconut source)
        return die("The file has no column for " + ", ".join(sorted(missing)))  #89 (line in Coconut source)
    return putStrLn(report(orders))  #90 (line in Coconut source)



if __name__ == "__main__":  #93 (line in Coconut source)
    (unIO)(main())  #94 (line in Coconut source)


__all__ = ["best_by_region", "by_product", "completed", "main", "report"]  #97 (line in Coconut source)
